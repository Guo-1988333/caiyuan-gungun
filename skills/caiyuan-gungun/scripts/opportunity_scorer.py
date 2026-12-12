#!/usr/bin/env python3
"""
财源滚滚 (caiyuan-gungun) — 全行业五维加权评分与红线熔断排序器 (opportunity_scorer.py)

支持 3 套场景权重预设 (--profile):
  - side_hustle : 个人轻副业（默认，重低资金/7天试单）
  - entity_biz  : 实体/电商创业（重盈利与复购壁垒）
  - b2b_scale   : B2B/供应链/团队（重壁垒与现金流/账期）

输入 JSON 列表，每项包含:
  {
    "name": "路线名称",
    "sector": "所属行业板块",
    "demand": 1..10,      # 需求真实度
    "lightweight": 1..10, # 启动轻量化
    "profit": 1..10,      # 盈利与人效
    "moat": 1..10,        # 差异化与壁垒
    "compliance": 1..10,  # 合规与现金流安全
    "redline_violation": false, # 可选，true 则触发一票否决熔断
    "redline_reason": ""        # 可选，红线熔断原因
  }
"""
import argparse
import json
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

PROFILES = {
    "side_hustle": {"demand": 0.30, "lightweight": 0.25, "profit": 0.20, "moat": 0.10, "compliance": 0.15},
    "entity_biz":  {"demand": 0.30, "lightweight": 0.15, "profit": 0.25, "moat": 0.15, "compliance": 0.15},
    "b2b_scale":   {"demand": 0.30, "lightweight": 0.10, "profit": 0.25, "moat": 0.20, "compliance": 0.15},
}


def grade(score: float) -> str:
    if score >= 80:
        return "S级 (立刻7天试单)"
    if score >= 65:
        return "A级 (优质备选)"
    if score >= 50:
        return "B级 (需降本/换切口)"
    return "C级 (建议放弃)"


def score_items(items: list, profile: str) -> dict:
    weights = PROFILES[profile]
    evaluated = []

    for item in items:
        redline = bool(item.get("redline_violation", False))
        if redline:
            evaluated.append({
                "name": item.get("name", "未命名路线"),
                "sector": item.get("sector", "-"),
                "score": 0.0,
                "grade": "REJECTED (红线熔断)",
                "reason": item.get("redline_reason", "触发全行业合规/法律绝对红线"),
            })
            continue

        raw = 0.0
        for dim, w in weights.items():
            val = max(0.0, min(10.0, float(item.get(dim, 5.0))))
            raw += val * w * 10.0
        total = round(raw, 1)
        evaluated.append({
            "name": item.get("name", "未命名路线"),
            "sector": item.get("sector", "-"),
            "score": total,
            "grade": grade(total),
            "reason": item.get("note", ""),
        })

    # 非熔断按总分降序，熔断沉底
    evaluated.sort(key=lambda x: (0 if x["grade"].startswith("REJECTED") else 1, x["score"]), reverse=True)
    top3 = [x["name"] for x in evaluated if not x["grade"].startswith("REJECTED")][:3]

    return {
        "profile": profile,
        "weights": weights,
        "top3": top3,
        "ranked": evaluated,
    }


def main():
    parser = argparse.ArgumentParser(description="财源滚滚五维加权评分与红线熔断排序器")
    parser.add_argument("--profile", choices=list(PROFILES.keys()), default="side_hustle", help="场景权重预设")
    parser.add_argument("--input", required=True, help="JSON 字符串数组或 JSON 文件路径")
    parser.add_argument("--format", choices=["json", "markdown"], default="markdown", help="输出格式")
    args = parser.parse_args()

    try:
        if args.input.strip().startswith("["):
            items = json.loads(args.input)
        else:
            with open(args.input, "r", encoding="utf-8") as f:
                items = json.load(f)
    except Exception as exc:
        print(f"输入解析失败: {exc}", file=sys.stderr)
        sys.exit(1)

    res = score_items(items, args.profile)
    if args.format == "json":
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return

    print(f"## 商机五维加权排行 (`profile={res['profile']}`)\n")
    print("| 排名 | 路线名称 | 板块 | 总分 | 评级 | 备注/熔断原因 |")
    print("| :---: | :--- | :--- | :---: | :--- | :--- |")
    for idx, row in enumerate(res["ranked"], start=1):
        print(f"| {idx} | {row['name']} | {row['sector']} | {row['score']} | {row['grade']} | {row['reason']} |")
    if res["top3"]:
        print("\n**TOP 3 推荐试单**：" + " / ".join(res["top3"]))


if __name__ == "__main__":
    main()
