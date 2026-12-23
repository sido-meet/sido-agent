# Paper-Draft-Skill

A traceable 5-step academic writing workflow: 找 → 看并记录 → 借鉴 → 改写 → 修订与回测. Supports AI / CV / NLP paper writing and review.

## Writing knowledge library

新增知识积累与应用双工作流：学习参考论文 → 章节拆分与功能分类 → 修辞分析 → 写作策略 → 受约束模板 → 按需检索与写作回测。入口见 [资源索引](resources/index.md)、[知识工作流](references/knowledge-workflow.md)、[章节分析指南](references/section-analysis-guide.md) 和 [资源规范](references/resource-schema.md)。

四层资源逐级提炼：Examples（原文与实测统计）→ Analyses（深度逐句分析，可绑定原文）→ Strategies（可迁移规律与适用条件）→ Templates（论证功能层的简洁写作指南，格式见 [模板提炼规范](references/template-guide.md)）。当前摘要模板 `problem-progression-v3`（问题递进与互补机制型）由 DPC-2604.15163 摘要提炼，provisional、single-source；DPC 的四份资源同时作为职责分离的参考样例。其它章节在实际读取论文后积累，不虚报已学习。资源库与用户项目写作记录分离；公开仓库不默认保存未经许可全文。

`scripts/static_check.py` 可随时运行（支持 `--resources <项目知识库目录>` 与 `--strict`），检查相对链接、资源 front matter、`evidence_level` 与 `sources` 门禁、索引双向一致性、四层结构与模板预算（支持 `M<N>` 和 `P<N>`）；`scripts/run-eval.ps1` 用 mcode 顺序跑对照实验（见 [workspace 说明](workspace/README.md)）。

[章节速查表](resources/by-section/index.md)按论文列出核心模式、适用条件和模板 ID。更新项目知识库后按[知识工作流](references/knowledge-workflow.md)重建，生成器加 `--check` 可只读检查。写前声明 1–3 个适用模板，写后按[用词指南](references/lexical-style-guide.md)和[图表清单](references/template-guide.md)复查。

[稿件检查指南](references/manuscript-review.md)说明如何定位跨文件表述、复查编译日志和 PDF。结构校验、文字扫描和语义审阅分别报告。

## What it does

When the user is writing, drafting, polishing, or reviewing any section of an academic paper, this skill applies a structured methodology that mirrors how experienced researchers read and imitate top-venue papers:

| Step | Action |
|---|---|
| **1. 找 (Find)** | Check the section view first, then locate relevant papers in the user's sub-area (top venues: CVPR / ECCV / NeurIPS / ICML / ICLR / KDD / ACL / EMNLP / NAACL / AAAI / IJCAI / T-PAMI / IJCV) |
| **2. 看并记录** | Save selected templates, source locations and a factual evidence ledger before drafting |
| **3. 借鉴** | Plan paragraph roles, source IDs, logical connections and user evidence |
| **4. 改写** | Draft original wording with paragraph- or sentence-level source and factual-evidence mappings |
| **5. 修订与回测** | Check evidence, plain language, visual design and layout against the plan |

The skill works for **any** paper section — abstract, introduction, related work, method, experiments, conclusion, rebuttal — not just abstracts.

## Repository structure

```
skills/paper-write-skill/paper-draft-skill/
├── README.md                            # this file
├── SKILL.md                             # main workflow, quick routing table, mandatory records and backtesting
├── ROADMAP.md                           # future iterations (v2.0 Traceability, v2.0 Trigger, v3.0 Self-Review)
├── references/
│   ├── knowledge-workflow.md            # learn/extract/consolidate knowledge into resources/
│   ├── manuscript-review.md             # LaTeX project scope, text checks and PDF review
│   ├── lexical-style-guide.md           # plain academic English
│   ├── template-guide.md                # distill analyses into concise, reusable writing templates
│   ├── section-analysis-guide.md        # section taxonomy; analysis / strategy / template layers
│   ├── resource-schema.md               # four-layer responsibilities and resource metadata
│   ├── sample-abstracts.md              # 5 sample abstracts (4 standards + 1 rewrite demo) — teaching only
│   ├── traceability-workflow.md         # persistent records, mappings and backtest tables
│   └── section-templates.md             # candidate structures per section — teaching candidates, not mandates
├── resources/                           # reusable writing knowledge (examples / analyses / strategies / templates)
│   ├── index.md                         # retrieval entry point: read applicability before choosing a template
│   └── abstract/
│       ├── examples/vaswani-2017-attention.md          # verified source record (arXiv:1706.03762v7, abstract only)
│       ├── analyses/vaswani-2017-attention-abstract-analysis.md  # measured stats + per-sentence function analysis
│       └── templates/problem-progression-v3.md          # current abstract template
├── scripts/
│   ├── manuscript_check.py              # read-only manuscript hints and literal lookup
│   ├── build_section_index.py           # generate or check by-section/ views
│   ├── static_check.py                  # deterministic checks: links, resource front matter, budget arithmetic
│   └── run-eval.ps1                     # sequential, resumable behaviour evaluation driven by mcode
└── workspace/                           # evaluation data only (iteration-1, iteration-2, evals)
```

## Roadmap

写前记录来源，写后按 Light / Full 两档回测，详见 [记录模板](references/traceability-workflow.md)。历史规划与尚待开展的行为评估见 [ROADMAP.md](ROADMAP.md)。

## Installation

### Option A: Direct install (Claude Code / Cowork)

Copy this folder into your Claude skills directory:

```
# macOS / Linux
~/.claude/skills/paper-draft-skill/

# Windows
%USERPROFILE%\.claude\skills\paper-draft-skill\
```

Restart Claude. The skill appears in `available_skills` and triggers on academic-writing requests.

### Option B: Install from `.skill` package

A pre-packaged `.skill` file is provided in the parent project directory:

```
paper-draft-skill.skill
```

Double-click it, or install via:

```bash
# from a Claude Code session
/install-skill path/to/paper-draft-skill.skill
```

## Usage

The skill triggers automatically when the user mentions:

- Writing / drafting / polishing / reviewing any paper section (abstract, intro, method, experiments, related work, conclusion, rebuttal)
- Top venues: CVPR / ECCV / NeurIPS / ICML / ICLR / KDD / ACL / EMNLP / NAACL / AAAI / IJCAI / T-PAMI / IJCV / best paper / oral / highlight
- 投稿 / camera-ready / 审稿回复

The skill infers the mode from the request, asking only when necessary:

- **Mode A — Write from scratch**: user provides topic + selling points, skill produces a draft
- **Mode B — Review existing draft**: user pastes a draft, skill produces a diagnostic checklist + rewrites

## Two modes, one methodology

| Mode | Input | Output |
|---|---|---|
| A (Write) | Topic + selling points + 1-2 key numbers | A draft that imitates the structure / grammar / flow of current best papers |
| B (Review) | Pasted draft (any section) | Diagnostic checklist (structure / grammar / flow / consistency) + concrete rewrite suggestions |

In both modes, substantive drafting follows saved reference analysis and ends with a backtest. Light uses one paragraph-level brief for whole papers and long sections. Full uses five files for standalone abstracts, introductions, rebuttals or explicit sentence-level tracing. Records are stored in the user's paper project under `writing-records/<section>/`, with a new round for each revision. The final prose is delivered without audit IDs.

Each section uses its own rhetorical structure. Reference sentences and their paper locations are recorded separately from the user's factual evidence. Original sentences are explicitly marked; unknown historical sources are never reconstructed as if they were known.

## Customization

Add verified reference sections with paper metadata, version and sentence locations. Use `references/traceability-workflow.md` for analysis and backtest records. Treat `sample-abstracts.md` as unverified teaching material until checked against primary sources; generic templates do not replace section-specific analysis.

## Repackaging

If you edit the skill, repackage the `.skill` file with the skill-creator's `package_skill.py`:

```bash
cd path/to/skill-creator
PYTHONUTF8=1 PYTHONIOENCODING=utf-8 PYTHONPATH=. python scripts/package_skill.py \
  /path/to/paper-draft-skill
```

## License

MIT (or specify your own before publishing).

## Contributing

This skill came out of a personal paper-writing workflow and may not generalize to all subfields. If you adapt it for, say, security / systems / theory papers, please:

1. Update the venue list in `SKILL.md` if needed
2. Add subfield-specific reference abstracts to `references/sample-abstracts.md`
3. Open a PR