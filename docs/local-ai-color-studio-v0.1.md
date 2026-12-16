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

The prototype is configured for FP16, model CPU offload, attention slicing, VAE slicing/tiling, and 512/640/768 long-edge working sizes. The first-run default is 512 to reduce the risk of out-of-memory errors. Higher settings should be tested on the target PC before routine use.

These are engineering targets, not proof of completed RTX 2070 inference tests. Real VRAM use depends on the driver, other GPU applications, page dimensions, and whether IP-Adapter is active.

## Model license notes

- Stable Diffusion v1.5 model card: CreativeML OpenRAIL-M.
- ControlNet Lineart model card: CreativeML OpenRAIL-M.
- IP-Adapter repository: Apache-2.0.

Model weights are downloaded from their respective repositories on first use and are not bundled in the source package. The application code license does not replace model licenses. Read the full model cards and license terms before redistributing outputs, weights, or using the models in commercial contexts.

The prototype does not bundle the MangaNinja reference model (CC BY-NC 4.0) or model weights whose redistribution/use license could not be clearly confirmed.

## Current status

- Desktop GUI and local inference adapter implemented in the v0.1.0 source package.
- Offline image utility tests: 4 passed.
- UI module import and syntax checks: passed in the development environment.
- Not yet verified: first-run model download, full CUDA inference, VRAM peak, and Windows runtime on the user's RTX 2070.
- Not a specialized manga-trained model yet; color quality and preservation require real-page evaluation.
- First-run model download requires an internet connection and several GB of free disk space. After download, inference is local and does not require an API key.

See the source package README and `docs/KNOWN_LIMITATIONS_CN.md` for setup and limitations.
