#!/usr/bin/env python3
"""
微信公众号草稿发布脚本

使用方式：
    python3 scripts/publish_to_wechat.py \
        --title "文章标题" \
        --content article.html \
        --cover cover.jpg \
        --author "作者名" \
        --digest "摘要（可选，不超过64字）"

环境变量（必须提前设置，禁止硬编码密钥）：
    WX_APPID     — 公众号 AppID
    WX_APPSECRET — 公众号 AppSecret
"""

from __future__ import annotations

import argparse
import os
import time
from pathlib import Path

import requests

WECHAT_API_BASE = "https://api.weixin.qq.com/cgi-bin"

# 内存级 token 缓存（生产环境建议替换为文件或 Redis 缓存）
_token_cache: dict = {"token": None, "expires_at": 0.0}


def get_access_token() -> str:
    """获取 access_token，自动处理缓存与过期刷新。"""
    now = time.time()
    if _token_cache["token"] and now < _token_cache["expires_at"] - 60:
        return _token_cache["token"]  # type: ignore[return-value]

    app_id = os.environ.get("WX_APPID")
    app_secret = os.environ.get("WX_APPSECRET")
    if not app_id or not app_secret:
        raise EnvironmentError(
            "请先设置环境变量 WX_APPID 和 WX_APPSECRET，禁止将密钥写入代码。"
        )

    resp = requests.get(
        f"{WECHAT_API_BASE}/token",
        params={
            "grant_type": "client_credential",
            "appid": app_id,
            "secret": app_secret,
        },
        timeout=10,
    )
    resp.raise_for_status()
    data: dict = resp.json()

    if "errcode" in data:
        raise RuntimeError(f"获取 access_token 失败：{data}")

    _token_cache["token"] = data["access_token"]
    _token_cache["expires_at"] = now + int(data["expires_in"])
    return _token_cache["token"]  # type: ignore[return-value]


def upload_image(image_path: str) -> str:
    """上传封面图到微信永久素材库，返回 media_id。"""
    token = get_access_token()
    path = Path(image_path)
    suffix = path.suffix.lower()
    mime_map = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png"}
    mime_type = mime_map.get(suffix, "image/jpeg")

    with open(path, "rb") as f:
        resp = requests.post(
            f"{WECHAT_API_BASE}/material/add_material",
            params={"access_token": token, "type": "image"},
            files={"media": (path.name, f, mime_type)},
            timeout=30,
        )
    resp.raise_for_status()
    data = resp.json()
    if data.get("errcode", 0) != 0:
        raise RuntimeError(f"上传封面图失败：{data}")
    return data["media_id"]


def add_draft(
    title: str,
    content: str,
    thumb_media_id: str,
    author: str = "",
    digest: str = "",
) -> str:
    """新建草稿，返回草稿 media_id。"""
    token = get_access_token()
    payload = {
        "articles": [
            {
                "title": title,
                "author": author,
                "digest": digest[:64] if digest else title[:64],
                "content": content,
                "thumb_media_id": thumb_media_id,
                "need_open_comment": 1,
                "only_fans_can_comment": 0,
            }
        ]
    }
    resp = requests.post(
        f"{WECHAT_API_BASE}/draft/add",
        params={"access_token": token},
        json=payload,
        timeout=15,
    )
    resp.raise_for_status()
    data = resp.json()
    if data.get("errcode", 0) != 0:
        raise RuntimeError(f"创建草稿失败：{data}")
    return data["media_id"]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="将文章发布到微信公众号草稿箱",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--title", required=True, help="文章标题")
    parser.add_argument("--content", required=True, help="HTML 文章内容文件路径")
    parser.add_argument("--cover", required=True, help="封面图文件路径（JPG/PNG）")
    parser.add_argument("--author", default="", help="作者名称（可选）")
    parser.add_argument("--digest", default="", help="文章摘要，不超过64字（可选）")
    args = parser.parse_args()

    content_path = Path(args.content)
    if not content_path.exists():
        raise FileNotFoundError(f"文章内容文件不存在：{args.content}")

    cover_path = Path(args.cover)
    if not cover_path.exists():
        raise FileNotFoundError(f"封面图文件不存在：{args.cover}")

    print("📤 正在上传封面图...")
    thumb_media_id = upload_image(str(cover_path))
    print(f"✅ 封面图上传成功，media_id: {thumb_media_id}")

    content_html = content_path.read_text(encoding="utf-8")

    print("📝 正在创建草稿...")
    draft_id = add_draft(
        title=args.title,
        content=content_html,
        thumb_media_id=thumb_media_id,
        author=args.author,
        digest=args.digest,
    )
    print(f"✅ 草稿创建成功！media_id: {draft_id}")
    print("👉 请登录公众平台草稿箱查看并发布：https://mp.weixin.qq.com")


if __name__ == "__main__":
    main()
