# 协议引用（PROTOCOLS）

本仓是 `frontier-watch` 协议体系的**被审计方**，不是协议定义方。协议正文与版本历史在
[frontier-watch](https://github.com/YIMENGLAOSHI/frontier-watch)，本文件只做两件事：声明本仓适用哪些协议、声明本仓对外数字在哪里。

## 1. 适用协议

| 协议 | 名称 | 对本仓的约束力 |
|---|---|---|
| [REPRO-004](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/40-repro-audit.md) | 复现双门 | **强制**。任何"复现/重现"结论须 `reproduced = numeric_match AND execution_audit_passed`；只对数字不对执行，记 `numeric_only`，不得称复现 |
| [STAT-006](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/60-stat-integrity.md) | 统计完整性 | **强制**。多指标对比须报校正方法（Bonferroni/Holm/FDR）；阴性结论须给 MDE；合并结果须报 `I²`；置信度须报 ECE 与分箱 |
| [EVAL-005](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/50-agent-eval.md) | Agent 评估 | **条件强制**。本仓若使用 LLM/Agent 做抽取、判定、评级，须同时报 `pass@k` 与 `pass^k` 及 95% CI |
| [FA-001](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/10-formal-acceptance.md) | 形式化接受 | **条件强制**。本仓若出现形式化验证/机器证明宣称，须给三证与 `trust_anchor` |
| [DATA-003](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/30-synthetic-data-admission.md) | 合成数据准入 | **条件强制**。本仓若引入合成数据，须过六件套准入，禁止未声明用途的合成样本混入评测 |
| [SIM-002](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/20-residual-attribution.md) | 残差三分解 | **条件强制**。本仓若做仿真/外推，须把误差拆为模型形式、参数、状态漂移三层 |

「条件强制」= 触发即强制，未触发须在 `protocols/claims.json` 里显式写 `not_applicable` 及理由；不写视为未声明。

## 2. 对外数字的声明入口

本仓所有对外宣称的量化结论登记在 [protocols/claims.json](protocols/claims.json)。未登记的数字按描述性信息处理，不构成结论。

字段定义见 [docs/90-unified-ci.md](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/90-unified-ci.md)。

## 3. CI 门禁

`.github/workflows/protocols.yml` 在每次 push / PR 时调用 `frontier-watch/tools/protocol_check.py`
校验声明文件。退出码 0 通过、1 有警告、2 存在 unsupported。

本地复现：

```bash
python .frontier-watch/tools/protocol_check.py --claims protocols/claims.json --docs .
```

## 4. 反面证据

本仓若产出了被推翻的宣称，须同时登记到 [counter-evidence](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/70-counter-evidence.md) 的格式中：具体数字、可追溯来源、明确失效机制。三者缺一不入库。

## 5. 本仓专属条款

本仓 `claims` 为空，唯一带数字的候选是预注册判据「250 g 挂载、100 跳、成功率 ≥80%」。本节只声明判据与结果的边界，以及该判据的引用完整性要求。

**5.1 ≥80% 是判据，不是结果。** 该数字定义的是「判定为通过的阈值」，不构成"成功率已达 80%"这一观测。本仓文档中凡出现该数字，须标明其出处为 `external/PREREGISTRATION.md` 的判据。

**5.2 判据的三个条件必须同时出现。** `250 g 挂载`、`100 跳`、`≥80%` 是同一判据的完整表达。只引 80% 而不写挂载与跳数，会使读者误以为该成功率在任意载荷与跳数下成立。本仓禁止断章引用其中任一数字。

**5.3 未实测期间不得输出「达标」类表述。** 在无实测结果时，任何对外表述不得写「满足 80% 成功率」「通过可靠性判据」等。可行表述只有「判据已预注册，实测未进行」。

**5.4 结果首次入库的准入条件。** 实测成功后登记 claim 须同时具备：精确到日的 `source_date`、测试条件（挂载质量、跳数、环境与判定方式）、样本量、以及 `can_be_quoted` 显式取值。成功率的分母口径（按跳计还是按装置计）必须写明。

**5.5 空台账不免除通用条款。** 本仓无 claim 不构成对任何结论的默认认可。
