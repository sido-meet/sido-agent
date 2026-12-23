# AGENTS.md

本文件是本仓库给 Agent 的工作约定。仓库内容本身遵循 [Agent Skills](https://agentskills.io) 开放标准。

## 仓库结构

```text
sido-agent/
├── README.md            全资产索引 + 安装说明
├── AGENTS.md            本文件：仓库约定
├── skills/<name>/       一个 Skill 一个目录，含 SKILL.md
├── skills/paper-write-skill/ 论文工具库，含 README.md 和独立子目录
└── agents/<bundle>/     一个角色组合一个目录：角色正文 + catalog.json + workflows/
```

## Skill 约定

论文工具库父目录只保留 README.md 和子目录，不放 SKILL.md。成员平铺安装，新增或重命名时同步更新工具库 README 和根索引。

- **一个资产一个目录**：`skills/<name>/SKILL.md`，论文类使用 `skills/paper-write-skill/<name>/SKILL.md`，`name` 必须与目录名一致，小写 kebab-case。
- **description 是触发开关**：必须写清「做什么 + 什么时候用」，并带上用户真实会说的关键词，否则 Agent 不会触发。
- **正文写成 Agent 可直接执行的指令**：不留「请复制下面这段提示词」这类面向人的措辞；输入槽位用 `[在这里填写]` 标注。
- **长素材放 `references/`**，脚本放 `scripts/`，模板放 `assets/`；`SKILL.md` 正文只留流程本身。
- **一份内容只存一处**：提示词正文只存在于 `SKILL.md`，`PROMPT.md` 只是迁移指针，不要维护两份。
- **一个 Skill 只解决一件事**：多阶段流程写在同一个 Skill 里用阶段小节区分，不要拆成多个 Skill。

## 角色约定

- **角色正文与 harness 无关**：`agents/<bundle>/<role>.md` 只写角色本身（frontmatter 声明 `name` / `description` / `tools`），Claude / Codex 等客户端的格式差异由使用者处理。
- **角色清单是唯一入口**：`agents/<bundle>/catalog.json` 登记角色名、场景、描述、权限（`read` / `write`）和正文路径；新增角色必须同步登记。
- **协作流程单独放**：放在 `agents/<bundle>/workflows/`，不要塞进角色正文。
- **一个组合一个目录**：不同组合平级并列（`agents/strict-dev-team/`、`agents/movie-agent/`），不要互相嵌套，也不要建 `archive/` 中转层——废弃的组合直接删，历史在 git 里。

## 提交前自检

本仓是公开仓库，提交前必须确认没有夹带机密或本地隐私：

- **没有密钥**：API key / token / 私钥 / 密码 / `.env` / `*.pem` 一律不进仓（`.gitignore` 已挡常见文件名，但不挡内容）。
- **没有本地绝对路径**：不要写 `E:\...`、`C:\Users\...`、`/home/<你>/...` 这类路径，用占位符（如 `E:\Projects\your-project`）。
- **没有真实邮箱、内网地址、个人账号信息**。
- **外部材料只存合规短摘录**并标明出处：论文正文/完整摘要不整段搬运，只保留必要的短引例 + 来源登记（见 `resources/papers/` 的写法）；引用他人材料要写清来源与许可状态。
- 扫描命令：

```powershell
git grep -n -I -E "(sk-|ghp_|AKIA|AIza|xox[bp]-|BEGIN [A-Z ]*PRIVATE KEY)" --all
git grep -n -I -E "[A-Za-z]:[/\\\\]Projects|[A-Za-z]:[/\\\\]Users" --all
```

## 通用

- 新增资产时照着同目录已有资产的写法来（`skills/*/` 里挑一个结构最接近的），并同步更新根 README 的索引表。
- 改动后至少确认：
  1. 每个 `skills/**/SKILL.md` 的 frontmatter 有 `name` 和 `description`，`name` 等于目录名。
  2. `SKILL.md` 与 README 里的相对链接都能解析到实际文件。
  3. 索引表和实际目录一致。
