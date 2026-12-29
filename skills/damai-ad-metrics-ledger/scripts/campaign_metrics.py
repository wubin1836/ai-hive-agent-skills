#!/usr/bin/env python3
"""Read one aggregate JSON locally. No networking, writes, credentials or dependencies."""
import argparse
import json
import re
from datetime import date
from decimal import Decimal, InvalidOperation, localcontext
from pathlib import Path


def number(value, integer=False):
    if isinstance(value, bool) or value is None:
        raise ValueError("数值必须显式提供，不能使用布尔值或null")
    raw = str(value)
    if not re.fullmatch(r"\d+(?:\.\d{1,6})?", raw) or len(raw) > 24:
        raise ValueError("需非负十进制数，最多6位小数，不使用逗号或科学计数法")
    try:
        d = Decimal(raw)
    except InvalidOperation as exc:
        raise ValueError("无效数值") from exc
    if integer and d != d.to_integral_value():
        raise ValueError("计数不能是小数")
    return d


def ratio(a, b):
    if not b:
        return None
    with localcontext() as ctx:
        ctx.prec = 64
        return str((a / b).quantize(Decimal("0.000001")))


def calculate(data):
    if not isinstance(data, dict):
        raise ValueError("只接受单一窗口的JSON对象；不自动合并币种或周期")
    required = {"period_start", "period_end", "timezone", "currency", "order_basis", "refund_basis",
                "impressions", "clicks", "orders", "spend", "revenue", "refunds"}
    if set(data) != required:
        raise ValueError("字段缺失或未知字段；请按example.json输入，不传客户资料")
    try:
        start = date.fromisoformat(data["period_start"])
        end = date.fromisoformat(data["period_end"])
    except (TypeError, ValueError) as exc:
        raise ValueError("日期需为YYYY-MM-DD") from exc
    if end < start:
        raise ValueError("结束日期早于开始日期")
    if not isinstance(data["currency"], str) or not re.fullmatch(r"[A-Z]{3}", data["currency"]):
        raise ValueError("必须标注一种三字母币种；脚本不做汇率转换")
    if not isinstance(data["timezone"], str) or not data["timezone"].strip():
        raise ValueError("需记录报告时区")
    if data["order_basis"] not in {"click_attributed", "mixed_attributed"}:
        raise ValueError("订单口径必须明确为click_attributed或mixed_attributed")
    if data["refund_basis"] not in {"same_order_cohort", "cash_period"}:
        raise ValueError("退款需注明同订单群或现金周期口径")
    nums = {k: number(data[k], k in {"impressions", "clicks", "orders"})
            for k in ("impressions", "clicks", "orders", "spend", "revenue", "refunds")}
    n = nums
    notes = ["CTR与转化率输出为0到1的比值，不是百分数字符串。", "ROAS不是利润或增量回报，不含成本税费；脚本不能验证导出数据的真实性。"]
    click_cvr = ratio(n["orders"], n["clicks"]) if data["order_basis"] == "click_attributed" else None
    if data["order_basis"] != "click_attributed":
        notes.append("混合归因订单不可据此计算点击成交率。")
    comparable = data["refund_basis"] == "same_order_cohort"
    if comparable and n["refunds"] > n["revenue"]:
        raise ValueError("同一订单群退款大于收入：先核对币种、税费与退款范围")
    if not comparable:
        notes.append("现金周期退款可能来自旧订单，不输出可比净收入或净ROAS。")
    if not n["impressions"] or not n["clicks"] or not n["orders"] or not n["spend"]:
        notes.append("零分母对应指标为null，不写0、不推断无穷回报。")
    return {
        "context": {k: data[k] for k in ("period_start", "period_end", "timezone", "currency", "order_basis", "refund_basis")},
        "ctr_ratio": ratio(n["clicks"], n["impressions"]),
        "click_conversion_ratio": click_cvr,
        "cost_per_reported_order": ratio(n["spend"], n["orders"]),
        "gross_roas": ratio(n["revenue"], n["spend"]),
        "net_revenue_same_cohort": str(n["revenue"] - n["refunds"]) if comparable else None,
        "net_roas_same_cohort": ratio(n["revenue"] - n["refunds"], n["spend"]) if comparable else None,
        "notes": notes,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="单一窗口聚合JSON文件；不要包含客户身份数据")
    args = parser.parse_args()
    try:
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
        print(json.dumps(calculate(data), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"输入检查失败：{exc}\n")


if __name__ == "__main__":
    main()
