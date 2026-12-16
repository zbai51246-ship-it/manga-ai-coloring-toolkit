# Local AI Manga Color Studio — Engine Selection (v0.1.0)

## Product direction

The project direction is a Windows desktop application that colorizes black-and-white manga locally. The user should not need to colorize the page in an external website first.

## Target hardware

- NVIDIA GeForce RTX 2070, 8 GB VRAM
- 32 GB system RAM
- Windows 10/11 64-bit
- Python 3.11 64-bit

The NVIDIA GPU is used for inference. The Intel UHD Graphics device is not the target AI inference device.

## Selected prototype pipeline

| Component | Model | Purpose |
|---|---|---|
| Base model | [Stable Diffusion v1.5](https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5) | Local image-to-image color generation |
| Structure guidance | [ControlNet v1.1 Lineart](https://huggingface.co/lllyasviel/control_v11p_sd15_lineart) | Constrain generation using the original manga line art |
| Optional palette/style reference | [IP-Adapter SD 1.5](https://huggingface.co/h94/IP-Adapter) | Guide palette and rendering style from a user-supplied color reference |
| Inference framework | [Diffusers](https://github.com/huggingface/diffusers) + PyTorch | Local model execution |

The application supports two paths: automatic colorization using a style preset and written color instructions, or reference-guided colorization using an optional flat-color/character reference image.

## 8 GB memory strategy

The GUI defaults to the 512 (fast) working-size option. The application also offers 640 and 768 options. The prototype is configured for FP16, model CPU offload, attention slicing, VAE slicing/tiling, and proportion-preserving resizing.

These are engineering settings, not proof of completed RTX 2070 inference tests. Actual VRAM use and speed depend on driver version, other GPU applications, page dimensions, and whether IP-Adapter is active.

## Model license notes

- Stable Diffusion v1.5 model card: CreativeML OpenRAIL-M.
- ControlNet Lineart model card: CreativeML OpenRAIL-M.
- IP-Adapter repository: Apache-2.0.

Model weights are downloaded from their respective repositories on first use and are not bundled in the source package. The application code license does not replace model licenses. Read the full model cards and license terms before redistributing outputs or using the models commercially.

The prototype does not bundle models whose license status could not be clearly confirmed.

## Source publication

The v0.1.0 application source is published as browsable files in:

`apps/manga-ai-color-studio/`

This directory contains the Chinese guide, desktop GUI entry point, local inference engine, image utilities, Windows install/GPU-check/launch scripts, requirements, tests, changelog, and MIT application-code license. Model weights and local caches are excluded.

## Current validation status

- Python syntax checks: passed.
- Offline image utility tests: 4 passed.
- Full CUDA model download and inference: not yet verified.
- Peak VRAM and runtime on the user's RTX 2070: not yet verified.
- Windows runtime and batch-script behavior on the user's PC: not yet verified.
- Not a specialized manga-trained model yet; color quality and preservation require real-page evaluation.

The first model download requires an internet connection and several GB of free disk space. Once downloaded, supported inference runs locally and does not require an API key.

See the app's `README_CN.md` and `docs/KNOWN_LIMITATIONS_CN.md` for installation and practical limitations.
