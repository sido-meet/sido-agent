# 写作知识积累与复用

## 两种动作：单篇入库（Ingest） vs 多篇归纳（Synthesize）

- **Ingest（单篇入库）**：学习单篇论文时，先完成 `papers/` + `examples/` + `analyses/`（快速、忠实记录原文怎么写）。仅当用户明确要求提取模板、或资源库尚无该叙事类型模板时，再产出 `provisional (single-source)` 的 `strategies/` + `templates/`。
- **Synthesize（多篇归纳）**：同一章节、同一叙事类型积累 3–5 篇独立分析后，执行归纳，提炼 1 份共享 `Strategy + Template`（`evidence_level: multi-source`）。多篇归纳可自动抵消单篇偶然结构，并用真实经验分布替代 n=1 的设计预算。保留支持案例、反例与旧版本，不覆盖历史。

## 导入与核实

实际读取授权来源，登记稳定 paper ID、标题、作者、版本、URL/DOI/本地路径、许可、读取范围（写明未读部分）和核实状态（`verified / unverified / synthetic-fixture / pending`）。缺失字段标 `unknown`，不凭记忆补齐。用户要求的章节未读时（如只有摘要却要方法模板），拒绝生成并记录缺口（缺什么、为何不能做、已有材料、下一步）。公开仓库默认只保存定位、原创分析与合规短摘录。

## 执行步骤

1. **查索引**：读 `resources/index.md` 确定 ID、版本与已有同类型资源。
2. **Examples**：登记来源与句级/段级定位，统计实际词数、句数、段数及口径（是否计入标题/公式/图表、如何分句），`n=1` 标注。
3. **Analyses**：按 [section-analysis-guide.md](section-analysis-guide.md) 深入分析语法、修辞功能、信息结构、句间/段间逻辑、写作弱点与缺口（原文未报告的检验、消融、对比等如实列出）。
4. **Strategies**（提炼模板时）：写 3–6 条“原文做法 → 通用规律 → 为什么有效”映射，附适用/不适用研究类型、预算依据与反例。
5. **Templates**（提炼模板时）：严格按 [template-guide.md](template-guide.md) 写成四节结构 + 每步 6 条单句要点，完成第 5 节自检后落盘。
6. **更新索引**：同步 `resources/index.md` 并读回核验。

职责边界与元数据必填项见 [resource-schema.md](resource-schema.md)。
