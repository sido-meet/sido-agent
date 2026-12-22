# 资源规范（Markdown + YAML front matter）

资源根目录 `resources/`，`index.md` 为入口。每篇来源登记 `papers/<paper-id>.md`；各功能分类 `<section>/` 下按需建 `examples`、`analyses`、`strategies`、`templates`。

## 四层职责（逐级提炼，不重复搬运）

| 层 | 回答的问题 | 保存什么 | 不保存什么 |
|---|---|---|---|
| Examples | 原文是什么 | 来源、版本、定位、合规短摘录、实测词数/句数/段数及口径 | 分析、抽象结论 |
| Analyses | 原文怎么写 | 逐句/逐段语法、修辞功能、信息结构、逻辑关系、写作弱点、缺口（允许深入绑定原文） | 冒充通用规律的建议 |
| Strategies | 为什么有效、能迁移什么 | “原文做法 → 通用规律”映射、适用/不适用研究类型、预算依据、支持与反例 | 逐句复述、整段统计 |
| Templates | 下一篇怎么写 | 四节写作指南：整体策略、语步总览表、每步 6 条要点（含纯修辞参考表达与 `❌/✓` 避坑）、全局逻辑约束 | 原文技术内容、实测统计、预算推导、来源依据、不可迁移清单、必要性、适配原则 |

## 必填元数据

- **通用**：`id`（唯一）、`kind`（`example/analysis/strategy/template`）、`version`、`section`、`status`（`provisional/verified/retired`）、`sources`、`evidence_level`、`tags`。
- **template 额外**：`strategy`（对应策略 ID）、`recommended_budget`（一行）、`applicability`（一句话）。正文规范见 [template-guide.md](template-guide.md)。
- **索引列**：`ID | 类型 | 章节/功能 | 策略标签 | 状态 | 来源 | 相对路径`。
