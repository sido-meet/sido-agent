# movie-agent

面向项目开发的角色组合：developer / tester / reviewer，配一份多 Agent 协作流程。

| 角色 | 权限 | 职责 |
|---|---|---|
| [developer](developer.md) | write | 生产代码实现与实现缺陷修复 |
| [tester](tester.md) | write | 测试设计、测试代码、回归测试、失败分析 |
| [reviewer](reviewer.md) | read | 只读代码审查，输出带证据的问题和版本一致的结论 |

协作流程：[workflows/multi-agent-workflow.md](workflows/multi-agent-workflow.md)

角色清单：[catalog.json](catalog.json)

## 溯源

本组合的角色与流程最初来自一个具体项目的 `.codebuddy` 配置（2026-09-26 复制），原文保留未改，只在放进本仓时统一了目录结构。
