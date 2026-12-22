# 角色与编排

多角色 Agent（subagent）的角色定义与协作编排。

```text
agents/
├── strict-dev-team/            角色组合：strict-dev-team
│   ├── catalog.json            角色清单（名字 / 场景 / 权限 / 描述）
│   ├── developer.md            角色正文
│   ├── tester.md               角色正文
│   ├── reviewer.md             角色正文
│   └── workflows/
│       └── strict-development.md   协作编排流程
├── tools/
│   ├── agents.py               多 harness 渲染 + 安装脚本
│   └── test_agents.py          脚本测试
└── archive/movie-agent/        已废弃的早期组合（保留供追溯）
```

## strict-dev-team

严格分工的软件开发、测试与审查。

| 角色 | 权限 | 职责 |
|---|---|---|
| [developer](strict-dev-team/developer.md) | write | 实现生产代码、修复实现缺陷；不修改测试代码 |
| [tester](strict-dev-team/tester.md) | write | 设计与执行有效测试、分析失败；生产缺陷交回 developer |
| [reviewer](strict-dev-team/reviewer.md) | read | 只读审查代码、测试与需求，输出带证据的问题和版本一致的结论 |

协作编排流程（可选，只有调用者明确启用才生效）：[strict-development.md](strict-dev-team/workflows/strict-development.md)。主会话担任 Orchestrator，运行成员必须是彼此独立的子 Agent，否则报告能力缺口，不伪造独立审查。

角色正文是**与 harness 无关**的纯文本：frontmatter 只声明 `name` / `description` / `tools`，具体落盘格式由安装脚本按目标 harness 生成。

## 安装

```powershell
# 看有哪些组合与角色
python agents/tools/agents.py list

# 装到某个项目（Claude Code 格式）
python agents/tools/agents.py install --bundle strict-dev-team --harness claude --project E:\Projects\your-project --dry-run
```

支持的 harness：`claude`、`codex`、`workbuddy`、`codebuddy`。安装后的角色名带组合前缀（如 `strict-dev-team-reviewer`），多组合装进同一项目也不会撞名。

**落盘位置**：

| harness | 路径 |
|---|---|
| claude | `.claude/agents/<bundle>-<role>.md` |
| codex | `.codex/agents/<bundle>-<role>.toml` |
| codebuddy | `.codebuddy/agents/<bundle>-<role>.md` |
| 全部 | `.sido-agents/<bundle>/workflows/*.md`（协作流程） |

**安全语义**：目标文件已存在且内容不同 → 整个安装中止，一个文件都不写（需手动合并）；内容相同 → 幂等跳过；只读角色自动获得 `Read, Grep, Glob` 与 `disallowedTools: Write, Edit, Bash`，Codex 下额外加 `sandbox_mode = "read-only"`。

不想用脚本时，Claude Code 可以直接复制 `agents/<bundle>/<role>.md` 到 `~/.claude/agents/`（文件本身已带可用 frontmatter）。

## 测试

```powershell
python -m unittest discover -s agents/tools -p "test_*.py" -v
```
