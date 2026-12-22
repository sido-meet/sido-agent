# organize-knowledge-base

审计、规范化和维护个人 Obsidian / Markdown 知识库的 Agent Skill。

它不要求你把所有笔记一次搬进一套“完美目录”。默认顺序是：

1. **只读审计**：先看真实文件、目录、元数据和链接。
2. **设计最小结构**：按当前项目、可复用概念、来源、日志、输出、归档路由。
3. **生成迁移预览**：旧路径 → 新路径、理由、置信度、冲突和链接影响。
4. **用户批准后小批执行**：备份、移动、更新链接、验证。
5. **持续维护**：收件箱、总览页、模板、月度审计。

## 适用场景

- Obsidian Vault 里笔记越来越多，找不到东西
- 目录名、文件名、YAML 属性各写各的
- 想建立论文 / 项目 / 概念 / 日志模板
- 想合并重复笔记，但不想误删有来源的内容
- 想把 100+ 篇旧笔记迁到新分类，又担心断链

## 不适用场景

- 云盘同步、Obsidian 插件开发
- 未经确认的批量删除、批量改写
- 把公司或私人内容复制进公开仓库

## 资源

- `SKILL.md`：主工作流与安全边界
- `references/standards.md`：分类、命名、属性、总览页与导航规则、迁移检查
- `assets/concept.md`、`paper.md`、`project.md`、`log.md`：Obsidian 模板
- `scripts/audit_vault.py`：只读审计脚本，输出 JSON
- `agents/openai.yaml`：ChatGPT / Codex 界面元数据

## 审计脚本

```bash
python scripts/audit_vault.py /path/to/vault
python scripts/audit_vault.py /path/to/vault --max-examples 50
```

脚本只读，不修改文件。输出包含：

- Markdown 数量、文件类型、目录深度
- 缺失 YAML、缺 H1
- 精确重复、同名冲突
- 疑似未解析 Wikilink
- 模糊/版本化文件名

Windows 的 CRLF 已在脚本中归一化；`104. 标题` 这类带点文件名、围栏代码、行内代码和缩进代码也不会再产生链接误报。

## 安装

把整个目录放进 Agent 的 skills 目录，例如：

```text
~/.claude/skills/organize-knowledge-base/
%USERPROFILE%\.codex\skills\organize-knowledge-base/
```

或在支持 Agent Skills 的工具里直接指向 `SKILL.md`。

## 安全原则

- 审计和迁移预览默认不改变文件。
- 批量移动、重命名、删除前必须得到明确批准。
- 先确认备份，再执行；保留可回滚日志。
- 不因为“内容看起来重复”就直接删除。
- 保留被外部脚本、Dataview、博客同步依赖的路径。
