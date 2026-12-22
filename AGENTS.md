# AGENTS.md

本文件是本仓库给 Agent 的工作约定。仓库内容本身遵循 [Agent Skills](https://agentskills.io) 开放标准。

## 仓库结构

```text
sido-agent/
├── README.md            全资产索引 + 安装说明
├── AGENTS.md            本文件：仓库约定
├── skills/<name>/       一个 Skill 一个目录，含 SKILL.md
├── agents/<bundle>/     一个角色组合一个目录：角色正文 + catalog.json + workflows/
├── agents/tools/        角色安装脚本（多 harness 渲染 + 安全写入）
├── agents/archive/      已废弃的历史组合
└── templates/           新增资产时复用的模板
```

## Skill 约定

- **一个资产一个目录**：`skills/<name>/SKILL.md`，`name` 必须与目录名一致，小写 kebab-case。
- **description 是触发开关**：必须写清「做什么 + 什么时候用」，并带上用户真实会说的关键词，否则 Agent 不会触发。
- **正文写成 Agent 可直接执行的指令**：不留「请复制下面这段提示词」这类面向人的措辞；输入槽位用 `[在这里填写]` 标注。
- **长素材放 `references/`**，脚本放 `scripts/`，模板放 `assets/`；`SKILL.md` 正文只留流程本身。
- **一份内容只存一处**：提示词正文只存在于 `SKILL.md`，`PROMPT.md` 只是迁移指针，不要维护两份。
- **一个 Skill 只解决一件事**：多阶段流程写在同一个 Skill 里用阶段小节区分，不要拆成多个 Skill。

## 角色约定

- **角色正文与 harness 无关**：`agents/<bundle>/<role>.md` 只写角色本身（frontmatter 声明 `name` / `description` / `tools`），Claude / Codex / WorkBuddy / CodeBuddy 的格式差异由 `agents/tools/agents.py` 生成。
- **角色清单是唯一入口**：`agents/<bundle>/catalog.json` 登记角色名、场景、描述、权限（`read` / `write`）和正文路径；新增角色必须同步登记。
- **协作流程单独放**：放在 `agents/<bundle>/workflows/`，不要塞进角色正文。
- **改完跑测试**：`python -m unittest discover -s agents/tools -p "test_*.py" -v`。
- **已废弃的组合进 `agents/archive/`**，不要直接删，历史仓库里也留了痕迹。

## 通用

- 新增资产时复制 `templates/` 里的模板，并同步更新根 README 的索引表。
- 改动后至少确认：
  1. 每个 `skills/*/SKILL.md` 的 frontmatter 有 `name` 和 `description`，`name` 等于目录名。
  2. `SKILL.md` 与 README 里的相对链接都能解析到实际文件。
  3. 索引表和实际目录一致。
