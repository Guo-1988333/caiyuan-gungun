#!/usr/bin/env python3
"""
财源滚滚 (caiyuan-gungun) — 全行业 4 套财务模型算账器 (roi_calculator.py)
支持保守 / 中性 / 乐观三档测算，杜绝拍脑袋。

模型列表 (--model):
  1. light_service  : 轻资产 / 数字产品 / AI定制 / 咨询外包
  2. ecommerce_pod  : 电商 / 跨境 / 贸易 / POD 一件代发
  3. offline_store  : 本地生活 / 实体门店 / 社区工作室
  4. b2b_project    : B2B 企服 / 招投标 / 供应链撮合
"""
import argparse
import json
import math
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SCENARIOS = [
    ("保守", 0.65, 1.15),  # 成交/客单偏保守，成本/损耗偏高
    ("中性", 1.00, 1.00),
    ("乐观", 1.35, 0.90),
]


def calc_light_service(p: dict) -> dict:
    price = float(p.get("price", 49.9))
    var_cost = float(p.get("variable_cost", 5.0))
    platform_fee_rate = float(p.get("platform_fee_rate", 0.02))
    hours_per_order = float(p.get("hours_per_order", 0.5))
    fixed_monthly = float(p.get("fixed_monthly_cost", 100.0))
    target_monthly_profit = float(p.get("target_monthly_profit", 5000.0))
    click_rate = float(p.get("click_rate", 0.05))
    inquiry_rate = float(p.get("inquiry_rate", 0.08))
    close_rate = float(p.get("close_rate", 0.25))

    rows = []
    for name, rev_mult, cost_mult in SCENARIOS:
        eff_var = var_cost * cost_mult + price * platform_fee_rate
        unit_profit = price - eff_var
        margin = (unit_profit / price * 100) if price > 0 else 0
        hourly_wage = (unit_profit / hours_per_order) if hours_per_order > 0 else 0
        breakeven_orders = math.ceil(fixed_monthly / unit_profit) if unit_profit > 0 else -1
        orders_needed = math.ceil((target_monthly_profit + fixed_monthly) / unit_profit) if unit_profit > 0 else -1
        eff_close = min(0.95, close_rate * rev_mult)
        daily_orders = round(orders_needed / 30.0, 2) if orders_needed > 0 else -1
        daily_inquiries = round(daily_orders / eff_close, 1) if (daily_orders > 0 and eff_close > 0) else -1
        daily_views = int(math.ceil(daily_inquiries / (click_rate * inquiry_rate))) if (daily_inquiries > 0 and click_rate * inquiry_rate > 0) else -1
        monthly_hours = round(orders_needed * hours_per_order, 1) if orders_needed > 0 else -1

        rows.append({
            "scenario": name,
            "unit_profit": round(unit_profit, 2),
            "gross_margin_pct": round(margin, 1),
            "hourly_wage": round(hourly_wage, 1),
            "breakeven_orders": breakeven_orders,
            "orders_for_target": orders_needed,
            "monthly_hours_needed": monthly_hours,
            "daily_inquiries_needed": daily_inquiries,
            "daily_views_needed": daily_views,
        })
    return {"model": "light_service", "target_monthly_profit": target_monthly_profit, "scenarios": rows}


def calc_ecommerce_pod(p: dict) -> dict:
    price = float(p.get("price", 69.9))
    cogs = float(p.get("cogs", 18.0))
    shipping = float(p.get("shipping", 5.0))
    platform_fee_rate = float(p.get("platform_fee_rate", 0.05))
    refund_rate = float(p.get("refund_rate", 0.08))
    ad_cost_per_order = float(p.get("ad_cost_per_order", 10.0))
    fixed_monthly = float(p.get("fixed_monthly_cost", 500.0))
    target_monthly_profit = float(p.get("target_monthly_profit", 10000.0))

    rows = []
    for name, rev_mult, cost_mult in SCENARIOS:
        eff_refund = min(0.6, refund_rate * cost_mult)
        eff_ad = ad_cost_per_order * cost_mult
        # 有效净营收扣减退货损失（退货白亏往返运费/平台费）
        net_rev = price * (1 - eff_refund)
        unit_cost = cogs * (1 - eff_refund * 0.5) + shipping + price * platform_fee_rate + eff_ad
        unit_profit = net_rev - unit_cost
        margin = (unit_profit / price * 100) if price > 0 else 0
        # 投流保本 ROI = 售价 / 投流前毛利
        pre_ad_profit = net_rev - (unit_cost - eff_ad)
        breakeven_roi = round(price / pre_ad_profit, 2) if pre_ad_profit > 0 else -1
        orders_needed = math.ceil((target_monthly_profit + fixed_monthly) / unit_profit) if unit_profit > 0 else -1
        daily_orders = round(orders_needed / 30.0, 1) if orders_needed > 0 else -1

        rows.append({
            "scenario": name,
            "effective_refund_pct": round(eff_refund * 100, 1),
            "unit_profit": round(unit_profit, 2),
            "net_margin_pct": round(margin, 1),
            "breakeven_ad_roi": breakeven_roi,
            "orders_for_target": orders_needed,
            "daily_orders_needed": daily_orders,
        })
    return {"model": "ecommerce_pod", "target_monthly_profit": target_monthly_profit, "scenarios": rows}


def calc_offline_store(p: dict) -> dict:
    initial_capex = float(p.get("initial_capex", 80000.0))  # 装修+设备+押金
    monthly_rent = float(p.get("monthly_rent", 6000.0))
    monthly_staff = float(p.get("monthly_staff", 8000.0))
    monthly_utilities = float(p.get("monthly_utilities", 1500.0))
    avg_ticket = float(p.get("avg_ticket", 88.0))
    gross_margin_rate = float(p.get("gross_margin_rate", 0.65))
    daily_customers = float(p.get("daily_customers", 15.0))

    monthly_fixed = monthly_rent + monthly_staff + monthly_utilities
    rows = []
    for name, rev_mult, cost_mult in SCENARIOS:
        eff_customers = daily_customers * rev_mult
        eff_fixed = monthly_fixed * cost_mult
        monthly_rev = eff_customers * avg_ticket * 30.0
        monthly_gross = monthly_rev * gross_margin_rate
        monthly_net = monthly_gross - eff_fixed
        breakeven_rev = (eff_fixed / gross_margin_rate) if gross_margin_rate > 0 else -1
        breakeven_daily_orders = round(breakeven_rev / (30.0 * avg_ticket), 1) if (breakeven_rev > 0 and avg_ticket > 0) else -1
        payback_months = round(initial_capex / monthly_net, 1) if monthly_net > 0 else -1

        rows.append({
            "scenario": name,
            "daily_customers": round(eff_customers, 1),
            "monthly_revenue": round(monthly_rev, 0),
            "monthly_net_profit": round(monthly_net, 0),
            "breakeven_monthly_rev": round(breakeven_rev, 0),
            "breakeven_daily_orders": breakeven_daily_orders,
            "payback_months": payback_months,
        })
    return {"model": "offline_store", "initial_capex": initial_capex, "scenarios": rows}


def calc_b2b_project(p: dict) -> dict:
    contract_value = float(p.get("contract_value", 5000.0))
    delivery_cost = float(p.get("delivery_cost", 1200.0))
    tax_rate = float(p.get("tax_rate", 0.03))
    bd_cost_per_deal = float(p.get("bd_cost_per_deal", 500.0))
    hours_per_deal = float(p.get("hours_per_deal", 16.0))
    payment_days = int(p.get("payment_days", 30))
    deals_per_month = float(p.get("deals_per_month", 4.0))

    rows = []
    for name, rev_mult, cost_mult in SCENARIOS:
        eff_deals = deals_per_month * rev_mult
        eff_cost = delivery_cost * cost_mult + bd_cost_per_deal * cost_mult + contract_value * tax_rate
        deal_profit = contract_value - eff_cost
        margin = (deal_profit / contract_value * 100) if contract_value > 0 else 0
        hourly_wage = (deal_profit / hours_per_deal) if hours_per_deal > 0 else 0
        monthly_profit = deal_profit * eff_deals
        # 估算账期垫资压力
        receivables_float = round(eff_deals * contract_value * (payment_days / 30.0), 0)

        rows.append({
            "scenario": name,
            "deals_per_month": round(eff_deals, 1),
            "deal_net_profit": round(deal_profit, 2),
            "net_margin_pct": round(margin, 1),
            "effective_hourly_wage": round(hourly_wage, 1),
            "monthly_net_profit": round(monthly_profit, 0),
            "receivables_float": receivables_float,
        })
    return {"model": "b2b_project", "payment_days": payment_days, "scenarios": rows}


DISPATCH = {
    "light_service": calc_light_service,
    "ecommerce_pod": calc_ecommerce_pod,
    "offline_store": calc_offline_store,
    "b2b_project": calc_b2b_project,
}


def format_markdown(res: dict) -> str:
    lines = [f"## 商业死账三档测算 (`{res['model']}`)\n"]
    rows = res["scenarios"]
    if not rows:
        return "\n".join(lines)
    headers = list(rows[0].keys())
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("| " + " | ".join([":---"] * len(headers)) + " |")
    for r in rows:
        lines.append("| " + " | ".join(str(r[h]) for h in headers) + " |")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="财源滚滚全行业 4 套财务模型算账器")
    parser.add_argument("--model", required=True, choices=list(DISPATCH.keys()), help="财务模型类型")
    parser.add_argument("--params", required=True, help="JSON 字符串参数或 JSON 文件路径")
    parser.add_argument("--format", choices=["json", "markdown"], default="markdown", help="输出格式")
    args = parser.parse_args()

    try:
        if args.params.strip().startswith("{"):
            params = json.loads(args.params)
        else:
            with open(args.params, "r", encoding="utf-8") as f:
                params = json.load(f)
    except Exception as exc:
        print(f"参数解析失败: {exc}", file=sys.stderr)
        sys.exit(1)

    res = DISPATCH[args.model](params)
    if args.format == "json":
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(format_markdown(res))


if __name__ == "__main__":
    main()
