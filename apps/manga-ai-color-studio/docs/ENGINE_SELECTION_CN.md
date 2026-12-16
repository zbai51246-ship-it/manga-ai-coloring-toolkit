# 本地上色引擎选择说明

## 目标硬件

用户主显卡：NVIDIA GeForce RTX 2070，8 GB VRAM  
系统内存：32 GB RAM  
Intel UHD Graphics：仅作为显示/辅助设备，不承担主要模型推理。

## v0.1.0 引擎组合

- 基础图像模型：`stable-diffusion-v1-5/stable-diffusion-v1-5`
- 线稿结构约束：`lllyasviel/control_v11p_sd15_lineart`
- 可选颜色参考：`h94/IP-Adapter` 的 SD 1.5 adapter
- 推理框架：PyTorch + Hugging Face Diffusers

### 为什么这样选

1. SD 1.5 属于相对轻量的扩散底座，适合先做 8 GB 显存的本地原型。
2. Lineart ControlNet 将黑白漫画线稿作为结构条件，不需要先到外部平台生成彩色图。
3. IP-Adapter 是可选条件：没有参考图时按提示词和风格预设自动上色；提供平涂图或角色色稿时，可用它引导整体配色。
4. 引擎运行在本机，首次需要从 Hugging Face 下载模型文件；之后可使用本地缓存。

## RTX 2070 8 GB 的运行策略

- FP16 推理。
- `enable_model_cpu_offload()`，在 CPU 与 GPU 之间调度模型组件。
- Attention slicing、VAE slicing 和 VAE tiling。
- 质量档位：512、640、768 长边。
- GUI 默认 512；确认显存和速度允许后再试 640 或 768。

这些是面向该配置的工程设置，不代表已经在用户的 RTX 2070 实机完成压力测试。扩散模型也受驱动版本、后台 GPU 占用、页面尺寸和 adapter 加载情况影响。

## 为什么暂不集成其他漫画专用权重

- `qweasdd/manga-colorization-v2` 的公开仓库说明要求用户自行下载 generator/denoiser 权重，但仓库页面没有明确显示可复用的模型权重许可证。不能仅凭源代码可见就假设权重可重新分发。
- ColorComic 项目代码采用 MIT，但它的 MangaNinja 参考模式明确注明 CC BY-NC 4.0；该模式不适合直接作为没有区分用途的默认组件。
- 另一个参考图引导上色仓库声明 8 GB+ VRAM，但未见明确项目许可证，不直接复用其代码。

后续若取得明确授权，可以把漫画专用上色模型作为可选引擎适配器加入，而不是把来源和许可不清楚的权重打进安装包。

## 模型许可提示

模型与本软件代码的许可是分开的：

- Stable Diffusion v1.5：CreativeML OpenRAIL-M。
- ControlNet v1.1 Lineart：CreativeML OpenRAIL-M。
- IP-Adapter：Hugging Face 模型卡标注 Apache-2.0。

模型不会随软件 ZIP 一起分发；首次运行时由用户从各自的模型仓库下载。使用前应阅读对应模型卡及许可中的限制。不要把“本软件源代码许可证”理解成“模型权重也采用相同许可证”。
