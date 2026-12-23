<div align="center">

# 🧰 SIDO Agent

#### 我每天在用、自己跑通过的 Agent 资产：Skill + 角色 + 编排

[![License](https://img.shields.io/badge/License-MIT-3B82F6?style=for-the-badge)](./LICENSE)
[![Skills](https://img.shields.io/badge/Skills-11-10B981?style=for-the-badge)](#-skills)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-8B5CF6?style=for-the-badge)](https://agentskills.io)

![Claude Code](https://img.shields.io/badge/Claude_Code-Skill-D97706?style=flat-square&logo=anthropic&logoColor=white)
![Codex](https://img.shields.io/badge/Codex-Skill-10B981?style=flat-square&logo=openai&logoColor=white)
![Copilot](https://img.shields.io/badge/Copilot-Skill-3B82F6?style=flat-square&logo=github&logoColor=white)

</div>

以前分在 `sido-skills`（方法论 Skill）、`sido-prompts`（提示词）、`sido-agents`（角色组合）三个仓库的资产，现在合成一个**资产仓**：每个 Skill 一个目录、每个角色组合一个目录，AI 直接加载执行。

所有 Skill 都遵循 [Agent Skills](https://agentskills.io) 开放标准。Codex、VS Code Copilot、Claude Code 等兼容该标准的 Agent 都能装。

---

## 📁 仓库结构

```text
sido-agent/
├── README.md                 全资产索引 + 安装说明
├── AGENTS.md                 仓库自身的 agent 约定
├── skills/<name>/            一个 Skill 一个目录，含 SKILL.md（可带 references/ scripts/ assets/）
├── skills/paper-write-skill/ 论文工具库，含 README.md 和四个独立的子 Skill
└── agents/<bundle>/          一个角色组合一个目录：角色正文 + catalog.json + workflows/
```

---

## 📋 Skills

| 名字 | 一句话 | 来源 | 讲解 |
|---|---|---|---|
| 📄 **paper-reading-skill（三阶段论文阅读）** | 快速理解 → 深度精读 → 批判性分析与研究方向挖掘 | prompt | [SKILL.md](./skills/paper-write-skill/paper-reading-skill/SKILL.md) |
| 🔍 **first-principles-change-review（第一性原理变更评审）** | 澄清 → 根因 → 问题定义检验 → 影响面推演 → 自我否证 → 三版方案 | prompt | [SKILL.md](./skills/first-principles-change-review/SKILL.md) |
| 🏛️ **repo-architecture-archaeology（仓库架构考古）** | 时间线 → 设计来源判定 → 可移除清单 → 移除路线 | prompt | [SKILL.md](./skills/repo-architecture-archaeology/SKILL.md) |
| 👋 **repo-onboarding-cost-audit（接手认知成本评估）** | 新人问题清单 → 成本量化 → 四类问题 → 简化排序 | prompt | [SKILL.md](./skills/repo-onboarding-cost-audit/SKILL.md) |
| ⏱️ **repo-delivery-performance-audit（交付性能分析）** | 周期分布 → 分段拆解 → 归因 → 首选杠杆 | prompt | [SKILL.md](./skills/repo-delivery-performance-audit/SKILL.md) |
| 🧯 **repo-retro-codification（缺陷复盘与预防沉淀）** | 问题盘点 → 共性根因 → 载体选择 → 落地清单 | prompt | [SKILL.md](./skills/repo-retro-codification/SKILL.md) |
| 🧭 **paper-storyline-skill（论文叙事与证据规划）** | 提炼研究主线，规划引言与首图，逐条核对主张并安排补充实验 | skill | [SKILL.md](./skills/paper-write-skill/paper-storyline-skill/SKILL.md) |
| ✍️ **paper-draft-skill（论文写作）** | 按章节检索论文模板，写作与审校时按段落或逐句回测，检查用词、图表和版面 | skill | [SKILL.md](./skills/paper-write-skill/paper-draft-skill/SKILL.md) |
| 📝 **paper-review-skill（模拟同行评审）** | 检索 OpenReview 公开讨论、还原回复链、盲测校准、模拟审稿和 AC 决策 | skill | [SKILL.md](./skills/paper-write-skill/paper-review-skill/SKILL.md) |
| 🔎 **access-sido-meet（访问 SIDO MEET）** | 让 Agent 检索 / 引用 [sido-meet.github.io](https://sido-meet.github.io) 的公开内容 | skill | [SKILL.md](./skills/access-sido-meet/SKILL.md) |
| 🗂️ **organize-knowledge-base（知识库整理）** | 审计 Obsidian / Markdown 库，建立命名、YAML、模板、MOC 与可回滚迁移方案 | skill | [SKILL.md](./skills/organize-knowledge-base/SKILL.md) |

四条 `repo-` 开头的是同一套**仓库体检**流程的四个阶段，各自独立可用，也可以按 ①→②→③→④ 顺序递进：考古的结论直接喂给接手成本评估，交付瓶颈与复杂度判断再喂给复盘沉淀。

[论文工具库与安装说明](./skills/paper-write-skill/README.md) · 精读、叙事规划、撰写、评审可分别安装，调用时使用表中的子 Skill 名称。

## 👥 角色与编排

两个角色组合，每个组合含 developer / tester / reviewer 三个角色和一份协作流程。

| 组合 | 角色 | 流程 |
|---|---|---|
| **strict-dev-team** | [developer](./agents/strict-dev-team/developer.md) · [tester](./agents/strict-dev-team/tester.md) · [reviewer](./agents/strict-dev-team/reviewer.md) | [strict-development.md](./agents/strict-dev-team/workflows/strict-development.md) |
| **movie-agent** | [developer](./agents/movie-agent/developer.md) · [tester](./agents/movie-agent/tester.md) · [reviewer](./agents/movie-agent/reviewer.md) | [multi-agent-workflow.md](./agents/movie-agent/workflows/multi-agent-workflow.md) |

角色正文与 harness 无关，安装方式见 [agents/README.md](./agents/README.md)。

---

## 📦 安装方式

### Skill：把仓库给 Agent（推荐）

在 Claude Code、Codex、VS Code Copilot 等支持 Agent Skills 的工具里，直接说：

```
帮我安装这个 skill：https://github.com/sido-meet/sido-agent/tree/main/skills/<skill-name>
```

将 `<skill-name>` 替换为相对路径，例如 `organize-knowledge-base` 或 `paper-write-skill/paper-draft-skill`。安装时只复制含有 `SKILL.md` 的目录，目标目录名使用最后一级名称。

**安装路径表**（Agent 按这个位置放）：

| 客户端 | 用户级（全局可用） | 项目级（跟随仓库） |
|---|---|---|
| Codex CLI / IDE 扩展 | `~/.agents/skills/<skill-name>/` | `<repo>/.agents/skills/<skill-name>/` |
| VS Code Copilot | `~/.agents/skills/<skill-name>/` | `<repo>/.agents/skills/<skill-name>/` |
| Claude Code | `~/.claude/skills/<skill-name>/` | `<repo>/.claude/skills/<skill-name>/` |
| 其他兼容 Agent Skills 的工具 | `~/.agents/skills/<skill-name>/` | `<repo>/.agents/skills/<skill-name>/` |

> `.agents/skills/` 是 [Agent Skills 标准](https://agentskills.io) 认可的**跨客户端约定**：放进去，Codex 和 VS Code Copilot 都能发现。Claude Code 用自己的 `~/.claude/skills/`，装两份也不会冲突。
>
>> Windows 用户把 `~` 换成 `%USERPROFILE%`。

### Skill：手动复制

```bash
git clone https://github.com/sido-meet/sido-agent.git
# 以论文撰写为例
mkdir -p ~/.agents/skills
cp -R sido-agent/skills/paper-write-skill/paper-draft-skill ~/.agents/skills/
```

### Skill：只要提示词文本

每个 `SKILL.md` 的正文就是可独立使用的提示词原文。需要贴到任何对话窗口（ChatGPT、Gemini、网页版等）时，直接复制正文即可。

### 角色组合

角色正文自带 frontmatter，复制到对应目录即可：

| 客户端 | 位置 |
|---|---|
| Claude Code | `~/.claude/agents/<role>.md` 或 `<repo>/.claude/agents/<role>.md` |
| Codex | `~/.codex/agents/<role>.toml` 或 `<repo>/.codex/agents/<role>.toml`（字段映射见 [agents/README.md](./agents/README.md)） |

---

## 📐 约定

完整约定见 [AGENTS.md](./AGENTS.md)，要点：

- **一个资产一个目录**：`skills/<name>/SKILL.md` 或 `skills/paper-write-skill/<name>/SKILL.md`，`name` 必须与目录名一致。
- **`description` 决定 Agent 会不会触发它**：写清「做什么 + 什么时候用」，并带上用户真实会说的关键词。
- **长素材放 `references/`**，脚本放 `scripts/`，模板放 `assets/`，`SKILL.md` 正文只留流程本身。
- **提示词也按 Skill 写**：正文要写成 Agent 可直接执行的指令，不要留「请复制下面这段提示词」这类面向人的措辞。
- **一份内容只存一处**：提示词正文只存在于 `SKILL.md`。
- **角色正文与 harness 无关**：`agents/<bundle>/<role>.md` 只写角色本身。
- 一个 Skill 只解决一件事；多阶段的流程写在一个 Skill 里用阶段小节区分，不要拆成多个 Skill。

## ➕ 增加一个资产

**Skill：**

1. 新建 `skills/<asset-name>/` 或 `skills/paper-write-skill/<asset-name>/`，小写字母、数字、短横线，以字母开头。
2. 写 `SKILL.md`：frontmatter 至少包含 `name`（等于目录名）和 `description`（做什么 + 什么时候用），正文是 Agent 可直接执行的流程或提示词原文。
3. 写 `README.md`：用途、什么时候用、怎么用、输出包含什么、设计约束。写法参考同目录下已有 Skill 的 README。
4. 在本文件的索引表里加一行。

**角色组合：**

1. 新建 `agents/<bundle>/`，在 `catalog.json` 里登记角色（`name` / `scenario` / `description` / `prompt` / `access`）。
2. 角色正文写成 `agents/<bundle>/<role>.md`，frontmatter 声明 `name` / `description` / `tools`。
3. 协作流程放 `agents/<bundle>/workflows/`。
4. 在本文件的角色表里加一行。

---

## 🔗 相关仓库

| 仓库 | 内容 |
|---|---|
| [sido-pets](https://github.com/sido-meet/sido-pets) | 桌面宠物（sprite 二进制资产，独立仓库：安装通道不同，不混进资产仓） |
| [sido-meet.github.io](https://sido-meet.github.io) | 内容站点 |

旧仓 `sido-skills` / `sido-prompts` / `sido-agents` 的历史保留在本仓的归档分支 `archive/sido-skills-main`、`archive/sido-prompts-main`、`archive/sido-agents-main`。

## 📄 License

[MIT](./LICENSE)
