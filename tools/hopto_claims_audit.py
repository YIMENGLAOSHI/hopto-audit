#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hopto_claims_audit.py — HopTo/Hop-1 主张限定条件审计 + 挂载预算工具。

来源：garden-feasibility cases 00（HopTo / Hop-1 洞穴测绘功能），路线 R2 预研。

核心审计问题（立项书）：从「能跳」（E2 实验室）到「能测绘」（E1 官网）
之间有大量未核实现——**证据覆盖场景**与**主张场景**的差就是场景外推。

预注册判据（冻结）：
  J1  负对照：主张场景 = 证据场景（都声明「实验室地面」）-> PASS。
  J2  场景外推：主张声称场景（如洞穴）超出证据覆盖场景（实验室地面）
      -> SCENE_EXTRAPOLATION（不可当已验证能力引用）。
  J3  挂载预算：20 g 跳跃加速度 x 传感器质量 -> 安装动载荷；厂商未声明
      载荷/接口规格 -> UNVERIFIED（官网「可挂载」主张不得当接口承诺）。
  J4  E0 主张（Hop-1 测绘规格）显式排除，不得进入任何结论。
"""

import argparse
import csv
import os
import sys

REQUIRED = ["id", "claim", "claim_scene", "evidence_scene", "evidence",
            "source", "value", "scope_declared"]
JUMP_ACCEL_G = 20.0    # Hopcopter 公开 20g 跳跃加速度（E2）


def audit_row(row):
    violations, notes = [], []
    row = {k: (v.strip() if isinstance(v, str) else v) for k, v in row.items()}
    ev = row.get("evidence", "E0")
    excluded = ev == "E0"
    claim_scene = row.get("claim_scene", "")
    ev_scene = row.get("evidence_scene", "")
    extrapolation = False

    if claim_scene and ev_scene and claim_scene != ev_scene:
        extrapolation = True
        violations.append("场景外推：主张[%s]超出证据覆盖[%s] -> 不可当已验证能力"
                          % (claim_scene, ev_scene))
    if not row.get("source"):
        violations.append("缺 source -> E0")
        excluded = True
    return {"id": row.get("id", "?"), "claim": row.get("claim", "?"),
            "claim_scene": claim_scene, "evidence_scene": ev_scene,
            "evidence": ev, "excluded": excluded,
            "extrapolation": extrapolation,
            "violations": violations, "notes": notes}


def mount_force_n(payload_g, accel_g=JUMP_ACCEL_G):
    """安装动载荷：F = m * a（跳跃冲击峰值）。"""
    return payload_g / 1000.0 * accel_g * 9.81


def mount_budget(sensors, declared_payload_g=None):
    """sensors: list of dict(name, weight_g, power_w)。返回预算报告。"""
    total_g = sum(s.get("weight_g", 0.0) for s in sensors)
    total_w = sum(s.get("power_w", 0.0) for s in sensors)
    force = mount_force_n(total_g)
    report = {"total_weight_g": total_g, "total_power_w": total_w,
              "mount_force_n": round(force, 1),
              "payload_spec": declared_payload_g}
    if declared_payload_g is None:
        report["status"] = "UNVERIFIED"  # J3：无厂商载荷规格
    else:
        report["status"] = "OK" if total_g <= declared_payload_g else "OVER"
    return report


def main(argv=None):
    ap = argparse.ArgumentParser(description="HopTo/Hop-1 主张审计 + 挂载预算")
    base = os.path.join(os.path.dirname(__file__), "..", "ledger")
    ap.add_argument("--claims", default=os.path.join(base, "claims.csv"))
    ap.add_argument("--budget-demo", action="store_true",
                    help="输出 JT16+相机挂载预算演示")
    args = ap.parse_args(argv)

    with open(args.claims, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError("空台账")
    missing = [c for c in REQUIRED if c not in rows[0].keys()]
    if missing:
        raise ValueError("缺列: %s" % missing)
    results = [audit_row(r) for r in rows]
    for r in results:
        flag = ("EXCLUDED(E0)" if r["excluded"] and not r["extrapolation"] else
                "SCENE_EXTRAPOLATION" if r["extrapolation"] else
                "EXCLUDED(E0)" if r["excluded"] else "OK")
        print("%-5s %-22s %s" % (r["id"], r["claim"][:20], flag))
        for v in r["violations"]:
            print("      !", v)
    if args.budget_demo:
        budget = mount_budget(
            [{"name": "Hesai JT16", "weight_g": 200, "power_w": 10},
             {"name": "相机模组", "weight_g": 50, "power_w": 3}])
        print("挂载预算演示:", budget)
    print("---")
    print("rows=%d extrapolation=%d excluded=%d" % (
        len(results),
        sum(1 for r in results if r["extrapolation"]),
        sum(1 for r in results if r["excluded"])))
    assert any(not r["violations"] and not r["excluded"] for r in results), \
        "J1 负对照失败"
    return 0


if __name__ == "__main__":
    sys.exit(main())
