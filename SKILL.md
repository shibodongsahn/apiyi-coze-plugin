---
name: APIYI 图像视频生成
description: 支持文生图、图生图、视频生成、多模型选择（Nano Banana、Flux、GPT-Image、SeeDance）、多尺寸、多图生成的一站式插件
---

# APIYI 图像视频生成插件

支持文生图、图生图、视频生成、多模型选择、多尺寸、多图生成。通过 API易 平台调用 300+ AI 模型，低价访问 GPT、Claude、Gemini、Flux 等。

## 支持功能

- ✅ **文生图**：输入文字描述，生成高质量图片
- ✅ **图生图**：上传原图 + 描述，智能编辑（风格转换、局部修改）
- ✅ **视频生成**：文字描述生成视频（VEO 3.1）
- ✅ **20+ 模型支持**：Nano Banana、GPT-Image、Flux、SeeDance 等
- ✅ **多尺寸选择**：正方形、横版 16:9、竖版 9:16 等 7 种
- ✅ **批量生成**：一次生成 1-4 张图片
- ✅ **8 个工作流模板**：电商/封面/头像/插画/编辑/壁纸/短视频/宣传片

## 配置参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `mode` | string | 是 | 模式：`text2img` / `img2img` / `text2video` |
| `model` | string | 是 | 模型 ID（见下方支持列表） |
| `prompt` | string | 是 | 内容描述 |
| `size` | string | 否 | 图片尺寸（默认 1024x1024） |
| `n` | number | 否 | 生成数量 1-4（图片模式，默认 1） |
| `image_url` | string | 图生图时必填 | 原图 URL |
| `duration` | number | 视频模式 | 视频时长（秒，默认 5） |

### 凭证配置

- **凭证名称**：`apiyi_key`
- **类型**：API Key
- **域名**：`api.apiyi.com`

## 使用方式

### 文生图
```
生成一只可爱的橘猫，1024x1024，用 Nano Banana 模型
```

### 图生图
```
把这张照片转成梵高风格 [上传图片]
使用 Flux Kontext Max 模型
```

### 视频生成
```
海上日落，海鸥飞翔，电影质感，生成 10 秒视频
用 VEO 3.1 模型
```

## 支持模型

### 图像生成（25+ 个模型）
- **Nano Banana 系列**：`nano-banana`、`nano-banana-2`、`nano-banana-pro`、`gemini-2.5-flash-image-preview`、`gemini-3.1-flash-image-preview`、`gemini-3-pro-image-preview`
- **GPT-Image 系列**：`gpt-image-1`、`gpt-image-1-mini`、`gpt-image-1.5`、`gpt-image-2`、`gpt-image-2-all`、`gpt-image-2-vip`
- **Flux 系列**：`flux-dev`、`flux-pro`、`flux-pro-1.1`、`flux-2-pro`、`flux-2-max`、`flux-schnell`、`flux-kontext-pro`、`flux-kontext-max`
- **其他**：`seedream-4-5-251128`、`seedream-5-0-260128`、`dall-e-3`、`grok-2-image`

### 视频生成（2 个模型）
- `veo-3.1-fast-generate-preview`（Google VEO 3.1 快速生成）
- `veo-3.1-generate-preview`（Google VEO 3.1 高清生成）
