#!/usr/bin/env python3
"""
财源滚滚 (caiyuan-gungun) — 可插拔开源底座环境探针 (probe_env.py)
检测本机是否已安装/配置 Crawl4AI、Scrapling、AKShare、TrendRadar、RSSHub、changedetection.io 等增强能力，
并输出当前可用的情报通道与无感降级路径。零外部依赖，纯标准库运行。
"""
import argparse
import importlib.util
import json
import os
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def has_python_pkg(pkg_name: str) -> bool:
    return importlib.util.find_spec(pkg_name) is not None


def scan_mcp_configs() -> dict:
    """扫描 Antigravity 常见 MCP 配置文件，检查是否配置了开源增强 MCP 服务。"""
    candidates = [
        Path.home() / ".gemini" / "antigravity" / "mcp_config.json",
        Path.home() / ".gemini" / "config" / "mcp_config.json",
    ]
    found_servers = set()
    for cfg in candidates:
        if cfg.is_file():
            try:
                data = json.loads(cfg.read_text(encoding="utf-8"))
                servers = data.get("mcpServers", {})
                if isinstance(servers, dict):
                    for name in servers.keys():
                        found_servers.add(name.lower())
            except Exception:
                pass
    return {
        "trendradar_mcp": any("trendradar" in s or "trend" in s for s in found_servers),
        "firecrawl_mcp": any("firecrawl" in s for s in found_servers),
        "aktools_mcp": any("akshare" in s or "aktools" in s for s in found_servers),
        "changedetection_mcp": any("changedetection" in s for s in found_servers),
        "detected_mcp_names": sorted(found_servers),
    }


def probe() -> dict:
    pkgs = {
        "crawl4ai": has_python_pkg("crawl4ai"),
        "scrapling": has_python_pkg("scrapling"),
        "akshare": has_python_pkg("akshare"),
        "playwright": has_python_pkg("playwright"),
    }
    mcps = scan_mcp_configs()
    env_hints = {
        "rsshub_url": bool(os.environ.get("RSSHUB_BASE_URL")),
        "changedetection_url": bool(os.environ.get("CHANGEDETECTION_URL")),
    }

    channels = {
        "hot_radar": "TrendRadar MCP" if mcps["trendradar_mcp"] else "内置 search_web + last30days (零部署降级)",
        "rss_feeds": "RSSHub (已配置)" if env_hints["rsshub_url"] else "search_web 定向站内检索 (零部署降级)",
        "page_fetch": (
            "Crawl4AI (本地高精度)"
            if pkgs["crawl4ai"]
            else (
                "Scrapling (自适应防反爬)"
                if pkgs["scrapling"]
                else (
                    "Firecrawl MCP"
                    if mcps["firecrawl_mcp"]
                    else "Jina Reader (r.jina.ai) + browser 子代理 (零部署降级)"
                )
            )
        ),
        "macro_industry_data": (
            "AKShare Python / AKTools MCP"
            if (pkgs["akshare"] or mcps["aktools_mcp"])
            else "search_web 公开统计 + 标[待人工核验] (零部署降级)"
        ),
        "competitor_monitor": (
            "changedetection.io"
            if (mcps["changedetection_mcp"] or env_hints["changedetection_url"])
            else "手动触发 teardown 定期复查 (零部署降级)"
        ),
    }

    return {
        "status": "ok",
        "python_packages": pkgs,
        "mcp_services": mcps,
        "env_hints": env_hints,
        "active_channels": channels,
    }


def main():
    parser = argparse.ArgumentParser(description="探测财源滚滚开源情报底座可用性")
    parser.add_argument("--format", choices=["json", "markdown"], default="markdown", help="输出格式")
    args = parser.parse_args()

    result = probe()
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    print("## 财源滚滚 · 开源情报底座探测结果\n")
    print("| 能力通道 | 当前启用策略 |")
    print("| :--- | :--- |")
    labels = {
        "hot_radar": "全网热点雷达 (`radar`)",
        "rss_feeds": "全行业订阅源 (`radar`)",
        "page_fetch": "竞品网页提取 (`teardown`)",
        "macro_industry_data": "宏观/行业硬数据 (`audit`)",
        "competitor_monitor": "长期竞品盯盘 (`复盘`)",
    }
    for k, label in labels.items():
        print(f"| {label} | {result['active_channels'][k]} |")


if __name__ == "__main__":
    main()
