# 角色定义

多角色 Agent 的角色正文（subagent 定义）。每个角色是一个 Markdown 文件：frontmatter 声明 `name` / `description` / `tools`，正文是角色指令。

当前组合：**strict-dev-team**（严格分工的软件开发、测试与审查）。

| 角色 | 权限 | 职责 |
|---|---|---|
| [developer](developer.md) | write | 实现生产代码、修复实现缺陷；不修改测试代码 |
| [tester](tester.md) | write | 设计与执行有效测试、分析失败；生产缺陷交回 developer |
| [reviewer](reviewer.md) | read | 只读审查代码、测试与需求，输出带证据的问题和版本一致的结论 |

协作流程（可选，只有调用者明确启用才生效）：[workflows/strict-development.md](workflows/strict-development.md)

## 安装

| 客户端 | 用户级 | 项目级 |
|---|---|---|
| Claude Code | `~/.claude/agents/<name>.md` | `<repo>/.claude/agents/<name>.md` |
| Codex | `~/.codex/agents/<name>.toml` | `<repo>/.codex/agents/<name>.toml` |

Claude Code 直接把 `.md` 放进 `agents/` 目录即可；Codex 用 TOML 描述文件，转换与多 harness 导出由 [sido-agents](https://github.com/sido-meet/sido-agents) 负责（那个仓是带构建脚本的工程化版本，本目录是角色正文的可读副本）。

## 来源

角色正文与组合定义来自 [sido-agents](https://github.com/sido-meet/sido-agents) 的 `strict-dev-team`。两边改动需要同步。
