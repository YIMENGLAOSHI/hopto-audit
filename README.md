# hopto-audit — HopTo/Hop-1 主张限定条件审计（garden-feasibility 00 号执行线）

> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Python` · 最近推送 2026-12-24 · 提交历史见 [commits](https://github.com/YIMENGLAOSHI/hopto-audit/commits/main) · **research-os 方法与执行线**
> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

场景外推审计（E1 官网 vs E2 实验室）+ 跳跃挂载动载荷预算工具。
零第三方依赖（Python 3.8+），判据冻结于代码。

## 一键复现

```
python tools/hopto_claims_audit.py --budget-demo   # J1-J4
python -m unittest discover tests                  # 8 tests
```

## 核心结论（docs/RESULTS.md）

- **「可用于洞穴测绘」= 场景外推**：证据只覆盖实验室地面，洞穴零实测
  ——不得当已验证能力引用（G4 缺口确认）。
- **「可挂载相机和 LiDAR」无接口承诺**：250 g 挂载 @20g = **49.1 N** 动载荷，
  但厂商无载荷规格 → 一切挂载方案 UNVERIFIED。
- E2 底座干净：20g 跳跃 3.6 m + 反力估计闭环（主张=证据场景）。

## 目录

- `tools/hopto_claims_audit.py` — 场景外推审计 + 挂载预算
- `ledger/claims.csv` — 6 条主张（含负对照 T-01、E0 排除 T-06）
- `docs/` — 方法与结论
- `external/` — C-HO2 外协五件套（规格获取+挂载实测，EXTERNAL_NOT_RUN）
- `tests/` — 8 项 unittest
