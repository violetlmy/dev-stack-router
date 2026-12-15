#!/usr/bin/env python3
"""Enterprise team AI quota utilization auditor: Fixed Seats vs Shared Org Pool."""

from dataclasses import dataclass


@dataclass
class TeamGroup:
    dept: str
    members: int
    fixed_seat_units: float
    actual_used_units: float


def audit_team_pool(groups: list[TeamGroup]) -> None:
    fixed_total = sum(g.members * g.fixed_seat_units for g in groups)
    pooled_total = sum(g.members * g.actual_used_units for g in groups)
    waste_pct = round((1 - pooled_total / fixed_total) * 100, 1)

    print("=== 团队 AI 额度利用率审计报告 ===")
    for g in groups:
        util = round((g.actual_used_units / g.fixed_seat_units) * 100, 1)
        print(f"- {g.dept} ({g.members}人): 固定席位利用率 {util}% | 闲置空转 {round(100 - util, 1)}%")
    print("-" * 52)
    print(f"按人头固定配额消耗指数 : 100.0 (整体空转率 {waste_pct}%)")
    print(f"组织共享额度池消耗指数 : {round(100 - waste_pct, 1)} (消除 {waste_pct}% 闲置损耗)")


if __name__ == "__main__":
    default_team = [
        TeamGroup("核心研发组 (CLI + Dify 工作流)", 8, 2.0, 1.30),
        TeamGroup("产品与设计组 (多模态工作空间)", 10, 1.0, 0.28),
        TeamGroup("测试与职能支持组 (文档检索总结)", 7, 1.0, 0.14),
    ]
    audit_team_pool(default_team)
