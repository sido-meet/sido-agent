# 论文工具库

按任务选用任一子目录。每个子目录都是独立 Skill，父目录只提供索引和安装说明。

| 任务 | Skill | Codex 调用示例 |
|---|---|---|
| 快速理解、精读方法和实验、挖掘研究方向 | [paper-reading-skill](paper-reading-skill/SKILL.md) | `$paper-reading-skill 精读这篇论文，指出实验能支持哪些结论。` |
| 梳理故事线、设计引言与首图、规划补充实验 | [paper-storyline-skill](paper-storyline-skill/SKILL.md) | `$paper-storyline-skill 根据已有实验梳理主线，指出哪些贡献还缺证据。` |
| 积累写作模板、起草章节、润色、根据已有意见修订 | [paper-draft-skill](paper-draft-skill/SKILL.md) | `$paper-draft-skill 根据现有实验表修改摘要，标出证据不足的主张。` |
| 查询 OpenReview 讨论、校准评审、模拟审稿 | [paper-review-skill](paper-review-skill/SKILL.md) | `$paper-review-skill 模拟审稿，按严重度列出问题，先不改稿。` |

## 安装

从仓库根目录运行以下 PowerShell 命令。按需删减 `$names`，或把目标改为 Claude Code 的 `.claude/skills`。已有同名目录会跳过。

```powershell
$target = Join-Path $HOME '.agents/skills'
$names = 'paper-reading-skill', 'paper-storyline-skill', 'paper-draft-skill', 'paper-review-skill'
New-Item -ItemType Directory -Path $target -Force | Out-Null
foreach ($name in $names) {
    $destination = Join-Path $target $name
    if (Test-Path -LiteralPath $destination) {
        Write-Warning "Already installed: $name"
        continue
    }
    Copy-Item -LiteralPath "skills/paper-write-skill/$name" -Destination $destination -Recurse -ErrorAction Stop
}
```

也可手动复制选中的子目录，确保安装后直接得到 `~/.agents/skills/<子目录名>/SKILL.md`。公开评审抓取与校准计分脚本需要 Python 3.10+。

## 旧版迁移

原写作 Skill `paper-write-skill` 更名为 `paper-draft-skill`，原精读 Skill `paper-reading-analysis` 更名为 `paper-reading-skill`。评审名称不变。以上命令会保留旧版目录。若曾在旧版中添加个人模板或知识库，先备份并迁移自定义内容，再停用旧版，避免重复触发。
