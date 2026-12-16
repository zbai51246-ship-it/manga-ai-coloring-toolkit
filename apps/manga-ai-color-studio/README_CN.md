# Manga AI Color Studio v0.1.0

**真正的本地 AI 漫画上色软件原型**，不是外部平台生成后的图片合成工具。

导入黑白漫画原稿，选择风格；可以直接自动上色，也可以提供一张彩色参考图引导色彩。模型在本地运行，不需要 API Key。首次使用需要联网下载模型权重。

## 适配目标硬件

- NVIDIA RTX 2070 8 GB VRAM
- 32 GB RAM
- Windows 10/11 64-bit
- Python 3.11 64-bit

Intel UHD Graphics 不承担主要 AI 推理；软件优先使用 NVIDIA CUDA。

## v0.1.0 功能

- 单张黑白漫画直接 AI 上色。
- 自动上色：不提供参考图，使用风格预设和可编辑提示词。
- 参考图引导：提供平涂图/角色配色图，使用 IP-Adapter 引导整体色彩。
- 日式赛璐璐、柔和动画、韩漫平涂、复古漫画风格预设。
- 专业参数：上色自由度、线稿结构约束、参考图影响力、推理步数、随机种子。
- 可选恢复原稿墨线，注意它可能产生双线，因此默认强度较低。
- 512 / 640 / 768 长边质量档位。
- 批量处理文件夹中的漫画页面。
- 本地 PNG 输出。

## Windows 安装

1. 安装 Python 3.11 64-bit：<https://www.python.org/downloads/windows/>。
2. 解压项目文件夹。
3. 双击 `install_windows.bat`。脚本会创建虚拟环境、安装 CUDA 版 PyTorch 和其他依赖。
4. 双击 `check_gpu.bat`，确认识别到 NVIDIA GeForce RTX 2070。
5. 双击 `run_windows.bat` 启动软件。

如果安装脚本里的 CUDA 12.8 wheel 不适用于当前驱动，请先查看 PyTorch 官方安装选择器：<https://pytorch.org/get-started/locally/>。

## 首次使用

首次点击“开始 AI 上色”会从 Hugging Face 下载基础模型、Lineart ControlNet 和 IP-Adapter。需要稳定网络和数 GB 可用空间；建议预留至少 15 GB 磁盘空间。下载完成后会保存在：

`%LOCALAPPDATA%\MangaAIColorStudio\models`

之后的图像推理不需要 API Key，也不会把漫画图片发送到外部图像生成服务。

## 两种上色方式

### 自动上色

只选择黑白原稿，选择一个风格预设，点击“开始 AI 上色”。可以在专业模式中补充英文颜色描述，例如：

`blonde hair, gray sleeveless top, dark navy trousers, purple outfit for the background character`

### 参考图引导

选择黑白原稿，再选择颜色参考图。参考图可以是角色色稿、平涂页或你已经确认的颜色版本。IP-Adapter 用于引导整体色彩与视觉风格，不保证每个像素或 HEX 色值完全一致。

## 8 GB 显存建议

- 第一次先用 512 质量档位确认流程能够运行。
- 正常运行后再尝试 640 或 768。
- 出现显存不足时，关闭其他占用 GPU 的程序，降低质量档位，减少推理步数，必要时先不使用颜色参考图。
- 8 GB 是目标配置，不代表任意驱动和设置下一定不会 OOM。

## 当前限制

这是第一版可运行原型，不是最终商业级模型。SD 1.5 是通用底座，漫画专用程度有限；ControlNet 能约束线稿结构，但不能保证脸、手、文字或服装细节完全不变。整页高分辨率分块、OCR 文字保护、局部重绘蒙版、跨页角色记忆将在后续版本研究。

详见：
- `docs/ENGINE_SELECTION_CN.md`
- `docs/KNOWN_LIMITATIONS_CN.md`
- `docs/THIRD_PARTY_MODELS_AND_LICENSES.md`

## 源码测试

安装普通依赖后运行图像工具测试：

```bat
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

模型推理测试必须在安装 CUDA 版 PyTorch、下载模型后于支持 CUDA 的电脑完成。
