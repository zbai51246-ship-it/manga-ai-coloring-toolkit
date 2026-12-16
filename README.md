# Manga AI Coloring Toolkit

A practical, platform-neutral resource collection for AI-assisted manga colorization.

**中文简介：** 一个面向漫画创作者的 AI 辅助上色工作流、提示词模板、角色配色一致性指南与质量检查资源库。

> **Project status:** Early documentation draft. The workflows and prompts are starting points, not claims of tested compatibility with every image model or service. Contributions and reproducible test notes are welcome.

## What this project is for

This repository helps artists plan and document AI-assisted manga colorization while keeping the original comic artwork as intact as possible.

It focuses on:

- preserving original line art, panel composition, character design, poses, and proportions;
- using an approved flat-color reference as the source of truth for established colors;
- adding cel shading, lighting, and material definition without redesigning the artwork;
- improving color consistency for recurring characters across panels and pages;
- checking text, speech bubbles, sound effects, and panel borders after generation.

## Start here

1. Read the [colorization workflow](docs/workflow.md).
2. Adapt the [strict recolor prompt](prompts/strict-recolor-manga-page.md) to your image tool.
3. Record recurring character colors with the [color bible template](templates/character-color-bible.md).
4. Review the [quality checklist](docs/quality-checklist.md) after every generation.
5. Record actual results with the [test log template](templates/test-log.md).

## Repository structure

```text
.
├── README.md
├── CONTRIBUTING.md
├── docs/
│   ├── workflow.md
│   ├── color-consistency.md
│   ├── quality-checklist.md
│   └── rights-and-privacy.md
├── prompts/
│   └── strict-recolor-manga-page.md
└── templates/
    ├── character-color-bible.md
    └── test-log.md
```

## Important limitations

Image-generation systems may alter fine linework, lettering, panel borders, or small details even when instructed not to. Always compare the output with the source image. For publication-quality work, inspect text and line art at full resolution and use manual correction where necessary.

This repository does not include manga pages or other third-party artwork. Add only material you created or have permission to share.

## Project status and contributions

This is an early-stage documentation project. The maintainers have not yet published a verified compatibility matrix or benchmark results. Please do not treat example prompts as guaranteed results.

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to suggest improvements.

## 中文说明

本项目整理 AI 辅助漫画上色的可复用流程，重点是尽量保留原稿，而不是重新设计画面。

核心原则：

- 保留原始线稿、分镜、人物造型、动作和比例；
- 以已确认的平涂参考图作为颜色依据；
- 只在既有颜色基础上增强赛璐璐阴影、光照和材质表现；
- 维护角色跨格、跨页的配色一致性；
- 每次生成后检查对白、拟声词、气泡、边框和线稿。

目前仓库处于早期文档整理阶段，尚未完成不同模型或平台的系统测试。欢迎提交真实测试记录和改进建议。
