#!/usr/bin/env python3
"""CLI benchmark for individual AI Coding seat vs pay-as-you-go API routing."""

import argparse
from dataclasses import dataclass


@dataclass
class DevWorkload:
    scene: str
    active_days: int
    daily_in_m: float
    daily_out_m: float


def evaluate_workload(
    w: DevWorkload,
    seat_monthly_usd: float = 20.0,
    api_in_per_m: float = 3.0,
    api_out_per_m: float = 15.0,
) -> dict:
    monthly_api = w.active_days * (w.daily_in_m * api_in_per_m + w.daily_out_m * api_out_per_m)
    ratio = round(monthly_api / seat_monthly_usd, 2)
    if ratio >= 3.0:
        arch = "固定月度席位 + 云端独立 Linux 常驻托管 (移动端审阅 git diff)"
    elif ratio >= 1.2:
        arch = "固定月度席位主力 + 三协议统一按量 API 网关补峰"
    else:
        arch = "纯按量三协议统一 API 网关 (OpenAI / Anthropic / Gemini)"
    return {
        "scene": w.scene,
        "api_equiv_usd": round(monthly_api, 2),
        "ratio_vs_seat": f"{ratio}x",
        "recommended_stack": arch,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="AI Coding Seat vs Pay-As-You-Go Router")
    parser.add_argument("--days", type=int, default=0, help="Custom active coding days/month")
    parser.add_argument("--in-m", type=float, default=0.0, help="Daily input tokens (millions)")
    parser.add_argument("--out-m", type=float, default=0.0, help="Daily output tokens (millions)")
    parser.add_argument("--seat-usd", type=float, default=20.0, help="Fixed monthly seat price (USD)")
    args = parser.parse_args()

    if args.days > 0:
        samples = [DevWorkload("Custom Developer Workload", args.days, args.in_m, args.out_m)]
    else:
        samples = [
            DevWorkload("重度后端重构 (Claude Code 长周期任务)", 22, 1.40, 0.35),
            DevWorkload("全栈独立开发 (日常交互编码 + 单测)", 24, 0.85, 0.20),
            DevWorkload("低频自动化脚本与多模型评测", 15, 0.18, 0.04),
        ]

    for item in samples:
        res = evaluate_workload(item, seat_monthly_usd=args.seat_usd)
        print(
            f"[{res['scene']}] 按量折算: ${res['api_equiv_usd']} "
            f"(相当于固定席位 {res['ratio_vs_seat']}) -> {res['recommended_stack']}"
        )


if __name__ == "__main__":
    main()
