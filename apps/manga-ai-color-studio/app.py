from __future__ import annotations

import os
import queue
import threading
import traceback
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from PIL import Image, ImageTk

from engine.colorizer import ColorizeSettings, LocalMangaColorizer
from engine.image_utils import fit_preview, open_rgb

APP_NAME = "Manga AI Color Studio"
APP_VERSION = "0.1.0"
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}

STYLE_PROMPTS = {
    "日式赛璐璐": (
        "professional Japanese anime manga colorization, clean cel shading, "
        "clear base colors, crisp but natural shadow shapes, controlled highlights, "
        "balanced saturated palette, preserve the original drawing"
    ),
    "柔和动画上色": (
        "soft anime illustration colorization, gentle warm lighting, smooth subtle gradients, "
        "harmonious pastel colors, delicate shadows, preserve the original drawing"
    ),
    "韩漫清透平涂": (
        "clean Korean webtoon coloring, smooth flat colors, restrained soft shadows, "
        "clear color separation, polished digital comic finish, preserve the original drawing"
    ),
    "复古漫画色彩": (
        "retro manga colorization, limited harmonious palette, slightly muted colors, "
        "subtle print-like texture, simple cel shadows, preserve the original drawing"
    ),
}

DEFAULT_NEGATIVE = (
    "monochrome, grayscale, black and white, muddy colors, blurry, low quality, "
    "distorted anatomy, changed pose, changed camera angle, changed panel layout, "
    "extra limbs, deformed hands, broken lineart, artifacts, watermark"
)


class MangaAIColorStudio:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title(f"{APP_NAME} v{APP_VERSION}")
        self.root.geometry("1400x900")
        self.root.minsize(1100, 760)

        self.events: queue.Queue = queue.Queue()
        self.colorizer = LocalMangaColorizer(self._cache_dir(), progress=self._log_from_worker)
        self.busy = False
        self.source_preview = None
        self.result_preview = None
        self.original_image: Image.Image | None = None
        self.generated_image: Image.Image | None = None

        self.source_path = tk.StringVar()
        self.reference_path = tk.StringVar()
        self.output_path = tk.StringVar()
        self.style = tk.StringVar(value="日式赛璐璐")
        self.mode = tk.StringVar(value="简单模式")
        self.quality = tk.StringVar(value="512（快速）")
        self.preserve_ink = tk.BooleanVar(value=True)
        self.ink_strength = tk.DoubleVar(value=0.35)
        self.denoise_strength = tk.DoubleVar(value=0.68)
        self.control_strength = tk.DoubleVar(value=1.15)
        self.reference_strength = tk.DoubleVar(value=0.55)
        self.steps = tk.IntVar(value=22)
        self.seed = tk.StringVar(value="-1")

        self.batch_input_dir = tk.StringVar()
        self.batch_reference = tk.StringVar()
        self.batch_output_dir = tk.StringVar()

        self._build_ui()
        self._poll_events()
        self._check_device_async()

    def _cache_dir(self) -> Path:
        base = os.environ.get("LOCALAPPDATA") or str(Path.home() / ".local" / "share")
        return Path(base) / "MangaAIColorStudio" / "models"

    def _build_ui(self) -> None:
        style = ttk.Style()
        try:
            style.theme_use("vista" if os.name == "nt" else "clam")
        except tk.TclError:
            pass

        header = ttk.Frame(self.root, padding=(16, 12))
        header.pack(fill="x")
        ttk.Label(header, text=APP_NAME, font=("Microsoft YaHei UI", 20, "bold")).pack(anchor="w")
        ttk.Label(
            header,
            text="本地 AI 漫画上色工作站 · 黑白原稿直接进入 AI 上色 · 支持平涂参考图 · 无需 API",
            foreground="#666666",
        ).pack(anchor="w", pady=(4, 0))

        self.device_label = ttk.Label(header, text="正在检测 NVIDIA GPU……", foreground="#245b8f")
        self.device_label.pack(anchor="e")

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        self.single_tab = ttk.Frame(self.notebook, padding=12)
        self.batch_tab = ttk.Frame(self.notebook, padding=12)
        self.notebook.add(self.single_tab, text="单页 AI 上色")
        self.notebook.add(self.batch_tab, text="批量漫画上色")

        self._build_single_tab()
        self._build_batch_tab()

    def _build_single_tab(self) -> None:
        main = ttk.Frame(self.single_tab)
        main.pack(fill="both", expand=True)
        main.columnconfigure(0, weight=3)
        main.columnconfigure(1, weight=2)
        main.rowconfigure(0, weight=1)

        left = ttk.Frame(main)
        right = ttk.Frame(main, padding=(12, 0, 0, 0))
        left.grid(row=0, column=0, sticky="nsew")
        right.grid(row=0, column=1, sticky="nsew")

        inputs = ttk.LabelFrame(left, text="输入素材", padding=10)
        inputs.pack(fill="x", pady=(0, 10))
        self._file_row(inputs, "黑白漫画原稿", self.source_path, self._browse_source)
        self._file_row(inputs, "颜色参考图（可选）", self.reference_path, self._browse_reference)
        self._file_row(inputs, "导出文件", self.output_path, self._browse_output)

        settings = ttk.LabelFrame(left, text="上色设置", padding=10)
        settings.pack(fill="x", pady=(0, 10))
        row = ttk.Frame(settings)
        row.pack(fill="x", pady=3)
        ttk.Label(row, text="操作模式", width=12).pack(side="left")
        mode_combo = ttk.Combobox(row, textvariable=self.mode, values=["简单模式", "专业模式"], state="readonly", width=14)
        mode_combo.pack(side="left")
        ttk.Label(row, text="上色风格", padding=(18, 0, 0, 0)).pack(side="left")
        ttk.Combobox(row, textvariable=self.style, values=list(STYLE_PROMPTS), state="readonly", width=18).pack(side="left")
        ttk.Label(row, text="输出质量", padding=(18, 0, 0, 0)).pack(side="left")
        ttk.Combobox(row, textvariable=self.quality, values=["512（快速）", "640（平衡）", "768（推荐）"], state="readonly", width=14).pack(side="left")

        self.advanced_frame = ttk.LabelFrame(settings, text="专业参数（专业模式可调整）", padding=8)
        self.advanced_frame.pack(fill="x", pady=(8, 0))
        self._slider(self.advanced_frame, "上色自由度", self.denoise_strength, 0.45, 0.85, "%.2f")
        self._slider(self.advanced_frame, "线稿结构约束", self.control_strength, 0.5, 1.5, "%.2f")
        self._slider(self.advanced_frame, "参考图影响力", self.reference_strength, 0.0, 1.0, "%.2f")
        self._slider(self.advanced_frame, "原稿墨线恢复", self.ink_strength, 0.0, 0.8, "%.2f")
        bottom = ttk.Frame(self.advanced_frame)
        bottom.pack(fill="x", pady=4)
        ttk.Checkbutton(bottom, text="生成后叠加原稿墨线（可能产生重影）", variable=self.preserve_ink).pack(side="left")
        ttk.Label(bottom, text="推理步数").pack(side="left", padx=(20, 4))
        ttk.Spinbox(bottom, from_=16, to=32, textvariable=self.steps, width=5).pack(side="left")
        ttk.Label(bottom, text="随机种子（-1 为随机）").pack(side="left", padx=(20, 4))
        ttk.Entry(bottom, textvariable=self.seed, width=9).pack(side="left")

        prompt_box = ttk.LabelFrame(left, text="补充上色要求（可选，专业模式可编辑）", padding=8)
        prompt_box.pack(fill="both", expand=True, pady=(0, 10))
        self.prompt_text = tk.Text(prompt_box, height=4, wrap="word", font=("Microsoft YaHei UI", 9))
        self.prompt_text.pack(fill="both", expand=True)
        self.prompt_text.insert(
            "1.0",
            "Follow the supplied color reference for the established character palette. "
            "Keep the original manga composition, poses, clothing design, and panel layout. "
            "Color the existing drawing; do not redesign the characters."
        )

        actions = ttk.Frame(left)
        actions.pack(fill="x")
        self.load_button = ttk.Button(actions, text="下载 / 加载本地 AI 模型", command=self._load_models)
        self.load_button.pack(side="left")
        self.generate_button = ttk.Button(actions, text="开始 AI 上色", command=self._start_single)
        self.generate_button.pack(side="left", padx=8)
        ttk.Button(actions, text="打开输出文件夹", command=self._open_output_folder).pack(side="left")
        self.progress = ttk.Progressbar(actions, mode="indeterminate")
        self.progress.pack(side="right", fill="x", expand=True, padx=(12, 0))

        preview_frame = ttk.LabelFrame(right, text="效果预览", padding=8)
        preview_frame.pack(fill="both", expand=True)
        preview_frame.columnconfigure(0, weight=1)
        preview_frame.columnconfigure(1, weight=1)
        preview_frame.rowconfigure(1, weight=1)
        ttk.Label(preview_frame, text="黑白原稿").grid(row=0, column=0, sticky="w", padx=4)
        ttk.Label(preview_frame, text="AI 上色结果").grid(row=0, column=1, sticky="w", padx=4)
        self.source_preview_label = ttk.Label(preview_frame, text="选择黑白原稿", anchor="center", relief="sunken")
        self.result_preview_label = ttk.Label(preview_frame, text="完成上色后显示", anchor="center", relief="sunken")
        self.source_preview_label.grid(row=1, column=0, sticky="nsew", padx=4, pady=4)
        self.result_preview_label.grid(row=1, column=1, sticky="nsew", padx=4, pady=4)
        self.log_text = tk.Text(right, height=8, wrap="word", state="disabled", font=("Consolas", 9))
        self.log_text.pack(fill="x", pady=(8, 0))

        self.mode.trace_add("write", self._on_mode_change)
        self._on_mode_change()

    def _build_batch_tab(self) -> None:
        frame = ttk.Frame(self.batch_tab, padding=14)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="批量上色会使用同一套风格、提示词和可选颜色参考，逐张处理文件夹中的图片。", wraplength=900).pack(anchor="w", pady=(0, 12))
        self._file_row(frame, "黑白漫画文件夹", self.batch_input_dir, self._browse_batch_input, directory=True)
        self._file_row(frame, "颜色参考图（可选）", self.batch_reference, self._browse_batch_reference)
        self._file_row(frame, "输出文件夹", self.batch_output_dir, self._browse_batch_output, directory=True)
        batch_opts = ttk.LabelFrame(frame, text="批量参数", padding=10)
        batch_opts.pack(fill="x", pady=12)
        ttk.Label(batch_opts, text="质量档位").pack(side="left")
        ttk.Combobox(batch_opts, textvariable=self.quality, values=["512（快速）", "640（平衡）", "768（推荐）"], state="readonly", width=14).pack(side="left", padx=8)
        ttk.Label(batch_opts, text="风格").pack(side="left", padx=(16, 0))
        ttk.Combobox(batch_opts, textvariable=self.style, values=list(STYLE_PROMPTS), state="readonly", width=18).pack(side="left", padx=8)
        self.batch_button = ttk.Button(frame, text="开始批量 AI 上色", command=self._start_batch)
        self.batch_button.pack(anchor="w", pady=6)
        self.batch_log = tk.Text(frame, height=22, wrap="word", state="disabled", font=("Consolas", 9))
        self.batch_log.pack(fill="both", expand=True, pady=(8, 0))

    def _file_row(self, parent, title, variable, command, directory=False) -> None:
        row = ttk.Frame(parent)
        row.pack(fill="x", pady=4)
        ttk.Label(row, text=title, width=18).pack(side="left")
        ttk.Entry(row, textvariable=variable).pack(side="left", fill="x", expand=True, padx=6)
        ttk.Button(row, text="浏览…", command=command, width=10).pack(side="left")

    def _slider(self, parent, title, variable, min_v, max_v, fmt) -> None:
        row = ttk.Frame(parent)
        row.pack(fill="x", pady=2)
        ttk.Label(row, text=title, width=16).pack(side="left")
        ttk.Scale(row, from_=min_v, to=max_v, variable=variable, orient="horizontal").pack(side="left", fill="x", expand=True, padx=8)
        value_label = ttk.Label(row, width=7)
        value_label.pack(side="right")
        def update(*_):
            try:
                value_label.configure(text=fmt % float(variable.get()))
            except Exception:
                pass
        variable.trace_add("write", update)
        update()

    def _on_mode_change(self, *_args) -> None:
        state = "normal" if self.mode.get() == "专业模式" else "disabled"
        for child in self.advanced_frame.winfo_children():
            self._set_widget_state(child, state)
        self.prompt_text.configure(state=state)

    def _set_widget_state(self, widget, state: str) -> None:
        try:
            widget.configure(state=state)
        except tk.TclError:
            pass
        for child in widget.winfo_children():
            self._set_widget_state(child, state)

    def _browse_source(self) -> None:
        path = filedialog.askopenfilename(filetypes=[("图片", "*.png *.jpg *.jpeg *.webp *.bmp *.tif *.tiff"), ("所有文件", "*.*")])
        if path:
            self.source_path.set(path)
            if not self.output_path.get():
                self.output_path.set(str(Path(path).with_name(Path(path).stem + "_colorized.png")))
            try:
                self.original_image = open_rgb(path)
                self._show_preview(self.source_preview_label, self.original_image, "source")
            except Exception as exc:
                messagebox.showerror("无法打开图片", str(exc))

    def _browse_reference(self) -> None:
        path = filedialog.askopenfilename(filetypes=[("图片", "*.png *.jpg *.jpeg *.webp *.bmp *.tif *.tiff"), ("所有文件", "*.*")])
        if path:
            self.reference_path.set(path)

    def _browse_output(self) -> None:
        path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG 图片", "*.png")])
        if path:
            self.output_path.set(path)

    def _browse_batch_input(self) -> None:
        path = filedialog.askdirectory()
        if path:
            self.batch_input_dir.set(path)

    def _browse_batch_reference(self) -> None:
        path = filedialog.askopenfilename(filetypes=[("图片", "*.png *.jpg *.jpeg *.webp *.bmp *.tif *.tiff"), ("所有文件", "*.*")])
        if path:
            self.batch_reference.set(path)

    def _browse_batch_output(self) -> None:
        path = filedialog.askdirectory()
        if path:
            self.batch_output_dir.set(path)

    def _show_preview(self, label, image: Image.Image, which: str) -> None:
        preview = fit_preview(image, (430, 560))
        if preview is None:
            return
        photo = ImageTk.PhotoImage(preview)
        label.configure(image=photo, text="")
        label.image = photo
        if which == "source":
            self.source_preview = photo
        else:
            self.result_preview = photo

    def _log_from_worker(self, message: str) -> None:
        self.events.put(("log", message))

    def _log(self, message: str, batch: bool = False) -> None:
        target = self.batch_log if batch else self.log_text
        target.configure(state="normal")
        target.insert("end", message + "\n")
        target.see("end")
        target.configure(state="disabled")

    def _check_device_async(self) -> None:
        def work():
            info = self.colorizer.diagnose()
            self.events.put(("device", info))
        threading.Thread(target=work, daemon=True).start()

    def _load_models(self) -> None:
        if self.busy:
            return
        self._begin_busy()
        def work():
            try:
                self.colorizer.load()
                self.events.put(("loaded", "本地 AI 模型已准备好。"))
            except Exception as exc:
                self.events.put(("error", str(exc)))
            finally:
                self.events.put(("worker_done", None))
        threading.Thread(target=work, daemon=True).start()

    def _settings(self) -> ColorizeSettings:
        if self.mode.get() == "简单模式":
            steps = 22
            denoise = 0.68
            control = 1.15
            ref_scale = 0.55
            preserve = True
            ink_strength = 0.30
            prompt_extra = ""
        else:
            steps = int(self.steps.get())
            denoise = float(self.denoise_strength.get())
            control = float(self.control_strength.get())
            ref_scale = float(self.reference_strength.get())
            preserve = bool(self.preserve_ink.get())
            ink_strength = float(self.ink_strength.get())
            prompt_extra = self.prompt_text.get("1.0", "end").strip()

        prompt = STYLE_PROMPTS.get(self.style.get(), STYLE_PROMPTS["日式赛璐璐"])
        prompt += ", colorize the existing black and white manga drawing"
        prompt += ", retain original faces, clothing shapes, character poses and panel composition"
        prompt += ", keep speech bubbles and lettering areas clean and readable"
        if self.reference_path.get().strip():
            prompt += ", use the supplied color reference as guidance for the established base palette and rendering style"
        if prompt_extra:
            prompt += ", " + prompt_extra

        try:
            seed = int(self.seed.get()) if self.mode.get() == "专业模式" else -1
        except ValueError:
            seed = -1
        quality = self.quality.get()
        max_edge = 512 if quality.startswith("512") else 640 if quality.startswith("640") else 768
        return ColorizeSettings(
            prompt=prompt,
            negative_prompt=DEFAULT_NEGATIVE,
            steps=max(16, min(32, steps)),
            strength=max(0.45, min(0.85, denoise)),
            controlnet_scale=max(0.5, min(1.5, control)),
            ip_adapter_scale=max(0.0, min(1.0, ref_scale)),
            max_edge=max_edge,
            seed=seed,
            preserve_original_ink=preserve,
            ink_strength=max(0.0, min(0.8, ink_strength)),
        )

    def _begin_busy(self) -> None:
        self.busy = True
        self.progress.start(12)
        for widget in (self.load_button, self.generate_button, self.batch_button):
            try:
                widget.configure(state="disabled")
            except tk.TclError:
                pass

    def _end_busy(self) -> None:
        self.busy = False
        self.progress.stop()
        for widget in (self.load_button, self.generate_button, self.batch_button):
            try:
                widget.configure(state="normal")
            except tk.TclError:
                pass

    def _start_single(self) -> None:
        if self.busy:
            return
        source_file = self.source_path.get().strip()
        out_file = self.output_path.get().strip()
        if not source_file:
            messagebox.showwarning("缺少原稿", "请先选择黑白漫画原稿。")
            return
        if not out_file:
            self._browse_output()
            out_file = self.output_path.get().strip()
            if not out_file:
                return
        ref_file = self.reference_path.get().strip() or None
        if ref_file and not Path(ref_file).is_file():
            messagebox.showerror("参考图不存在", "请选择有效的颜色参考图。")
            return
        try:
            source = open_rgb(source_file)
            reference = open_rgb(ref_file) if ref_file else None
            settings = self._settings()
        except Exception as exc:
            messagebox.showerror("输入错误", str(exc))
            return

        self.original_image = source
        self._show_preview(self.source_preview_label, source, "source")
        self._begin_busy()

        def work():
            try:
                result = self.colorizer.colorize(source, reference, settings, progress=self._log_from_worker)
                Path(out_file).parent.mkdir(parents=True, exist_ok=True)
                result.save(out_file, format="PNG")
                self.events.put(("single_done", (result, out_file)))
            except Exception as exc:
                self.events.put(("error", f"上色失败：{exc}"))
                self.events.put(("trace", traceback.format_exc()))
            finally:
                self.events.put(("worker_done", None))
        threading.Thread(target=work, daemon=True).start()

    def _start_batch(self) -> None:
        if self.busy:
            return
        input_dir = Path(self.batch_input_dir.get().strip())
        output_dir = Path(self.batch_output_dir.get().strip())
        if not input_dir.is_dir():
            messagebox.showwarning("缺少输入文件夹", "请选择存放黑白漫画页面的文件夹。")
            return
        if not self.batch_output_dir.get().strip():
            messagebox.showwarning("缺少输出文件夹", "请选择输出文件夹。")
            return
        files = sorted([p for p in input_dir.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTS])
        if not files:
            messagebox.showinfo("没有图片", "输入文件夹中没有可处理的图片。")
            return
        ref_file = self.batch_reference.get().strip() or None
        try:
            reference = open_rgb(ref_file) if ref_file else None
            settings = self._settings()
        except Exception as exc:
            messagebox.showerror("输入错误", str(exc))
            return

        self._begin_busy()
        self._log(f"发现 {len(files)} 张图片，准备逐张上色。", batch=True)

        def work():
            ok = 0
            failed = []
            try:
                output_dir.mkdir(parents=True, exist_ok=True)
                for index, path in enumerate(files, start=1):
                    self.events.put(("batch_log", f"[{index}/{len(files)}] 正在处理：{path.name}"))
                    try:
                        source = open_rgb(path)
                        result = self.colorizer.colorize(source, reference, settings, progress=self._log_from_worker)
                        destination = output_dir / f"{path.stem}_colorized.png"
                        result.save(destination, format="PNG")
                        ok += 1
                        self.events.put(("batch_log", f"  完成：{destination.name}"))
                    except Exception as exc:
                        failed.append((path.name, str(exc)))
                        self.events.put(("batch_log", f"  失败：{exc}"))
                self.events.put(("batch_summary", (ok, len(files), failed)))
            except Exception as exc:
                self.events.put(("error", str(exc)))
            finally:
                self.events.put(("worker_done", None))
        threading.Thread(target=work, daemon=True).start()

    def _open_output_folder(self) -> None:
        path = self.output_path.get().strip()
        folder = Path(path).parent if path else self._cache_dir().parent
        folder.mkdir(parents=True, exist_ok=True)
        try:
            if os.name == "nt":
                os.startfile(str(folder))
            elif os.name == "darwin":
                os.system(f'open "{folder}"')
            else:
                os.system(f'xdg-open "{folder}"')
        except Exception as exc:
            messagebox.showerror("无法打开文件夹", str(exc))

    def _poll_events(self) -> None:
        try:
            while True:
                kind, payload = self.events.get_nowait()
                if kind == "log":
                    self._log(payload)
                    self._log(payload, batch=True)
                elif kind == "device":
                    if payload.get("cuda"):
                        vram = payload.get("vram_gb")
                        text = f"GPU：{payload.get('device_name')} · 显存 {vram or '未知'} GB · CUDA 可用"
                        self.device_label.configure(text=text, foreground="#147a3d")
                    elif payload.get("torch"):
                        self.device_label.configure(text="未检测到 CUDA GPU：请检查显卡驱动和 CUDA 版 PyTorch。", foreground="#a15d00")
                    else:
                        self.device_label.configure(text="未安装 PyTorch：请先运行 install_windows.bat。", foreground="#a15d00")
                elif kind == "loaded":
                    self._log(payload)
                    messagebox.showinfo("AI 模型已加载", payload)
                elif kind == "single_done":
                    image, path = payload
                    self.generated_image = image
                    self._show_preview(self.result_preview_label, image, "result")
                    self._log(f"已导出：{path}")
                    messagebox.showinfo("上色完成", f"彩色漫画已保存：\n{path}")
                elif kind == "batch_log":
                    self._log(payload, batch=True)
                elif kind == "batch_summary":
                    ok, total, failed = payload
                    self._log(f"批量任务完成：成功 {ok}/{total}，失败 {len(failed)}。", batch=True)
                    if failed:
                        self._log("失败列表：", batch=True)
                        for name, error in failed:
                            self._log(f"{name}: {error}", batch=True)
                    messagebox.showinfo("批量上色完成", f"成功：{ok}/{total}\n失败：{len(failed)}")
                elif kind == "error":
                    messagebox.showerror("处理失败", payload)
                    self._log(payload)
                    self._log(payload, batch=True)
                elif kind == "trace":
                    self._log(payload)
                elif kind == "worker_done":
                    self._end_busy()
        except queue.Empty:
            pass
        self.root.after(150, self._poll_events)


def main() -> None:
    root = tk.Tk()
    app = MangaAIColorStudio(root)
    root.mainloop()


if __name__ == "__main__":
    main()
