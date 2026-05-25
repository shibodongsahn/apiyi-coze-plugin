#!/usr/bin/env python3
"""
APIYI Coze 插件 - 离线测试脚本
用法: python test_api.py --key YOUR_API_KEY [--model MODEL_ID]
"""

import argparse
import sys
import os

# 添加脚本目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "scripts"))

from apiyi_bridge import main


def run_test(api_key: str, model: str, mode: str, prompt: str = None):
    """运行单次测试"""
    os.environ["APIYI_API_KEY"] = api_key

    params = {
        "mode": mode,
        "model": model,
        "prompt": prompt or ("一只可爱的橘猫，毛茸茸的，蓝色眼睛" if mode != "text2video"
                             else "海上日落，海鸥飞翔，电影质感"),
        "size": "1024x1024" if mode != "text2video" else "1920x1080",
        "n": 1,
        "duration": 5,
    }

    print(f"\n{'='*60}")
    print(f"  测试: {mode.upper()} | 模型: {model}")
    print(f"  提示词: {params['prompt'][:50]}...")
    print(f"{'='*60}")

    result = main(params, None)

    if result.get("success"):
        print(f"  ✅ 成功！")
        if "image_urls" in result:
            for i, url in enumerate(result["image_urls"]):
                print(f"     图片 {i+1}: {url[:80]}...")
        if "video_url" in result:
            print(f"     视频: {result['video_url'][:80]}...")
    else:
        print(f"  ❌ 失败: {result.get('error', '未知错误')}")

    return result


def main_cli():
    parser = argparse.ArgumentParser(description="APIYI 插件测试工具")
    parser.add_argument("--key", required=True, help="APIYI API Key")
    parser.add_argument("--model", default="gemini-2.5-flash-image-preview", help="模型 ID")
    parser.add_argument("--mode", default="text2img", choices=["text2img", "img2img", "text2video"],
                        help="测试模式")
    parser.add_argument("--prompt", help="自定义提示词")
    parser.add_argument("--all", action="store_true", help="运行全部测试")

    args = parser.parse_args()

    if args.all:
        models = [
            ("text2img", "gemini-2.5-flash-image-preview", "Nano Banana"),
            ("text2img", "flux-dev", "Flux Dev"),
            ("text2img", "sora-image", "Sora Image"),
        ]
        for mode, model, name in models:
            run_test(args.key, model, mode, args.prompt)
    else:
        run_test(args.key, args.model, args.mode, args.prompt)


if __name__ == "__main__":
    main_cli()
