---
id: abstract.analysis.vaswani-2017-attention
kind: analysis
section: abstract
version: 1
status: verified
sources: ["P-ATTN-2017-abstract"]
evidence_level: primary-source-read
tags: [abstract, problem-gap-claim-mechanism-evidence, real-paper]
---
# P-ATTN-2017 摘要分析（仅摘要）

来源：P-ATTN-2017，arXiv:1706.03762v7 摘要段。**只读了摘要**，正文未读取；下文不含正文级结论。

## 实际统计（实测）

统计口径：仅统计 arXiv 摘要段正文；不计入论文标题、作者行、arXiv 侧栏文字、公式、表格与图；英文按空白分词；句子按句末句号切分（缩写 "e.g."、"etc." 人工核对，本文摘要不含此类缩写）。

| 指标 | 实测值 |
|---|---|
| 总词数 | 166 词 |
| 总句数 | 7 句 |
| 平均句长 | 23.7 词 |
| 最长句 | 40 词（S6） |
| 最短句 | 14 词（S2） |
| 含数字的句子 | 3 句（S5、S6、S7 部分：3.5 days / eight GPUs） |
| 段落数 | 1 段 |

逐句词数：S1=18，S2=14，S3=20，S4=25，S5=24，S6=40，S7=25（合计 166）。

## 逐句功能与信息结构

| Source ID | 原句（合规短摘录） | 功能 | 句法主干与重心 | 前后关系 |
|---|---|---|---|---|
| P-ATTN-2017-abstract-S1 | "The dominant sequence transduction models are based on complex recurrent or convolutional neural networks…" | 交代领域现状与既有主流做法 | 主干在"基于"，重心在"complex recurrent or convolutional" | 起点，无上游 |
| P-ATTN-2017-abstract-S2 | "The best performing models also connect the encoder and decoder through an attention mechanism." | 指出最强现有方法已具备的能力 | 主干在"connect"，重心在"also"（增量而非替代） | 承 S1，递进一层 |
| P-ATTN-2017-abstract-S3 | "We propose a new simple network architecture, the Transformer, based solely on attention mechanisms…" | 提出核心主张 | 主干在"propose"，重心在"solely … dispensing with recurrence and convolutions entirely" | 转折回应 S1/S2 |
| P-ATTN-2017-abstract-S4 | "Experiments on two machine translation tasks show these models to be superior in quality while being more parallelizable…" | 给出证据形式（实验范围 + 结论方向） | 主干在"show"，重心在"superior in quality while being more parallelizable" | 回应 S3，兑现主张 |
| P-ATTN-2017-abstract-S5 | "Our model achieves 28.4 BLEU on the WMT 2014 English-to-German translation task…" | 首个具体数字证据 | 主干在"achieves"，重心在数字与比较对象 | S4 的具体化 |
| P-ATTN-2017-abstract-S6 | "On the WMT 2014 English-to-French translation task, our model establishes a new single-model state-of-the-art BLEU score of 41.8…" | 第二个数字证据 + 成本优势 | 主干在"establishes"，重心在"41.8"与"3.5 days on eight GPUs" | 与 S5 平行 |
| P-ATTN-2017-abstract-S7 | "We show that the Transformer generalizes well to other tasks by applying it successfully to English constituency parsing…" | 泛化性主张（第二个任务族） | 主干在"generalizes well"，重心在"English constituency parsing both with large and limited training data" | 扩展 S4 的任务范围 |

## 语步与逻辑链

问题链：S1（现状依赖复杂结构）→ S2（最优方法已引入注意力）→ S3（主张：只保留注意力，去掉循环与卷积）→ S4–S6（证据：质量、可并行性与训练成本）→ S7（跨任务泛化）。

- **矛盾如何被表述**：不是"性能不够"，而是"结构负担"（complex recurrent/convolutional）与"最先进方法仍需额外连接机制"（S2 的 also）之间的张力。
- **主张的锐度**：S3 的对比轴是"solely / dispensing with entirely"，即以去除成分换简洁与可并行性。
- **证据与主张的对应关系**：S4–S6 直接支撑 S3 的"可并行 / 少训练时间"，而不仅是"质量更高"；S7 支撑"通用性"。
- **未被摘要支撑的主张**：无消融、无显著性检验说明、无 per-component 归因；这些不能由本分析推出。

## 借鉴维度（不复制原句）

| 维度 | 本来源的做法 |
|---|---|
| 信息顺序 | 现状 → 现有最优做法的不足 → 本文主张 → 证据形式 → 数字 → 泛化 |
| 句式类别 | 现状陈述句（S1）/ 递进让步句（S2）/ 提案声明句（S3）/ 结果概括句（S4）/ 数字对比句（S5、S6）/ 泛化声明句（S7） |
| 逻辑关系 | S1→S2 递进；S2→S3 转折；S3→S4 兑现；S4→S5 具体化；S5∥S6 平行；S6→S7 扩展 |
| 篇幅分布 | 主张之前 52 词（31%），证据段 89 词（54%），泛化句 25 词（15%） |
| 语气控制 | 结论方向与具体数字并存；比较对象显式（"existing best results"、"best models from the literature"） |

## 读者疑问与写作弱点（分析者推断）

S1–S2 介绍已有架构后，读者可能会问，保留注意力而去掉循环和卷积解决了什么问题？S3 先给设计，S4 才点出并行性与训练时间。若目标读者不熟悉这一背景，可在提出设计前用一句话交代已有架构的限制，前提是有证据支持。

## 不迁移内容与限制

- 不可迁移：具体任务（WMT 2014 英德/英法）、具体指标（BLEU）、具体数字、具体硬件配置、具体模型名。
- 本分析只覆盖摘要；用该来源支撑"方法章节写法"的结论无效。
- 英文摘要的语步顺序是本文观察，不是通用规则；迁移到中文摘要或短摘要（<120 词）需重新验证。

## 与本 Skill 模板的关系

本分析的实际统计支持 [problem-progression v2](../templates/problem-progression-v2.md) 的 Move 顺序（矛盾 → 主张 → 机制 → 证据）在一个**真实**摘要上成立，但两处不一致需注意：

1. 本摘要**没有**独立的"研究空间限定"（对应 M4）与"已有路径评估"（对应 M3）句，S1+S2 合并承担了 M1/M3 的功能。
2. 证据占 54% 词数，高于 v2 模板给 M10 的 30 词推荐预算，说明推荐预算不应被当作实测标准。

因此 v2 模板对"研究矛盾 + 证据占比"的推荐值应视为 provisional，直到有更多真实摘要实测。
