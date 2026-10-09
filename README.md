<div align="center">

# 🧾 SIDO Prompts

#### 我自己每天在用的 Prompt，整理成可直接复用的形式开源在这里

[![License](https://img.shields.io/badge/License-MIT-3B82F6?style=for-the-badge)](./LICENSE)
[![Prompts](https://img.shields.io/badge/Prompts-1-10B981?style=for-the-badge)](#-prompts)

</div>

每个 prompt 一个顶层目录，正文是 `PROMPT.md`，目录 `README.md` 说明用途和使用方式。纯文本，不绑定任何工具，任何能接收系统提示词的 Agent 都能直接用。

相关仓库：[sido-skills](https://github.com/sido-meet/sido-skills)（可被 Agent 加载的 skill 库）· [sido-agents](https://github.com/sido-meet/sido-agents)（多角色 Agent 组合库）——**方法论继续放在 skill 里维护，这里只放提示词本身。**

---

## 📋 目录

| 名字 | 一句话 | 讲解 |
|---|---|---|
| 📄 [**paper-reading-analysis（论文精读）**](./paper-reading-analysis/README.md) | 15 分钟读懂一篇 ML 论文的 80%，并知道自己还漏了什么 | [PROMPT.md](./paper-reading-analysis/PROMPT.md) |

---

## 📦 使用方式

**方式 A：直接贴。** 打开对应 `PROMPT.md`，替换掉文中的输入槽位，整段贴进 Claude Code / Claude.ai / Codex / 任何支持长提示词的对话窗口。

**方式 B：存成规则文件。** 把 `PROMPT.md` 放进项目里作为常驻指令，之后每次只需要提供论文本身。例如 Claude Code 下放到 `.claude/commands/paper-reading.md`，或在自己的 skill 目录里引用它。

**方式 C：让 Agent 自己取。**

```
帮我安装这个 prompt：https://github.com/sido-meet/sido-prompts/tree/main/paper-reading-analysis
```

---

## 📂 仓库结构

```text
sido-prompts/
├── README.md                  本文件：全库索引
├── LICENSE
├── templates/                 新增 prompt 时复用的模板
│   ├── prompt.md              提示词正文骨架
│   └── prompt-readme.md       目录说明骨架
└── paper-reading-analysis/    第一条 prompt
    ├── README.md              用途、适用场景、使用方式、设计约束
    └── PROMPT.md              提示词正文（含 name / description / tags 元数据）
```

---

## ✏️ 增加一条 prompt

1. 新建顶层目录 `<prompt 名>/`，小写字母、数字、短横线，以字母开头。
2. 写 `PROMPT.md`：先写 YAML front matter（`name`、`description`、`tags`），再写正文，骨架见 [templates/prompt.md](templates/prompt.md)。正文开头留出明确的输入槽位（`[在这里填写 ...]`），其余部分不依赖具体工具名或项目路径。
3. 写目录 `README.md`：一句话说明、适用与不适用场景、怎么用、输出包含什么、设计约束，骨架见 [templates/prompt-readme.md](templates/prompt-readme.md)。
4. 在本文件目录表里加一行。

---

## 🌟 关于

个人 prompt 集合，都是自己反复用过、跑通了的。开源出来纯粹是为了方便自己备份和分享，没有商业用途。有问题或建议，欢迎提 Issue。

---

<div align="center">

[MIT License](./LICENSE) · 自由使用 / 修改 / 再分发

Made by [@sido-meet](https://github.com/sido-meet)

</div>
