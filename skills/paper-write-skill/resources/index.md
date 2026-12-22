# 写作知识资源索引
按章节和功能检索：先读策略文件判断适用性，再用模板写作。未登记的章节不代表已学习。

| ID | 类型 | 章节 | 策略 | 状态 | 来源 | 路径 |
|---|---|---|---|---|---|---|
| abstract.problem-progression.v3 | template | abstract | 问题递进与互补机制（论证功能层写作指南） | provisional；single-source | DPC-2604.15163 | [模板](abstract/templates/problem-progression-v3.md) |
| abstract.strategy.problem-progression-complementary | strategy | abstract | 可迁移规律、适用/不适用、预算依据 | provisional；single-source | DPC-2604.15163 | [策略](abstract/strategies/problem-progression-complementary.md) |
| abstract.analysis.dpc-2604.15163 | analysis | abstract | DPC 摘要逐句功能、句间逻辑与语步划分（含实测统计） | verified；仅读摘要 | DPC-2604.15163（arXiv:2604.15163v2） | [分析](abstract/analyses/dpc-2604.15163-abstract-analysis.md) |
| abstract.example.dpc-2604.15163 | example | abstract | 句级定位与合规短摘录 | verified；仅读摘要 | DPC-2604.15163（arXiv:2604.15163v2） | [示例](abstract/examples/dpc-2604.15163.md) |
| paper.DPC-2604.15163 | source record | abstract | 来源登记 | verified（摘要级）；会议归属与许可未二次核对 | DPC-2604.15163 | [来源记录](papers/DPC-2604.15163.md) |
| abstract.analysis.vaswani-2017-attention | analysis | abstract | 真实摘要的逐句功能与信息结构（含实测统计） | verified；仅读摘要，正文未读 | P-ATTN-2017（arXiv:1706.03762v7） | [分析](abstract/analyses/vaswani-2017-attention-abstract-analysis.md) |
| abstract.example.vaswani-2017-attention | example | abstract | 来源登记与句级定位 | verified；许可与会议归属未二次核对 | P-ATTN-2017（arXiv:1706.03762v7） | [来源记录](abstract/examples/vaswani-2017-attention.md) |
| abstract.problem-progression.v2 | template | abstract | 问题递进与核心主张（旧字段集） | retired；被 v3 取代，保留历史 | DPC 启发的设计 + P-ATTN-2017 校准 | [模板](abstract/templates/problem-progression-v2.md) |
| abstract.problem-progression.v1 | template | abstract | 问题递进与核心主张 | retired；被 v2 取代，保留历史 | 同上 | [模板](abstract/templates/problem-progression-v1.md) |

分类：abstract / introduction / related-work / preliminaries / method / experiments / analysis / discussion / conclusion / limitations / appendix / rebuttal。其余分类待实际导入论文后创建。不得将空目录或通用指南算作已提取资源。

## 使用注意

- **模板不是事实证据**：v3 的推荐预算是写作设计建议；DPC 实测统计只在 example / analysis 中。
- **四层逐级提炼**：DPC 的四份资源是职责分离的参考样例——分析绑定原文、策略完成抽象、模板只保留写作指导。
- v3 相对 v2 的变更：模板改写到论证功能层，采用四节结构；顶部单张 5 列语步总览表（去掉“必要性”列），每个语步固定为 6 条要点（核心任务、信息结构、句型与参考表达、篇幅参考、逻辑衔接、避坑与自检含 `❌/✓` 对比），去掉“适配原则”节；适用条件、预算依据与原文映射移入策略文件。
