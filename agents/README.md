# 角色与编排

多角色 Agent（subagent）的角色定义与协作编排。每个组合一个目录，角色正文与 harness 无关。

```text
agents/
├── strict-dev-team/            通用开发团队
│   ├── catalog.json            角色清单（名字 / 场景 / 描述 / 权限 / 正文路径）
│   ├── developer.md
│   ├── tester.md
│   ├── reviewer.md
│   └── workflows/strict-development.md
└── movie-agent/                面向具体项目的开发团队
    ├── catalog.json
    ├── developer.md
    ├── tester.md
    ├── reviewer.md
    └── workflows/multi-agent-workflow.md
```

## 组合

### strict-dev-team

严格分工的软件开发、测试与审查。

| 角色 | 权限 | 职责 |
|---|---|---|
| [developer](strict-dev-team/developer.md) | write | 实现生产代码、修复实现缺陷；不修改测试代码 |
| [tester](strict-dev-team/tester.md) | write | 设计与执行有效测试、分析失败；生产缺陷交回 developer |
| [reviewer](strict-dev-team/reviewer.md) | read | 只读审查代码、测试与需求，输出带证据的问题和版本一致的结论 |

协作编排流程（可选，只有调用者明确启用才生效）：[strict-development.md](strict-dev-team/workflows/strict-development.md)。主会话担任 Orchestrator，运行成员必须是彼此独立的子 Agent，否则报告能力缺口，不伪造独立审查。

### movie-agent

面向具体项目的开发团队，角色分工相同，流程换成项目自己的多 Agent 规则。

| 角色 | 权限 | 职责 |
|---|---|---|
| [developer](movie-agent/developer.md) | write | 生产代码实现与实现缺陷修复 |
| [tester](movie-agent/tester.md) | write | 测试设计、测试代码、回归测试、失败分析 |
| [reviewer](movie-agent/reviewer.md) | read | 只读代码审查，输出带证据的问题和版本一致的结论 |

协作编排流程：[multi-agent-workflow.md](movie-agent/workflows/multi-agent-workflow.md)

## 安装

角色正文自带 frontmatter（`name` / `description` / `tools`），直接复制即可：

| 客户端 | 位置 |
|---|---|
| Claude Code | `~/.claude/agents/<role>.md`（用户级）或 `<repo>/.claude/agents/<role>.md`（项目级） |
| Codex | `~/.codex/agents/<role>.toml`（用户级）或 `<repo>/.codex/agents/<role>.toml`（项目级） |

Claude Code 直接用 `.md` 即可。Codex 用 TOML，字段对应关系：

```toml
name = "developer"
description = "负责生产代码实现与 implementation bug 修复。"
developer_instructions = "<角色正文去掉 frontmatter>"
# 只读角色再加一行：
sandbox_mode = "read-only"
```

协作流程放到项目里 `<repo>/.sido-agents/<bundle>/workflows/`，正文里引用 `multi-agent-workflow` 规则的地方对应改成本地路径。

## 约定

- **角色正文与 harness 无关**：`.md` 只写角色本身，格式差异由使用者按目标客户端调整。
- **角色清单是唯一入口**：`catalog.json` 登记角色名、场景、描述、权限（`read` / `write`）和正文路径；新增角色必须同步登记。
- **协作流程单独放**：放在 `<bundle>/workflows/`，不要塞进角色正文。
