"""
APIYI 综合插件 - Python 核心脚本
支持文生图、图生图、视频生成、多模型调用
"""

import requests
import os
import json
import time
from typing import Optional, List, Dict, Any


# ============================================================
# 主入口
# ============================================================

def main(params: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    Coze 插件主入口

    Args:
        params: 输入参数
            mode: text2img | img2img | text2video
            model: 模型 ID
            prompt: 内容描述
            size: 尺寸 (默认 1024x1024)
            n: 数量 (图片模式, 1-4)
            image_url: 原图 URL (img2img 模式)
            duration: 视频时长秒 (视频模式, 默认 5)
        context: Coze 上下文（提供凭证）

    Returns:
        dict: {success, image_urls|video_url|error, ...}
    """
    # 获取输入
    mode = params.get("mode", "text2img")
    prompt = params.get("prompt", "").strip()
    model = params.get("model", "gemini-2.5-flash-image-preview")

    # 获取 API Key
    api_key = _get_api_key(context)

    # 校验
    if not api_key:
        return error_result("请配置 API 易 API Key（凭证名称：apiyi_key）")
    if not prompt:
        return error_result("请输入内容描述")

    try:
        if mode == "text2img":
            return _handle_text2img(params, api_key)
        elif mode == "img2img":
            return _handle_img2img(params, api_key)
        elif mode == "text2video":
            return _handle_text2video(params, api_key)
        else:
            return error_result(f"不支持的模式：{mode}，可选：text2img / img2img / text2video")
    except requests.RequestException as e:
        return error_result(f"网络请求失败：{str(e)}")
    except Exception as e:
        return error_result(f"处理异常：{str(e)}")


# ============================================================
# 内部处理函数
# ============================================================

def _handle_text2img(params: Dict[str, Any], api_key: str) -> Dict[str, Any]:
    """文生图"""
    model = params.get("model", "gemini-2.5-flash-image-preview")
    prompt = params.get("prompt", "")
    size = params.get("size", "1024x1024")
    n = min(max(params.get("n", 1), 1), 4)

    url = "https://api.apiyi.com/v1/images/generations"
    headers = _headers(api_key)

    body = _build_image_body(model, prompt, size, n)
    resp = requests.post(url, headers=headers, json=body, timeout=120)
    data = _check_response(resp)

    image_urls = _extract_image_urls(data)
    return {
        "success": True,
        "image_urls": image_urls,
        "model": model,
        "size": size,
        "count": len(image_urls),
    }


def _handle_img2img(params: Dict[str, Any], api_key: str) -> Dict[str, Any]:
    """图生图/编辑"""
    model = params.get("model", "flux-kontext-max")
    prompt = params.get("prompt", "")
    image_url = params.get("image_url", "")
    size = params.get("size", "1024x1024")
    n = min(max(params.get("n", 1), 1), 4)

    if not image_url:
        return error_result("图生图模式需要提供 image_url")

    url = "https://api.apiyi.com/v1/images/edits"
    headers = _headers(api_key)

    body = {
        "model": model,
        "image": image_url,
        "prompt": prompt,
        "n": n,
        "size": size,
    }

    # Flux Kontext Max 不需要 size
    if "flux-kontext" in model:
        body.pop("size", None)

    resp = requests.post(url, headers=headers, json=body, timeout=120)
    data = _check_response(resp)

    image_urls = _extract_image_urls(data)
    return {
        "success": True,
        "image_urls": image_urls,
        "model": model,
        "count": len(image_urls),
    }


def _handle_text2video(params: Dict[str, Any], api_key: str) -> Dict[str, Any]:
    """文本生成视频"""
    model = params.get("model", "sora-2")
    prompt = params.get("prompt", "")
    duration = params.get("duration", 5)
    size = params.get("size", "1920x1080")

    # 第一步：创建视频生成任务
    url = "https://api.apiyi.com/v1/video/generations"
    headers = _headers(api_key)

    body = {
        "model": model,
        "prompt": prompt,
        "duration": str(duration),
        "size": size,
        "n": 1,
    }

    resp = requests.post(url, headers=headers, json=body, timeout=60)
    data = _check_response(resp)

    task_id = data.get("id", "")
    if not task_id:
        return error_result("创建视频任务失败：未返回任务 ID")

    # 第二步：轮询任务状态
    status_url = f"https://api.apiyi.com/v1/video/generations/{task_id}"
    max_wait = 300  # 最长等待 5 分钟
    poll_interval = 5
    waited = 0

    while waited < max_wait:
        time.sleep(poll_interval)
        waited += poll_interval

        status_resp = requests.get(status_url, headers=headers, timeout=15)
        status_data = _check_response(status_resp)

        task_status = status_data.get("status", "")
        if task_status == "completed" or task_status == "succeeded":
            video_url = ""
            # 不同 API 的返回结构不同
            if "output" in status_data:
                video_url = status_data["output"].get("video_url", "")
            elif "data" in status_data:
                video_url = status_data["data"][0].get("url", "")
            elif "url" in status_data:
                video_url = status_data["url"]

            return {
                "success": True,
                "video_url": video_url or status_data.get("url", ""),
                "model": model,
                "duration": duration,
                "task_id": task_id,
            }

        elif task_status in ("failed", "error"):
            error_msg = status_data.get("error", {}).get("message", "视频生成失败")
            return error_result(error_msg)

    return error_result("视频生成超时，请稍后查询任务状态")


# ============================================================
# 工具函数
# ============================================================

def _get_api_key(context: Any) -> Optional[str]:
    """从上下文中获取 API Key"""
    if context:
        key = getattr(context, "apiyi_key", None) or getattr(context, "apiyi_api_key", None)
        if key:
            return key
    return os.getenv("APIYI_API_KEY") or os.getenv("APIYI_KEY")


def _headers(api_key: str) -> Dict[str, str]:
    return {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }


def _check_response(resp: requests.Response) -> dict:
    """检查 HTTP 响应，失败时抛出异常"""
    if not resp.ok:
        try:
            err = resp.json()
            msg = err.get("error", {}).get("message", resp.text[:200])
        except Exception:
            msg = resp.text[:200]
        raise RuntimeError(f"API 返回 {resp.status_code}：{msg}")
    return resp.json()


def _build_image_body(model: str, prompt: str, size: str, n: int) -> dict:
    """根据模型构建请求体"""
    size = size or "1024x1024"
    n = min(max(n, 1), 4)

    # Flux 系列用 aspect_ratio
    if model in (
        "flux-pro", "flux-dev", "flux-schnell",
        "flux-kontext-pro", "flux-kontext-max",
    ) or model.startswith("black-forest-labs/"):
        return {
            "model": model,
            "prompt": prompt,
            "n": n,
            "aspect_ratio": _size_to_aspect(size),
            "prompt_upsampling": True,
        }

    # GPT-Image-2-All/VIP 特殊参数
    if model in ("gpt-image-2-all", "gpt-image-2-vip"):
        return {
            "model": model,
            "prompt": prompt,
            "n": n,
            "size": size,
        }

    # DALL-E 3 只支持单张（apiyi 上不支持 style）
    if model in ("dall-e-3", "chatgpt-dall-e-3", "openai/dall-e-3"):
        return {
            "model": model,
            "prompt": prompt,
            "n": 1,
            "size": size,
            "quality": "hd",
        }

    # Sora Image / GPT-Image-1-Mini
    if model in ("sora-image", "chatgpt-image-1-mini"):
        return {
            "model": model,
            "prompt": prompt,
            "n": min(n, 2),
            "size": size,
        }

    # Nano Banana 系列
    if model in (
        "gemini-3-pro-image", "gemini-3.1-flash-image-preview",
        "gemini-2.5-flash-image-preview",
    ):
        return {
            "model": model,
            "prompt": prompt,
            "n": n,
            "size": size,
            "generate_images": True,
        }

    # 默认标准格式（确保 Seedream 系列有最小尺寸）
    if any(k in model for k in ("seedream", "seed-")):
        if size:
            w, h = size.split("x")
            pixels = int(w) * int(h)
            if pixels < 3686400:
                size = "1920x1920"
    return {
        "model": model,
        "prompt": prompt,
        "n": n,
        "size": size,
    }


def _extract_image_urls(data: dict) -> List[str]:
    """从 API 响应中提取图片 URL 列表"""
    urls = []
    for item in data.get("data", []):
        if "url" in item:
            urls.append(item["url"])
        elif "b64_json" in item:
            b64 = item["b64_json"]
            if not b64.startswith("data:"):
                b64 = f"data:image/png;base64,{b64}"
            urls.append(b64)
    return urls


def _size_to_aspect(size: str) -> str:
    """尺寸 -> 宽高比（Flux 系列）"""
    mapping = {
        "1024x1024": "1:1", "1792x1024": "16:9",
        "1024x1792": "9:16", "1920x1080": "16:9",
        "1080x1920": "9:16", "1536x1024": "3:2",
        "1024x1536": "2:3",
    }
    return mapping.get(size, "1:1")


def error_result(msg: str) -> Dict[str, Any]:
    return {"success": False, "error": str(msg)}
