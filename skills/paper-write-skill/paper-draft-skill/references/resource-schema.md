# 资源规范（Markdown + YAML front matter）

## 知识库目录结构

用户提取参考论文时，**默认写入用户项目知识库**（`<project>/paper-knowledge/`，允许用户自定义目录名）；Skill 目录下的 `resources/` 仅为内置示范库，默认只读。

### 推荐布局：按论文组织（Paper-First，用户项目默认）

一篇论文一个目录，不把同一篇论文拆散；单元目录名可贴合该论文实际章节划分，同时将图片（`figures/`）与表格（`tables/`）作为一等资源纳入同一套四层体系：

```text
<knowledge-dir>/
├── by-section/                           # 自动生成的章节速查表，不手改、不逐条登记
├── index.md                              # 完整资源登记表（必须使用可解析的相对链接）
└── papers/
    └── <paper-id>/                       # 一篇论文一个目录
        ├── paper.md                      # kind: paper；书目、读取范围、原始章节→功能映射表
        ├── <section-unit>/               # 如 abstract / introduction / method / method-training / experiments
        │   ├── example.md                # kind: example；定位、短摘录、实测统计与口径
        │   ├── analysis.md               # kind: analysis；4 节结构化深度分析（12 字段）
        │   ├── strategy.md               # kind: strategy；5 节可迁移规律与适用边界
        │   └── template.md               # kind: template；4 节论证功能层写作模板
        ├── figures/                      # 图片设计四层资源（section: figures）
        │   ├── example.md                # 图表清单、类型、版面占位、Caption 与引述定位
        │   ├── analysis.md               # 逐图视觉流、焦点、层次、Caption 自包含度、图文分工分析
        │   ├── strategy.md               # 视觉叙事规律、适用类型与版面预算依据
        │   └── template.md               # 4 节可复用配图设计模板（V1, V2, ...）
        └── tables/                       # 表格设计四层资源（section: tables）
            ├── example.md                # 表格清单、行列规模、分组与高亮规范、统计口径、引述定位
            ├── analysis.md               # 逐表 RQ、行列逻辑、公平性、Caption 自包含度、表文分工分析
            ├── strategy.md               # 表格说服力规律、适用实验类型与密度预算依据
            └── template.md               # 4 节可复用表格设计模板（T1, T2, ...）
```

> **兼容旧布局（Section-First）**：Skill 内置示例库 `resources/` 采用 `<section>/{examples,analyses,strategies,templates}/` 布局；`scripts/static_check.py` 通过 YAML front matter 的 `kind` 字段自动识别，**同时兼容两种布局**。

`writing-records/<section>/` 属于用户项目写作轮次记录目录，仅在 Mode A/B 写作与润色时使用，不属于知识库结构（见 [traceability-workflow.md](traceability-workflow.md)）。

## 五类资源与四层职责（逐级提炼，不重复搬运）

| 类型 (`kind`) | 回答的问题 | 保存什么 | 不保存什么 | 格式规范 |
|---|---|---|---|---|
| `paper` | 这篇论文的全局骨架与边界是什么 | 书目信息、读取范围、未读部分、原始章节标题 → 标准功能标签映射表、图表总览 | 逐句分析、通用写作建议 | 见 [section-analysis-guide.md](section-analysis-guide.md) |
| `example` | 原文 / 原图表是什么 | 来源、版本、定位、合规短摘录（或图表要素清单）、实测统计与口径 | 分析、抽象结论 | 见 [section-analysis-guide.md](section-analysis-guide.md) |
| `analysis` | 原文 / 原图表怎么设计 | 4 节结构化分析：实测统计/概览、逐单位核心字段表、逻辑链/视觉流、缺口与限制（允许绑定原文） | 冒充通用规律的建议 | 见 [section-analysis-guide.md](section-analysis-guide.md) |
| `strategy` | 为什么有效、能迁移什么 | 5 节结构：核心路径、“原文做法 → 通用规律 → 为什么有效”映射、适用/不适用、预算依据、支持与反例 | 逐句复述、整段统计 | 见 [section-analysis-guide.md](section-analysis-guide.md) |
| `template` | 下一篇怎么写 / 怎么画图制表 | 四节写作或设计指南：整体策略、总览表、每步/每模块 6 条要点（含参考表达/设计要素与 `❌/✓` 避坑）、全局约束 | 原文技术内容、实测统计、预算推导、来源依据、不可迁移清单、必要性、适配原则 | 见 [template-guide.md](template-guide.md) |

## 必填元数据

- **通用**：`id`（唯一）、`kind`（`paper` / `example` / `analysis` / `strategy` / `template`）、`version`、`section`（见下方标准功能分类，含 `figures`、`tables`；`kind: paper` 可填 `overview`）、`status`（`provisional` / `verified` / `retired`）、`sources`（YAML 列表）、`evidence_level`、`tags`。
- **可选字段**：`core_pattern`（用一句话概括写法或图表设计，速查表缺省取一级标题）、`paper_id`（强烈建议在按论文提取时填写，便于跨文件关联）、`original_heading`（原文实际章节标题，当原文表述与标准 `section` 不一致时标明）。
- **核验范围**：新提取的模板与策略在各自 front matter 中按实际阅读填写 `source_coverage: [caption_inspected, figure_inspected]` 等正向标记。可用 `full_text`、`camera_ready`、`caption_inspected`、`figure_inspected`、`table_inspected`、`appendix_inspected`、`abstract_only`。只读题注明确只填 `caption_inspected`。核对范围限于该版本和资源，未列项不推定看过。旧库缺字段按未知处理，按需回查，无需重提取。用 `applicability` 同时概括适用与不适用条件。
- **template 额外**：`strategy`（对应策略 ID）、`recommended_budget`（一行；文字模板写词数预算，图表模板写版面/密度预算）、`applicability`（一句话）。
- **标准 `section` 分类**：`abstract` / `introduction` / `related-work` / `preliminaries` / `method` / `experiments` / `analysis` / `discussion` / `conclusion` / `limitations` / `appendix` / `rebuttal` / **`figures`** / **`tables`**（`kind: paper` 可用 `overview`）。
- **`evidence_level` 与 `sources` 强一致门禁**（由 `scripts/static_check.py` 强制校验）：
  - 单篇提取（默认模式）：`sources` 含 1 篇来源，`evidence_level` 须为 `single-source`（或 `single-source-abstract-read` / `primary-source-read` 等单源标记），策略与模板 `status` 标 `provisional`。
  - 多篇归纳（可选模式）：`evidence_level` 标为 `multi-source` 时，`sources` **必须包含 ≥ 3 篇独立来源**，否则校验直接失败。
- **索引列与链接要求**：
  - 列格式：`ID | 类型 | 章节/功能 | 策略标签 | 状态 | 来源 | 路径`
  - `路径` 列必须使用相对 Markdown 链接（如 `[模板](papers/dpc-2026/method/template.md)`）；`static_check.py` 会双向校验“目录中所有非生成资源均已登记”且“索引中所有相对链接均指向真实存在的文件”。
