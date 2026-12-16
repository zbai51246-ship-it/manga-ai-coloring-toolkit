# Manga AI Coloring Toolkit

A practical, platform-neutral resource collection for AI-assisted manga colorization.

**中文简介：** 一个面向漫画创作者的 AI 辅助上色工作流、提示词模板、角色配色一致性指南与质量检查资源库。

> **Project status:** Early documentation draft. Workflows and prompts are starting points, not claims of tested compatibility with every image model or service. Contributions and reproducible test notes are welcome.

## What this project is for

This repository helps artists plan and document AI-assisted manga colorization while keeping the original comic artwork as intact as possible.

It focuses on:

- preserving original line art, panel composition, character design, poses, and proportions;
- using an approved flat-color reference as the source of truth for established colors;
- adding cel shading, lighting, and material definition without redesigning the artwork;
- improving color consistency for recurring characters across panels and pages;
- checking text, speech bubbles, sound effects, and panel borders after generation.

## Start here

1. Read the [general colorization workflow](docs/workflow.md).
2. For ChatGPT, follow the [ChatGPT Images manga workflow](docs/chatgpt-image-workflow.md).
3. Adapt the [ChatGPT manga recolor prompt](prompts/chatgpt-images-manga-recolor.md).
4. Record recurring character colors with the [color bible template](templates/character-color-bible.md).
5. Review the [quality checklist](docs/quality-checklist.md) after every generation.
6. Record real results with the [ChatGPT Images test log](templates/chatgpt-images-test-log.md).
7. Review the [first two-reference page test](tests/chatgpt-images/2026-12-16-two-reference-page-recolor.md), the [line-art preservation exploration](tests/chatgpt-images/2026-12-16-line-art-preservation-exploration.md), and the [single-panel pilot](tests/chatgpt-images/2026-12-16-single-panel-colorization-pilot.md).

## Local AI colorization application

The project now includes a Windows desktop application track: **Manga AI Color Studio**. Its goal is to colorize black-and-white manga locally, with automatic and optional reference-guided modes. The v0.1.0 prototype uses Stable Diffusion 1.5 + Lineart ControlNet + optional IP-Adapter. It targets RTX 2070-class 8 GB GPUs with memory-saving settings, but full CUDA inference still requires validation on the target Windows PC.

See [local engine selection and validation status](docs/local-ai-color-studio-v0.1.md). The source bundle is currently delivered separately and has not yet been checked into this repository.

## ChatGPT Images focus

The first platform-specific track documents an upload-and-edit workflow for manga pages:

- Image 1: original line art or the page to be recolored.
- Image 2: approved flat-color reference, when available.
- Pilot a single panel before attempting a full page.
- Make one targeted revision at a time.
- Inspect lettering, line art, panel borders, and character colors manually.

See [ChatGPT Images workflow](docs/chatgpt-image-workflow.md) and [known limitations](docs/chatgpt-images-known-limitations.md).

## Repository structure

```text
.
├── README.md
├── CONTRIBUTING.md
├── docs/
│   ├── workflow.md
│   ├── chatgpt-image-workflow.md
│   ├── chatgpt-images-known-limitations.md
│   ├── color-consistency.md
│   ├── quality-checklist.md
│   ├── rights-and-privacy.md\n│   └── local-ai-color-studio-v0.1.md
├── prompts/
│   ├── strict-recolor-manga-page.md
│   └── chatgpt-images-manga-recolor.md
├── templates/
│   ├── character-color-bible.md
│   ├── test-log.md
│   └── chatgpt-images-test-log.md
└── tests/
    └── chatgpt-images/
        ├── 2026-12-16-two-reference-page-recolor.md\n        ├── 2026-12-16-line-art-preservation-exploration.md\n        └── 2026-12-16-single-panel-colorization-pilot.md
```

## Important limitations

Image-generation systems may alter fine linework, lettering, panel borders, or small details even when instructed not to. Local selection tools may also affect areas outside the highlighted region. Always compare output with the source image. For publication-quality work, inspect text and line art at full resolution and use manual correction where necessary.

This repository does not include manga pages or other third-party artwork. Add only material you created or have permission to share.

## Project status and contributions

This is an early-stage documentation project. The ChatGPT-specific workflow now has three preliminary records: an initial two-reference page run, a line-art preservation exploration with two candidate outputs, and a single-panel pilot. The single-panel result broadly followed the reference palette but still regenerated linework and local structure. None of these tests establishes pixel-perfect preservation or a repeatable benchmark. The source and output images are not included, so the records are not independently reproducible from this repository.

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to suggest improvements. Please label actual observations separately from assumptions or expected behavior.

## 中文说明

本项目整理 AI 辅助漫画上色的可复用流程，重点是尽量保留原稿，而不是重新设计画面。

第一条平台专用流程优先支持 ChatGPT 图片生成/编辑，采用“原始漫画 + 平涂参考”的双图方式。先用单格测试，再处理整页；每轮只修改一个明确问题，并检查线稿、对白、气泡、拟声词、边框和角色配色。

目前 ChatGPT 专用流程已有三份初步测试记录：双图整页上色、线稿保护探索，以及单格试色。单格结果基本跟随参考配色，但仍重新绘制了线稿和局部结构。现有测试均不能证明像素级保留，也未构成可重复的基准测试。原稿和生成图未公开，其他人暂时无法独立复现。欢迎提交获得授权、可复现的测试记录、问题和改进建议。
