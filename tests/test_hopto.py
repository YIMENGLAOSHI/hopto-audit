#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hopto-audit 测试（零第三方依赖）。"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))

import hopto_claims_audit as ha


class TestClaims(unittest.TestCase):
    def _row(self, **kw):
        base = {"id": "X", "claim": "c", "claim_scene": "实验室地面",
                "evidence_scene": "实验室地面", "evidence": "E2",
                "source": "s", "value": "1", "scope_declared": "ok"}
        base.update(kw)
        return base

    def test_negative_control_j1(self):
        r = ha.audit_row(self._row())
        self.assertFalse(r["extrapolation"])
        self.assertEqual(r["violations"], [])

    def test_scene_extrapolation_j2(self):
        r = ha.audit_row(self._row(claim_scene="洞穴"))
        self.assertTrue(r["extrapolation"])
        self.assertTrue(any("场景外推" in v for v in r["violations"]))

    def test_missing_source_e0(self):
        r = ha.audit_row(self._row(source=""))
        self.assertTrue(r["excluded"])

    def test_e0_excluded_j4(self):
        r = ha.audit_row(self._row(evidence="E0"))
        self.assertTrue(r["excluded"])


class TestMountBudget(unittest.TestCase):
    def test_force_formula(self):
        """F = m*a：200 g @20g = 39.2 N。"""
        self.assertAlmostEqual(ha.mount_force_n(200), 39.24, places=2)

    def test_unverified_without_spec_j3(self):
        rep = ha.mount_budget([{"weight_g": 200, "power_w": 10}])
        self.assertEqual(rep["status"], "UNVERIFIED")

    def test_over_budget_with_spec(self):
        rep = ha.mount_budget([{"weight_g": 200, "power_w": 10}],
                              declared_payload_g=150)
        self.assertEqual(rep["status"], "OVER")

    def test_ledger_file(self):
        import csv
        path = os.path.join(HERE, "..", "ledger", "claims.csv")
        with open(path, encoding="utf-8-sig") as f:
            rows = [ha.audit_row(r) for r in csv.DictReader(f)]
        by = {r["id"]: r for r in rows}
        self.assertTrue(by["T-01"]["violations"] == [])   # 负对照
        self.assertTrue(by["T-04"]["extrapolation"])      # 洞穴外推
        self.assertTrue(by["T-06"]["excluded"])           # E0


if __name__ == "__main__":
    unittest.main()
