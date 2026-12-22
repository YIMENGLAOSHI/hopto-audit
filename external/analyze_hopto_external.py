#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""analyze_hopto_external.py — 外协挂载实测一键汇总（E-J2/E-J3）。

用法: python analyze_hopto_external.py external/data.csv
EXTERNAL_NOT_RUN：数据未到时打印状态并退出码 2。
"""
import csv
import os
import sys


def main(argv=None):
    argv = argv or sys.argv[1:]
    if not argv:
        print("（EXTERNAL_NOT_RUN：挂载实测数据未到）")
        return 2
    with open(argv[0], encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    succ = [int(r["success"]) for r in rows
            if r.get("test") == "mounted_hop_100" and r.get("success") not in (None, "")]
    if succ:
        rate = sum(succ) / len(succ)
        print("E-J2 挂载 100 跳成功率 %.1f%% -> %s" % (
            rate * 100, "达成" if rate >= 0.80 else "未达成"))
    qual = [float(r["cloud_quality_pct"]) for r in rows
            if r.get("cloud_quality_pct") not in (None, "")]
    if qual:
        print("E-J3 点云质量保留率 mean=%.1f%%（首测建阈）"
              % (sum(qual) / len(qual)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
