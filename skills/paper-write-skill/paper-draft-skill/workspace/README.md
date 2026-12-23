# paper-draft-skill workspace

评估 / 迭代用的开发材料。克隆仓库后会看到 skill 的实际验证数据。

## 目录

| 文件 / 目录 | 说明 |
|---|---|
| `evals/` | Eval 测试集（输入 + prompts） |
| `evals/evals.json` | 所有 eval 用例（当前只有 1 个：consistency-review） |
| `evals/inputs/consistency-review-draft.md` | 测试用 draft（CVPR 投稿模拟，含5 个故意埋的不一致） |
| `iteration-1/` | 第 1 轮 eval 结果 |
| `iteration-1/consistency-review-with_skill/` | 用 skill 跑出来的结果 |
| `iteration-1/consistency-review-without_skill/` | baseline（不调用 skill）跑出来的结果 |
| `iteration-1/review.html` | 两份输出的可视化对比（用 skill-creator 的 generate_review.py 生成） |
| `iteration-1/benchmark.json` | 量化对比（with_skill 10/10 vs without_skill 7/10） |
| `iteration-1/desc-opt-report.html` | Description 优化报告（Windows 环境受限，run_loop 跑不全） |
| `trigger-eval-queries.json` | 触发评估 20 条查询（10 should-trigger + 10 should-not-trigger） |
| `iteration-2/` | 第 2 轮：Skill 指令修订、受约束摘要模板 v2、评估夹具与跑道 |
| `iteration-2/fixtures/` | 合成夹具（3 任务）+ 真实论文夹具（arXiv:1706.03762v7 摘要）+ 4 任务 20 条断言 |
| `iteration-2/grading-rubric.md` | 评分口径：逐条 pass/fail、必须引用证据、无部分分 |
| `iteration-2/grading/` | 评分结果落盘位置 |
| `iteration-2/static-checks.json` | `scripts/static_check.py` 的输出（链接 / front matter / 预算加总 / 索引登记） |
| `iteration-2/runs/` | 每次评估运行的隔离目录：prompt、skill 快照、原始输出、meta |

## 验证结论

第 1 轮 eval（consistency-review 任务）：

| | with-skill | without-skill |
|---|---|---|
| Pass rate | **10/10** | **7/10** |
| 时长 | 77s | 62s |

with-skill 多覆盖的 3 项：①显式 4-component 诊断表、② camera-ready checklist、③显式引用 paper-draft-skill 方法论。

## 本轮跑法（mcode 顺序执行）

```bash
# 静态检查（无需模型）
python scripts/static_check.py --out workspace/iteration-2/static-checks.json

# 行为评估：顺序执行，命中 Token Plan 配额会自动整批中止并保留已完成运行
pwsh -NoProfile -File scripts/run-eval.ps1 -Tasks T2-missing-source-refusal
pwsh -NoProfile -File scripts/run-eval.ps1 -Tasks T1-extract-constrained-moves
pwsh -NoProfile -File scripts/run-eval.ps1 -Tasks T3-section-classification
pwsh -NoProfile -File scripts/run-eval.ps1 -Tasks T4-real-paper-resource
```

**不要并行启动多个 `mcode exec`**：第一轮 9 个并行任务在两分钟内打满 Token Plan 配额，8 次返回 2056。顺序跑 + 单任务跑更稳。

## 如何重跑

需要 skill-creator 在 PATH 里：

```bash
# 重新跑 with-skill 和 baseline（2 个 agent 并行）
cd ../../..  # 回到 Claude skills 目录的同级
# 复制 evals/inputs/ 给 agent，prompt 让它读 .claude/skills/paper-draft-skill/SKILL.md
# 然后跑 generate_review.py 重新生成 review.html
```

## 限制

- `iteration-N/` 是累积历史，不要删除
- 下一轮 eval 应该建 `iteration-2/`，不要覆盖 `iteration-1/`
- 描述优化在 Windows 下 `subprocess` 找不到 `claude.cmd`，report 仅作记录参考