# 写作知识积累与复用

## 落盘位置约定（执行前先确认目录）

| 存储区 | 默认路径 | 用途 | 写入权限 |
|---|---|---|---|
| **用户项目知识库**（默认） | `<project>/paper-knowledge/`（允许用户自定义目录名） | **按论文组织**存放拆解出的章节与图表设计四层资源，以及统一检索入口 `index.md` | **默认写入这里** |
| **Skill 内置示例库** | `<skill-dir>/resources/` | 随 Skill 发布的通用示范样例 | **默认只读**；仅在用户明确要求更新 Skill 内置库时写入 |
| **用户项目写作记录** | `<project>/writing-records/<section>/` | 仅用于 Mode A/B 写作与润色轮次记录（见 [traceability-workflow.md](traceability-workflow.md)） | **纯提取模板（Ingest）不创建此目录** |

若用户未指定项目知识库路径，默认在当前论文项目根目录创建并使用 `paper-knowledge/`，内部采用**按论文组织（Paper-First）**布局（详见 [resource-schema.md](resource-schema.md)）。

## 为什么按论文提取（Paper-First）+ 涵盖图片与表格

- **尊重每篇论文的实际结构**：不同论文的章节划分与命名差异很大（如有的把 Preliminaries 并入 Method，有的将 Method 拆成 3 节，或将 Analysis 融入 Experiments）。按论文建目录 `papers/<paper-id>/`，并在 `paper.md` 中登记「**原始章节标题 → 标准功能标签**」映射，既不把同一篇论文拆散，又不强行硬拆/硬拼原文。
- **视觉与表格设计是一等资源**：论文的架构图、实验图、主结果表、消融表直接决定可读性与说服力。在同一论文目录下与章节平级设立 `figures/` 与 `tables/`，同样走四层提炼产出可复用的图/表设计模板。
- **跨论文检索先看速查表**：先读 `by-section/<section>.md`，需要更多候选时回到 `index.md` 按 `section`（如 `method`、`experiments`、`figures`、`tables`）跨论文检索，自主挑选或组合多篇论文的模板。

## 按需检索与比较

按写作目的（动机、消融、成本、负面结果等）筛选目标章节的核心模式、适用条件和标签。先读 1–3 份候选策略，再打开拟用模板；没有策略时直接核对模板。需要比较时在本轮记录中简述共同做法、替代方案、各自前提、篇幅和来源 ID。单篇做法不得升格为领域惯例。仅在明确要求沉淀共享模板时走多篇归纳。

区分原文观察、分析者推断和设计建议。按实际来源版本和目标用途复核：读题注只能支持题注分析，视觉布局须直接查看原图，表格分组须看过表格，正文可读不代表附录或正式版已核对。范围未知时回查 example 或原文，仍无法核实则放弃该维度，记录缺口。即使静态检查通过，也要分别说明版本与读取范围、归纳是否忠实、适用条件是否复核。

## 两种动作：单篇提取（默认） vs 多篇归纳（可选）

- **单篇提取（Ingest，默认模式）**：学习单篇论文时，**按论文目录**直接产出目标章节及 `figures/`、`tables/` 的完整四层（`example.md` + `analysis.md` + `strategy.md` + `template.md`），其中策略与模板标注 `status: provisional`、`evidence_level: single-source`。不同论文各自保留独立模板，**无需等待 3–5 篇，也无需用户手动融合**——后续写作时由 AI 读取章节速查表按需挑选或组合参考。若用户明确只做拆解不建模板，再跳过 `strategy.md` 与 `template.md`。
- **多篇归纳（Synthesize，可选高级动作）**：仅当用户明确要求把 3–5 篇独立分析合并成 1 份通用模板时执行，产出 `evidence_level: multi-source` 的共享 `Strategy + Template`（`sources` 须列出 ≥ 3 篇独立来源，由 `static_check.py` 强制校验）。保留原有单篇资源与旧版本，不覆盖历史。

## 导入与核实

实际读取授权来源，登记稳定 paper ID、标题、作者、版本、URL/DOI/本地路径、许可、读取范围（写明未读部分）和核实状态（`verified / unverified / synthetic-fixture / pending`）。缺失字段标 `unknown`，不凭记忆补齐。用户要求的章节或图表未读时（如只有摘要却要方法/图表模板），拒绝生成并记录缺口（缺什么、为何不能做、已有材料、下一步）。公开仓库默认只保存定位、原创分析与合规短摘录。

## 执行步骤（按论文提取）

1. **定目录并查索引**：确认目标知识库目录（默认 `<project>/paper-knowledge/`），读取 `<knowledge-dir>/index.md`（首次使用时按 [resource-schema.md](resource-schema.md) 初始化），确定 Paper ID 与目录 `papers/<paper-id>/`。
2. **建论文档案（`paper.md`）**：在 `papers/<paper-id>/paper.md` 登记书目信息、读取范围、未读部分，以及该论文的**原始章节结构 → 标准功能标签映射表**（含图表清单概览）。
3. **逐单元建 Examples**：为本次提取的各章节（如 `abstract/`、`method/` 或贴合原文的 `method-architecture/`）及视觉资源（`figures/`、`tables/`）创建 `example.md`，按 [section-analysis-guide.md](section-analysis-guide.md) 登记定位、合规短摘录/图表要素与统一统计口径，标明 `n=1`。
4. **逐单元建 Analyses**：在同单元目录下写 `analysis.md`，严格按 [section-analysis-guide.md](section-analysis-guide.md) 的 4 节结构化模板与必记字段编写（文字章节覆盖 12 字段；`figures` / `tables` 覆盖视觉与表格设计分析字段）。
5. **逐单元建 Strategies**：在同单元目录下写 `strategy.md`，按 5 节结构写 3–6 条“原文做法 → 通用规律 → 为什么有效”映射、适用/不适用类型、预算依据与支持/反例。
6. **逐单元建 Templates**：在同单元目录下写 `template.md`，严格按 [template-guide.md](template-guide.md) 写成四节结构 + 每步/每模块 6 条单句要点（文字用 `M<N>` / `P<N>`，图用 `V<N>`，表用 `T<N>`），完成自检后落盘。
7. **更新索引并运行校验**：同步 `<knowledge-dir>/index.md`（确保每个文件都有可解析的相对链接，重命名文件时同步更新旧链接），每批新增、修改或退役后重建速查表，再运行校验。仅检查时使用第二、三条命令。
   ```bash
   python <skill-dir>/scripts/build_section_index.py --resources <knowledge-dir>
   python <skill-dir>/scripts/build_section_index.py --resources <knowledge-dir> --check
   python <skill-dir>/scripts/static_check.py --resources <knowledge-dir>
   ```
   确认速查表检查退出码为 0 且静态报告 `passed: true` 后再交付。

职责边界与元数据必填项见 [resource-schema.md](resource-schema.md)。
