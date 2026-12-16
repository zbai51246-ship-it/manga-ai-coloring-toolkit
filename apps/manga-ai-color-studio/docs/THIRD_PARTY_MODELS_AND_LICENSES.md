# Third-party Models and Licenses

This application does not bundle third-party model weights. It downloads models from their respective public repositories at first use.

| Component | Repository | Repository card license | Role |
|---|---|---|---|
| Stable Diffusion v1.5 | https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5 | CreativeML OpenRAIL-M | Base image-to-image diffusion model |
| ControlNet v1.1 Lineart | https://huggingface.co/lllyasviel/control_v11p_sd15_lineart | CreativeML OpenRAIL-M | Line-art structural conditioning |
| IP-Adapter | https://huggingface.co/h94/IP-Adapter | Apache-2.0 | Optional reference-image guidance |
| Diffusers | https://github.com/huggingface/diffusers | Apache-2.0 | Inference framework |
| PyTorch | https://github.com/pytorch/pytorch | BSD-style | Tensor and GPU runtime |

The license of this application's own source code does not override the licenses or usage restrictions of model weights and dependencies. Review the exact repository model card and license before use, especially before redistribution or commercial use. The application does not download or redistribute weights from repositories whose license status is unclear.
