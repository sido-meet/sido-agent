---
name: paper-draft-skill
description: Evidence-traceable academic writing, review, and reusable writing-knowledge extraction for AI / CV / NLP papers. Learn reference papers, split and classify sections, extract rhetorical moves and concise reusable templates, then retrieve and apply them with source records and paragraph- or sentence-level backtesting. Use for academic writing, drafting, polishing, reviewing, learning paper-writing strategies, or organizing reference writing resources — including Chinese requests such as 论文写作 / 写摘要 / 改摘要 / 改表 / 改图 / 重写某节 / 全篇改稿 / 改表注 / 根据审稿意见修订 / 继续改论文 / 润色 / 投稿 / related work / method section / 实验章节 / rebuttal 回复. Excludes pure technical discussion and non-academic writing.
---

# Paper Draft Skill

## 快速路由（按需加载，不混读无关规范）

| 任务类型 | 先读哪个文件 | 核心交付 | 明确不做 |
|---|---|---|---|
| 学习 / 拆解参考论文、按论文提取章节与图表模板 | [knowledge-workflow.md](references/knowledge-workflow.md) + [template-guide.md](references/template-guide.md) | 按论文写入**用户项目知识库**（默认 `<project>/paper-knowledge/papers/<paper-id>/`，含章节与 `figures`/`tables`）+ 更新 `index.md` | 不写入 skill 内置 `resources/`；不创建 `writing-records/`；不代写用户论文；不强制多篇融合 |
| 从零撰写某章节或设计图表（Mode A） | [traceability-workflow.md](references/traceability-workflow.md)（先选 Light/Full 档）+ [lexical-style-guide.md](references/lexical-style-guide.md) + 项目知识库 `by-section/<section>.md`（无则读 `index.md`，辅以 [resources/index.md](resources/index.md)） | 写前记录 → 正文/图表方案 → 回测（Light：单文件 `rNN-brief.md`；Full：逐句 5 文件） | 不先出全文再补来源 |
| Review / 润色已有草稿（Mode B） | [traceability-workflow.md](references/traceability-workflow.md) + [lexical-style-guide.md](references/lexical-style-guide.md) | 诊断清单（+ 实质改写前的来源分析与回测，存入 `writing-records/<section>/`） | 仅诊断无需写作轮次，不编造改写来源 |
| 只有摘要却要方法/实验章节模板 | [knowledge-workflow.md](references/knowledge-workflow.md) | 拒绝生成 + 记录缺口与待补材料 | 不从摘要改写成方法语步；不编造公式或模块 |
| 继续上一轮修改 | 读取用户项目 `writing-records/<section>/` 历史轮次 | 重新声明模板，复用已核实来源，Full 档新句新 ID | 不覆盖历史轮次 |

## 全局铁律（所有模式共用）

1. **三区存储边界（资料与事实分离）**：
   - **用户项目知识库**（默认 `<project>/paper-knowledge/`，目录名可自定义）：**默认落盘位置**，**按论文组织**（`papers/<paper-id>/`），一篇论文一个目录，内含论文档案 `paper.md`、各实际章节与图表设计（`figures/`、`tables/`）的四层资源，由根目录 `index.md` 统一跨论文检索。每篇论文独立提取模板，无需人工融合。
   - **Skill 内置示例库**（`<skill-dir>/resources/`）：**默认只读**，仅存放随 skill 发布的示范样本；除非用户明确要求更新 skill 内置库，否则严禁写入。
   - **用户项目写作记录**（`<project>/writing-records/<section>/`）：**仅用于 Mode A/B 写作与润色**，存放具体稿件的轮次记录（Light 档单文件 `r01-brief.md`；Full 档 `r01-analysis/plan/draft/backtest/final.md`，先选档再落盘，结构见 [traceability-workflow.md](references/traceability-workflow.md)）与用户事实证据；纯提取模板场景不创建此目录。**模板不是事实证据**，缺失实验数字、基线、模块或显著性检验一律标待补，严禁虚构。
2. **核实状态诚实标注**：来源自称合成/教学/未核实材料（`synthetic / fixture / teaching / unverified`）不得登记为真实论文；只读摘要时须写明正文、图表、附录未读；未二次核对的会议归属与 DOI 标 `unknown`。`references/sample-abstracts.md` 仅为教学材料。
   - **区分审计记录与论文正文**。内部排查、待核对项与代号留在记录或对话。影响可比性、复现或结论范围的口径差异、重要负面结果和限制须在实验设置、图表说明或 Limitations 中简明披露。次要敏感性实验、完整配置可移附录。证据不足时收窄或删除主张。
3. **模板是参考不是牢笼（写作阶段剪裁权）**：套用模板写作时，若用户事实缺少某语步对应内容（例如单机制方法没有互补机制、无外部竞赛排名、无特定研究设定），**直接跳过或合并该语步**；适用条件不符时说明理由并拒绝套用，绝不为填满模板硬凑或编造。
4. **借鉴单位是修辞功能**：可复用的是语步顺序、信息结构、句型与逻辑关系，不复刻连续原句。按所选粒度记录借鉴维度（允许一对多、多对一与 `ORIGINAL`），不强找字面相似句凑映射。
5. **每轮实质写改都重新检索**。包括继续上轮、改题注、改图表和按审稿意见修订。项目有知识库时，动笔前在回复中列出实际选用的 1–3 个模板 ID 和路径，在记录中注明目标章节、借鉴维度、舍弃的语步与事实依据。全篇分章节处理，按当前章节筛选。核对实际文件、版本与适用条件，未读模板不得登记。没有匹配时写 ORIGINAL 和原因。单纯拼写或排版修复无需套模板。

## 写作与 Review 五步（Mode A / B）

1. **找**。先明确研究要证明什么。方法看机制与对照，诊断和分析看现象与边界，基准或资源看覆盖与质量，系统看效果与代价。混合研究按主张选策略。先读项目 `by-section/<section>.md`，缺失或过期时按[知识工作流](references/knowledge-workflow.md)重建，无法生成则筛选总索引。按目的、适用边界和核验范围挑候选，再读策略和拟用模板。需要时回查分析或原文。项目不足可补[内置示例](resources/by-section/index.md)，注明出处。仅看题注不得推断原图布局。
2. **看并记录**。依[记录流程](references/traceability-workflow.md)选档。全篇、长章节、批量修订默认 Light，单独写改摘要、引言或审稿回复默认 Full。用户明确指定优先，逐句溯源用 Full。先建事实账本，按铁律 5 声明引用。
3. **借鉴**。根据证据剪裁、重排语步，计划篇幅。确认正文计页范围和余量。硬页限下每增加一段或一表都说明腾空间的位置。涉及 LaTeX 时按[稿件检查指南](references/manuscript-review.md)确认实际入口和依赖。
4. **改写**。遵循[朴素学术英语规范](references/lexical-style-guide.md)，用具体主体和动作陈述观察，避免将审稿回复清单搬进正文。正文不插入审计编号。涉及图表时执行[图表检查 §5.1](references/template-guide.md)。
5. **修订与回测**。两档都做用词、信息密度、术语、数字、公式及版面复查。按[增量回测](references/traceability-workflow.md)追踪受影响的主张，必要时运行[稿件扫描](references/manuscript-review.md)。交付正文、记录链接、已核验范围和未解决项。静态检查只能证明所查结构和规则，不能证明来源忠实、模板适用或稿件质量。
