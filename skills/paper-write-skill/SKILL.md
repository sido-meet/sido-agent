---
name: paper-write-skill
description: Evidence-traceable academic writing, review, and reusable writing-knowledge extraction for AI / CV / NLP papers. Learn reference papers, split and classify sections, extract rhetorical moves and concise reusable templates, then retrieve and apply them with source records and sentence-level backtesting. Use for academic writing, drafting, polishing, reviewing, learning paper-writing strategies, or organizing reference writing resources — including Chinese requests such as 论文写作 / 写摘要 / 润色 / 投稿 / related work / method section / 实验章节 / rebuttal 回复. Excludes pure technical discussion and non-academic writing.
---

# Paper Write Skill

## 快速路由（按需加载，不混读无关规范）

| 任务类型 | 先读哪个文件 | 核心交付 | 明确不做 |
|---|---|---|---|
| 学习 / 拆解参考论文、按论文提取章节与图表模板 | [knowledge-workflow.md](references/knowledge-workflow.md) + [template-guide.md](references/template-guide.md) | 按论文写入**用户项目知识库**（默认 `<project>/paper-knowledge/papers/<paper-id>/`，含章节与 `figures`/`tables`）+ 更新 `index.md` | 不写入 skill 内置 `resources/`；不创建 `writing-records/`；不代写用户论文；不强制多篇融合 |
| 从零撰写某章节或设计图表（Mode A） | [traceability-workflow.md](references/traceability-workflow.md) + 项目知识库 `index.md`（辅以 [resources/index.md](resources/index.md)） | 写前记录 → 正文/图表方案 → 逐句回测（存入 `writing-records/<section>/`） | 不先出全文再补来源 |
| Review / 润色已有草稿（Mode B） | [traceability-workflow.md](references/traceability-workflow.md) | 诊断清单（+ 实质改写前的来源分析与回测，存入 `writing-records/<section>/`） | 仅诊断时不编造改写来源 |
| 只有摘要却要方法/实验章节模板 | [knowledge-workflow.md](references/knowledge-workflow.md) | 拒绝生成 + 记录缺口与待补材料 | 不从摘要改写成方法语步；不编造公式或模块 |
| 继续上一轮修改 | 读取用户项目 `writing-records/<section>/` 历史轮次 | 复用已核实 Source ID，新句新 ID | 不覆盖历史轮次 |

## 全局铁律（所有模式共用）

1. **三区存储边界（资料与事实分离）**：
   - **用户项目知识库**（默认 `<project>/paper-knowledge/`，目录名可自定义）：**默认落盘位置**，**按论文组织**（`papers/<paper-id>/`），一篇论文一个目录，内含论文档案 `paper.md`、各实际章节与图表设计（`figures/`、`tables/`）的四层资源，由根目录 `index.md` 统一跨论文检索。每篇论文独立提取模板，无需人工融合。
   - **Skill 内置示例库**（`<skill-dir>/resources/`）：**默认只读**，仅存放随 skill 发布的示范样本；除非用户明确要求更新 skill 内置库，否则严禁写入。
   - **用户项目写作记录**（`<project>/writing-records/<section>/`）：**仅用于 Mode A/B 写作与润色**，存放具体稿件的轮次记录（`r01-analysis/plan/draft/backtest/final.md`，结构见 [traceability-workflow.md](references/traceability-workflow.md)）与用户事实证据；纯提取模板场景不创建此目录。**模板不是事实证据**，缺失实验数字、基线、模块或显著性检验一律标待补，严禁虚构。
2. **核实状态诚实标注**：来源自称合成/教学/未核实材料（`synthetic / fixture / teaching / unverified`）不得登记为真实论文；只读摘要时须写明正文、图表、附录未读；未二次核对的会议归属与 DOI 标 `unknown`。`references/sample-abstracts.md` 仅为教学材料。
3. **模板是参考不是牢笼（写作阶段剪裁权）**：套用模板写作时，若用户事实缺少某语步对应内容（例如单机制方法没有互补机制、无外部竞赛排名、无特定研究设定），**直接跳过或合并该语步**；适用条件不符时说明理由并拒绝套用，绝不为填满模板硬凑或编造。
4. **借鉴单位是修辞功能**：可复用的是语步顺序、信息结构、句型与逻辑关系，不复刻连续原句。逐句映射记录借鉴维度（允许一对多、多对一与 `ORIGINAL`），不强找字面相似句凑映射。

## 写作与 Review 五步（Mode A / B）

1. **找（Find）**：优先检索**用户项目知识库 `index.md`** 中已提取的各篇论文模板与策略（可同时参考多份单篇模板，由 AI 按当前内容选用或组合语步，不要求事先人工融合），不足时辅以 [resources/index.md](resources/index.md)；仍有缺口才补读对应目标章节原文（摘要参考不能替代方法/实验章节）。
2. **看并记录（Look & Record）**：写前在 `writing-records/<section>/` 保存来源定位、章节结构、逐句功能/句法、句间逻辑与迁移判断（详见 [traceability-workflow.md](references/traceability-workflow.md)）。
3. **借鉴（Adapt）**：**先列事实账本，再套模板**——起草前先逐条列出用户提供的真实事实（方法名、机制、数据集、基线、数字、未做项），再将账本条目映射到模板语步与篇幅计划；任何未在账本中的方法名、模块或数字严禁写入，缺事实的语步按铁律 3 直接跳过或合并。
4. **改写（Draft）**：基于计划与用户真实内容起草，正文交付版不插入审计编号，伴随记录关联 Source ID 与事实证据。
5. **修订与回测（Polish & Backtest）**：反向核对每句实际借鉴维度、信息密度、跨段与跨章节一致性；修订后更新映射，交付正文 + 记录链接 + 简短回测结论（不虚报质量提升百分比）。
