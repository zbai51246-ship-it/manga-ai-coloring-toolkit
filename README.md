# Manga AI Coloring Toolkit

An open-source project focused on practical AI-assisted manga colorization and a local Windows colorization application.

**中文简介：** 面向漫画创作者的 AI 上色工作流、提示词、角色配色规范，以及本地 AI 漫画上色软件。

## Local desktop app: Manga AI Color Studio

The project now includes the source bundle for **Manga AI Color Studio v0.1.0**, a Windows desktop prototype that runs an image-to-image diffusion model locally. The intended workflow is to import a black-and-white manga page, choose an automatic style or optional color reference, and generate a colorized PNG inside the application.

- [Download the v0.1.0 source ZIP](apps/manga-ai-color-studio/manga-ai-color-studio-v0.1.0-source.zip)
- [Chinese app guide](apps/manga-ai-color-studio/README_CN.md)
- [Engine selection and hardware notes](apps/manga-ai-color-studio/docs/ENGINE_SELECTION_CN.md)
- [Known limitations](apps/manga-ai-color-studio/docs/KNOWN_LIMITATIONS_CN.md)
- [Third-party models and licenses](apps/manga-ai-color-studio/docs/THIRD_PARTY_MODELS_AND_LICENSES.md)

### Target hardware and engine

The first prototype targets Windows 10/11, Python 3.11, an NVIDIA GPU with 8 GB VRAM, and 32 GB RAM. It uses Stable Diffusion 1.5 with Lineart ControlNet and optional IP-Adapter reference guidance. Model weights are downloaded separately on first use and are not bundled in the source archive.

**Validation status:** Python syntax checks and 4 offline image utility tests pass in the development environment. Full CUDA inference, model download, peak VRAM use, and Windows runtime have not yet been verified on the target RTX 2070 PC. The software is an early prototype, not a validated production release.

## Documentation and workflows

- [General manga colorization workflow](docs/workflow.md)
- [ChatGPT Images workflow](docs/chatgpt-image-workflow.md)
- [ChatGPT Images known limitations](docs/chatgpt-images-known-limitations.md)
- [Character color consistency](docs/color-consistency.md)
- [Quality checklist](docs/quality-checklist.md)
- [Rights and privacy](docs/rights-and-privacy.md)
- [Contributing guidelines](CONTRIBUTING.md)

## Prompts and templates

- [Strict manga recolor prompt](prompts/strict-recolor-manga-page.md)
- [ChatGPT Images recolor prompt](prompts/chatgpt-images-manga-recolor.md)
- [Character color bible](templates/character-color-bible.md)
- [Generic test log](templates/test-log.md)
- [ChatGPT Images test log](templates/chatgpt-images-test-log.md)

## Preliminary tests

Text-only records are kept in `tests/chatgpt-images/`. They describe exploratory ChatGPT image-generation results and clearly distinguish observations from unverified assumptions. Original artwork and generated images are not published unless redistribution permission is confirmed.

## Project status

This is an early-stage project. The local colorization application source bundle is published, but actual CUDA inference and hardware validation are still pending. Contributions should include reproducible steps, actual observations, and clear license information.

Do not upload private artwork, customer commissions, API keys, model weights, or confidential files.
