#!/usr/bin/env python3
"""批量测试脚本：测试多个模型，保存截图到 screenshots/"""
import base64
import json
import os
import sys
import time
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "scripts"))
from apiyi_bridge import main, _headers, _check_response
import requests

API_KEY = "sk-jOKJapgOF4fUWNdbA73aDdDbBd7c40828154F029FbBdAd0c"
SCREENSHOTS = os.path.join(os.path.dirname(__file__), "screenshots")
os.environ["APIYI_API_KEY"] = API_KEY

def save_result(model, mode, result, tag=""):
    """保存测试结果截图"""
    model_dir = os.path.join(SCREENSHOTS, mode.replace("2", "_2_"))
    os.makedirs(model_dir, exist_ok=True)
    
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    if result.get("success"):
        image_urls = result.get("image_urls", [])
        for i, url in enumerate(image_urls):
            ext = "png"
            if url.startswith("data:"):
                # base64 inline
                header, data = url.split(",", 1)
                raw = base64.b64decode(data)
                fname = f"{model.replace('/', '_')}_{tag}_{ts}_{i}.{ext}"
                fpath = os.path.join(model_dir, fname)
                with open(fpath, "wb") as f:
                    f.write(raw)
                print(f"  📸 保存: {fpath}")
            elif url.startswith("http"):
                ext = url.split(".")[-1].split("?")[0] or "jpg"
                fname = f"{model.replace('/', '_')}_{tag}_{ts}_{i}.{ext}"
                fpath = os.path.join(model_dir, fname)
                resp = requests.get(url, timeout=30)
                with open(fpath, "wb") as f:
                    f.write(resp.content)
                print(f"  📸 保存: {fpath}")
        
        video_url = result.get("video_url", "")
        if video_url:
            ext = "mp4"
            fname = f"{model.replace('/', '_')}_{tag}_{ts}.{ext}"
            fpath = os.path.join(model_dir, fname)
            resp = requests.get(video_url, timeout=60)
            with open(fpath, "wb") as f:
                f.write(resp.content)
            print(f"  🎬 保存: {fpath}")
    else:
        print(f"  ❌ 失败: {result.get('error', '?')}")

def test_model(mode, model, prompt, tag="", params_extra=None):
    """测试单个模型"""
    print(f"\n{'='*60}")
    print(f"  测试: {mode} | 模型: {model}")
    print(f"  提示词: {prompt[:60]}...")
    print(f"{'='*60}")
    
    params = {
        "mode": mode,
        "model": model,
        "prompt": prompt,
        "size": "1024x1024" if mode != "text2video" else "1920x1080",
        "n": 1,
    }
    if params_extra:
        params.update(params_extra)
    if mode == "text2video":
        params["duration"] = 5
    
    try:
        result = main(params, None)
        save_result(model, mode, result, tag)
        return result.get("success", False)
    except Exception as e:
        print(f"  ❌ 异常: {e}")
        return False

# =====================================================================
# 测试计划
# =====================================================================
tests = [
    # 文生图 - 核心模型
    ("text2img", "gemini-2.5-flash-image-preview", "一只可爱的橘猫，毛茸茸的，蓝色眼睛，坐在窗台上", "cat"),
    ("text2img", "flux-dev", " sunset over mountains, digital art style, vibrant colors", "sunset"),
    ("text2img", "sora-image", " Q版卡通风格，可爱少女，粉色头发，大眼睛", "anime_girl"),
    ("text2img", "gpt-image-1-mini", "一只柯基犬在草地上奔跑，阳光明媚", "corgi"),
    ("text2img", "flux-kontext-pro", "a cyberpunk city street at night, neon lights, rain, cinematic lighting", "cyberpunk"),
    
    # 视频生成
    ("text2video", "sora-2", "海上日落，海鸥飞翔，金色夕阳，电影质感", "sunset"),
]

total = len(tests)
passed = 0

for mode, model, prompt, tag in tests:
    ok = test_model(mode, model, prompt, tag)
    if ok:
        passed += 1
    # 模型间加个小间隔
    time.sleep(1)

print(f"\n{'='*60}")
print(f"  测试完成: {passed}/{total} 通过")
print(f"  截图已保存到 screenshots/ 目录")
print(f"{'='*60}")
