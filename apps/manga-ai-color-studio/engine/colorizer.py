from __future__ import annotations

import gc
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional

from PIL import Image

from .image_utils import make_lineart_control, prepare_for_sd, resize_reference, restore_original_ink


BASE_MODEL_ID = "stable-diffusion-v1-5/stable-diffusion-v1-5"
CONTROLNET_MODEL_ID = "lllyasviel/control_v11p_sd15_lineart"
IP_ADAPTER_REPO_ID = "h94/IP-Adapter"
IP_ADAPTER_SUBFOLDER = "models"
IP_ADAPTER_WEIGHT = "ip-adapter_sd15.bin"

ProgressCallback = Optional[Callable[[str], None]]


@dataclass
class ColorizeSettings:
    prompt: str
    negative_prompt: str = (
        "monochrome, grayscale, black and white, muddy colors, blurry, low quality, "
        "distorted anatomy, changed pose, changed camera angle, changed panel layout, "
        "extra limbs, deformed hands, broken lineart, artifacts, watermark"
    )
    steps: int = 22
    strength: float = 0.68
    controlnet_scale: float = 1.15
    ip_adapter_scale: float = 0.55
    max_edge: int = 768
    seed: int = -1
    preserve_original_ink: bool = True
    ink_strength: float = 0.35
    ink_threshold: int = 238


class LocalMangaColorizer:
    """Local SD 1.5 + lineart ControlNet + optional IP-Adapter reference pipeline."""

    def __init__(self, cache_dir: str | Path, progress: ProgressCallback = None):
        self.cache_dir = Path(cache_dir)
        self.progress = progress or (lambda _msg: None)
        self.pipe = None
        self.torch = None
        self.ip_adapter_loaded = False
        self.device = "cpu"
        self._busy = False

    def _log(self, message: str) -> None:
        self.progress(message)

    def diagnose(self) -> dict:
        try:
            import torch
        except Exception as exc:
            return {"torch": False, "cuda": False, "error": str(exc)}
        cuda = bool(torch.cuda.is_available())
        name = torch.cuda.get_device_name(0) if cuda else "未检测到 NVIDIA CUDA 显卡"
        vram = None
        if cuda:
            try:
                vram = round(torch.cuda.get_device_properties(0).total_memory / (1024**3), 1)
            except Exception:
                pass
        return {
            "torch": True,
            "torch_version": torch.__version__,
            "cuda": cuda,
            "device_name": name,
            "vram_gb": vram,
        }

    def load(self) -> None:
        if self.pipe is not None:
            return
        if self._busy:
            raise RuntimeError("AI 引擎正在初始化，请稍候。")
        self._busy = True
        try:
            self.cache_dir.mkdir(parents=True, exist_ok=True)
            # Set the HF cache before the first model download.
            os.environ.setdefault("HF_HOME", str(self.cache_dir.resolve()))
            os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
            self._log("正在检查 PyTorch 与 NVIDIA CUDA……")
            import torch
            if not torch.cuda.is_available():
                raise RuntimeError(
                    "没有检测到可用的 NVIDIA CUDA。请确认已安装 NVIDIA 驱动，并使用安装脚本安装 CUDA 版 PyTorch。"
                )
            self.torch = torch
            self.device = "cuda"
            torch.backends.cuda.matmul.allow_tf32 = True

            self._log(f"检测到显卡：{torch.cuda.get_device_name(0)}")
            self._log("正在下载/加载 Lineart ControlNet（首次运行需要联网）……")
            from diffusers import (
                ControlNetModel,
                DPMSolverMultistepScheduler,
                StableDiffusionControlNetImg2ImgPipeline,
            )

            controlnet = ControlNetModel.from_pretrained(
                CONTROLNET_MODEL_ID,
                torch_dtype=torch.float16,
                cache_dir=str(self.cache_dir),
            )

            self._log("正在下载/加载 Stable Diffusion 1.5 基础模型……")
            pipe = StableDiffusionControlNetImg2ImgPipeline.from_pretrained(
                BASE_MODEL_ID,
                controlnet=controlnet,
                torch_dtype=torch.float16,
                safety_checker=None,
                requires_safety_checker=False,
                cache_dir=str(self.cache_dir),
            )
            pipe.scheduler = DPMSolverMultistepScheduler.from_config(
                pipe.scheduler.config,
                use_karras_sigmas=True,
            )

            self._log("正在下载/加载 IP-Adapter 参考图组件……")
            pipe.load_ip_adapter(
                IP_ADAPTER_REPO_ID,
                subfolder=IP_ADAPTER_SUBFOLDER,
                weight_name=IP_ADAPTER_WEIGHT,
                cache_dir=str(self.cache_dir),
            )
            self.ip_adapter_loaded = True
            pipe.set_ip_adapter_scale(0.55)

            # These settings are intended for an 8 GB GPU. Model CPU offload trades
            # speed for lower VRAM usage; VAE tiling/slicing reduce peak memory further.
            pipe.enable_model_cpu_offload()
            pipe.enable_attention_slicing("max")
            pipe.enable_vae_slicing()
            if hasattr(pipe, "enable_vae_tiling"):
                pipe.enable_vae_tiling()
            pipe.set_progress_bar_config(disable=True)

            self.pipe = pipe
            self._log("AI 引擎加载完成。模型已缓存在本地，下次启动无需重复下载。")
        except Exception:
            self.pipe = None
            self.ip_adapter_loaded = False
            if self.torch is not None and self.torch.cuda.is_available():
                self.torch.cuda.empty_cache()
            raise
        finally:
            self._busy = False
            gc.collect()

    def colorize(
        self,
        source: Image.Image,
        reference: Optional[Image.Image],
        settings: ColorizeSettings,
        progress: ProgressCallback = None,
    ) -> Image.Image:
        log = progress or self.progress
        if self._busy:
            raise RuntimeError("AI 引擎正在处理另一项任务。")
        # Load first: load() uses the same internal busy flag while downloading models.
        self.load()
        self._busy = True
        try:
            assert self.pipe is not None and self.torch is not None
            source = source.convert("RGB")
            prepared = prepare_for_sd(source, settings.max_edge)
            init_image = prepared.image
            control_image = make_lineart_control(init_image)
            ref_image = resize_reference(reference) if reference is not None else None

            if ref_image is not None and not self.ip_adapter_loaded:
                raise RuntimeError("参考图模式需要 IP-Adapter，但当前版本未加载该组件。")
            if ref_image is not None:
                self.pipe.set_ip_adapter_scale(float(settings.ip_adapter_scale))

            seed = settings.seed
            generator = None
            if seed >= 0:
                generator = self.torch.Generator(device="cuda").manual_seed(seed)

            log(f"开始本地 AI 上色：工作分辨率 {prepared.working_size[0]} × {prepared.working_size[1]}，步数 {settings.steps}。")
            kwargs = dict(
                prompt=settings.prompt,
                negative_prompt=settings.negative_prompt,
                image=init_image,
                control_image=control_image,
                strength=float(settings.strength),
                controlnet_conditioning_scale=float(settings.controlnet_scale),
                num_inference_steps=int(settings.steps),
                guidance_scale=6.5,
                generator=generator,
            )
            if ref_image is not None:
                kwargs["ip_adapter_image"] = ref_image

            with self.torch.inference_mode():
                result = self.pipe(**kwargs).images[0].convert("RGB")

            if result.size != prepared.original_size:
                log(f"正在将生成结果恢复到原稿尺寸 {prepared.original_size[0]} × {prepared.original_size[1]}……")
                result = result.resize(prepared.original_size, Image.Resampling.LANCZOS)

            if settings.preserve_original_ink:
                log("正在按设置恢复原稿暗线与文字笔画……")
                result = restore_original_ink(
                    result,
                    source.resize(result.size, Image.Resampling.LANCZOS),
                    strength=settings.ink_strength,
                    threshold=settings.ink_threshold,
                )

            log("上色完成。请检查人物细节、对白、分镜边框和线稿是否有变化。")
            return result
        except Exception as exc:
            oom_type = getattr(getattr(self.torch, "cuda", None), "OutOfMemoryError", ()) if self.torch is not None else ()
            if oom_type and isinstance(exc, oom_type):
                if self.torch is not None and self.torch.cuda.is_available():
                    self.torch.cuda.empty_cache()
                raise RuntimeError(
                    "显存不足。请将质量档位降到 512、减少推理步数，或先关闭颜色参考图后重试。"
                ) from exc
            raise
        finally:
            self._busy = False
            gc.collect()
            if self.torch is not None and self.torch.cuda.is_available():
                self.torch.cuda.empty_cache()
