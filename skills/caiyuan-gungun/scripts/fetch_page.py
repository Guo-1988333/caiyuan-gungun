#!/usr/bin/env python3
"""
财源滚滚 (caiyuan-gungun) — 统一竞品网页抓取器 (fetch_page.py)
按优先级自动降级：Crawl4AI (本地) -> Jina Reader (r.jina.ai 零部署) -> 标准 urllib 文本提取。
"""
import argparse
import asyncio
import importlib.util
import re
import sys
import urllib.error
import urllib.request

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def fetch_with_crawl4ai(url: str) -> str:
    from crawl4ai import AsyncWebCrawler

    async def _run():
        async with AsyncWebCrawler() as crawler:
            res = await crawler.arun(url=url)
            return getattr(res, "markdown", "") or getattr(res, "cleaned_html", "")

    return asyncio.run(_run())


def fetch_with_jina(url: str, timeout: int = 20) -> str:
    jina_url = f"https://r.jina.ai/{url}"
    req = urllib.request.Request(
        jina_url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CaiyuanGungun/2.3",
            "Accept": "text/markdown, text/plain;q=0.9",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def fetch_with_urllib(url: str, timeout: int = 15) -> str:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CaiyuanGungun/2.3"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        html = resp.read().decode("utf-8", errors="replace")
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", "\n", text)
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return "\n".join(lines)


def fetch_url(url: str, max_chars: int = 6000) -> dict:
    errors = []

    # 1. 尝试本地 Crawl4AI
    if importlib.util.find_spec("crawl4ai") is not None:
        try:
            content = fetch_with_crawl4ai(url)
            if content and len(content.strip()) > 80:
                return {"engine": "crawl4ai", "url": url, "content": content[:max_chars], "truncated": len(content) > max_chars}
        except Exception as exc:
            errors.append(f"crawl4ai failed: {exc}")

    # 2. 降级到 Jina Reader (零部署)
    try:
        content = fetch_with_jina(url)
        if content and len(content.strip()) > 80:
            return {"engine": "jina_reader", "url": url, "content": content[:max_chars], "truncated": len(content) > max_chars}
    except Exception as exc:
        errors.append(f"jina_reader failed: {exc}")

    # 3. 兜底 urllib
    try:
        content = fetch_with_urllib(url)
        if content and len(content.strip()) > 50:
            return {"engine": "urllib_fallback", "url": url, "content": content[:max_chars], "truncated": len(content) > max_chars}
    except Exception as exc:
        errors.append(f"urllib_fallback failed: {exc}")

    return {
        "engine": "failed",
        "url": url,
        "content": "",
        "errors": errors,
        "hint": "目标页面可能存在反爬或需登录，建议切换 browser 子代理打开，或标注 [待人工核验]。",
    }


def main():
    parser = argparse.ArgumentParser(description="统一竞品网页抓取器（自动降级）")
    parser.add_argument("url", help="要抓取的目标网页 URL")
    parser.add_argument("--max-chars", type=int, default=6000, help="最大输出字符数")
    args = parser.parse_args()

    res = fetch_url(args.url, max_chars=args.max_chars)
    print(f"# Fetch Result ({res['engine']})\nURL: {res['url']}\n")
    if res["engine"] == "failed":
        print("抓取失败：", "; ".join(res.get("errors", [])))
        print("建议：", res.get("hint", ""))
        sys.exit(1)
    print(res["content"])
    if res.get("truncated"):
        print(f"\n...[已截断至前 {args.max_chars} 字符]")


if __name__ == "__main__":
    main()
