# Sample Abstracts (内置参考)

本文件是**教学用结构范例**，不是论文全文库。每条只保留合规短摘录（节选，带省略号）+ 来源登记；**不整段搬运他人摘要**。

使用前须与实际论文核对，按 `traceability-workflow.md` 建立来源记录；未核实内容不能标为论文原句。VAR-3D 是改写示例，不是已验证的出版来源。这里的摘要结构不能替代介绍、方法或实验章节的来源分析。

---

## Abstract 1: SAR3D（背景→不足→方法→实验）

**来源登记**

| 字段 | 内容 | 核实状态 |
|---|---|---|
| Paper ID | SAR3D | — |
| 标题 | SAR3D: Autoregressive 3D Object Generation and Understanding via Multi-scale 3D VQVAE | 已核对 arXiv / CVF 页面 |
| 作者 | Yongwei Chen 等（S-Lab, Nanyang Technological University 等） | 已核对 arXiv 页面 |
| 会议 / 年份 | CVPR 2025 | 已核对 CVF Open Access 页面 |
| arXiv | 2411.16856（v3, 2025-03-23） | 已核对 |
| 链接 | https://arxiv.org/abs/2411.16856 | — |
| 许可 | arXiv 页面标注 CC BY 4.0 | 已核对（arXiv 标注） |
| 实际读取范围 | 摘要（结构教学用） | 仅结构层面引用 |

**合规短摘录**

> "…applying autoregressive approaches to 3D object generation and understanding remains largely unexplored."
> "…achieving fast 3D object generation in just 0.82 seconds on an A6000 GPU."

**4-component 拆解**：

| # | 组件 | 内容 |
|---|---|---|
| 1 | 背景 | Autoregressive models 在 LLM / LMM / 2D 生成的成功 |
| 2 | 不足 | autoregressive 在 3D 生成上未充分探索 |
| 3 | 方法 | SAR3D：multi-scale 3D VQVAE + next-scale prediction |
| 4 | 实验 | 0.82 秒生成 + 超过 SOTA + LLM 能 caption |

**句式类型标记**（通用化模板，非原句）：

- 导入句：`Autoregressive models have demonstrated X across Y.`
- 过渡句：`Despite these advances, applying X to Y remains Y.`
- 提出方法句：`This paper introduces Z, a novel framework that ...`
- 机制句：`By predicting X instead of Y, Z reduces ...`
- 扩展句：`Additionally, given X, we ...`
- 结果句：`Our experiments show that Z surpasses ... in both X and Y.`

---

## Abstract 2: SLAT（结构最完整范例）

**来源登记**

| 字段 | 内容 | 核实状态 |
|---|---|---|
| Paper ID | SLAT | — |
| 标题 | Structured 3D Latents for Scalable and Versatile 3D Generation（SLAT / TRELLIS） | 已核对 arXiv 页面 |
| 会议 / 年份 | CVPR 2025 | 已核对 CVF Open Access 页面 |
| arXiv | 2412.01506 | 已核对 |
| 链接 | https://arxiv.org/abs/2412.01506 | — |
| 许可 | **未核对**具体许可条款 | unknown |
| 实际读取范围 | 摘要（结构教学用） | 仅结构层面引用 |

**合规短摘录**

> "…a unified Structured LATent (SLAT) representation which allows decoding to different output formats…"
> "…significantly surpassing existing methods, including recent ones at similar scales."

**4-component 拆解**：

| # | 组件 | 内容 |
|---|---|---|
| 1 | 背景 | 直接进入方法（隐含了"3D asset creation 需要 flexible output"） |
| 2 | 不足 | 隐含——之前不能同时支持多种输出格式 |
| 3 | 方法 | SLAT 表示 + rectified flow transformers + 2B 参数 + 500K 数据 |
| 4 | 实验 | text/image 条件生成 + 超过 SOTA + 灵活输出 + local editing |

**特点**：背景 + 不足被压缩到一个长句里，方法 + 实验展开充分。适合写"已经熟悉领域、直接亮方法"的 abstract。

---

## Abstract 3: TAR3D（范式迁移型）

**来源登记**

| 字段 | 内容 | 核实状态 |
|---|---|---|
| Paper ID | TAR3D | — |
| 标题 | TAR3D: Creating High-Quality 3D Assets via Next-Part Prediction | 已核对 arXiv / CVF 页面 |
| 会议 / 年份 | ICCV 2025 | 已核对 CVF Open Access 页面 |
| arXiv | 2412.16919 | 已核对 |
| 链接 | https://arxiv.org/abs/2412.16919 | — |
| 许可 | **未核对**具体许可条款 | unknown |
| 实际读取范围 | 摘要（结构教学用） | 仅结构层面引用 |

**合规短摘录**

> "…migrate the multimodal unification and promising learning capabilities of the next-token prediction paradigm to conditional 3D object generation."
> "…can achieve superior generation quality over existing methods in text-to-3D and image-to-3D tasks."

**4-component 拆解**：

| # | 组件 | 内容 |
|---|---|---|
| 1 | 背景 | 隐含——"next-token prediction 在 LLM 上的成功" |
| 2 | 不足 | 隐含——"3D 缺少这种 paradigm" |
| 3 | 方法 | 把 next-token prediction 迁移到 3D：VQ-VAE + GPT + TriPE |
| 4 | 实验 | 多个 public dataset 上 text-to-3D / image-to-3D SOTA |

**特点**：把"把 XX 领域的成功范式搬到 YY 领域"作为核心 insight。适合"我做的工作是借鉴 / 迁移"的 abstract。

---

## Abstract 4: MAR-3D（挑战-方案型）

**来源登记**

| 字段 | 内容 | 核实状态 |
|---|---|---|
| Paper ID | MAR-3D | — |
| 标题 | MAR-3D: Progressive Masked Auto-regressor for High-Resolution 3D Generation | 已核对 arXiv / CVF 页面 |
| 会议 / 年份 | CVPR 2025 | 已核对 CVF Open Access 页面 |
| arXiv | 2503.20519 | 已核对 |
| 链接 | https://arxiv.org/abs/2503.20519 | — |
| 许可 | **未核对**具体许可条款 | unknown |
| 实际读取范围 | 摘要（结构教学用） | 仅结构层面引用 |

**合规短摘录**

> "…applying these advances to 3D generation presents three key challenges: the unordered nature of 3D data…"
> "…achieves superior performance and generalization capabilities compared to existing methods…"

**4-component 拆解**：

| # | 组件 | 内容 |
|---|---|---|
| 1 | 背景 | AR transformer 在多领域成功 |
| 2 | 不足 | 3 个明确 challenge（有序 vs 无序 / 压缩损失 / 缺乏 scaling） |
| 3 | 方法 | MAR-3D：pyramid VAE + cascaded MAR + 随机 masking + 条件增强训练 |
| 4 | 实验 | 优于 SOTA + 优于 diffusion（joint distribution modeling） |

**特点**：用 "However, X presents N key challenges" 一次性列 3 个 limitation，然后 "To address these" 一次性回应。适合方法要解决**多个明确问题**的 abstract。

---

## Abstract 5: VAR-3D（改写范例——从 SAR3D 派生，非出版来源）

> ⚠️ 这一条是**教学用改写文本**，用于演示"同一范式、不同 limitation"的写法。它不是任何已发表论文，**不可标为论文原句**，也不能作为事实来源引用。

**改写要点（vs SAR3D）**：

- 同样的背景范式（AR success → 3D 挑战）
- 不同的具体 limitation（information loss / geometric coherence / objective mismatch）
- 不同的方法名（VAR-3D vs SAR3D）
- 不同的训练策略（rendering-supervised vs multi-scale next-scale）
- 同样的结果句式（"surpasses / outperforms in both X and Y"）

**可复用模板**：

```
Recent advances in X have achieved remarkable success in Y.
However, Z remains challenging, primarily due to bottlenecks in W.
Specifically, existing approaches often suffer from A, causing B
before C. This effect is further amplified by D, ultimately
degrading E. Moreover, the conventional F paradigm induces G.
To address these issues, we propose M, which integrates ...
Additionally, we introduce N. Experiments demonstrate that M
significantly outperforms existing methods in both X and Y.
```

---

## 总结：4-component 公式

```
[背景] 已有方法在 X 领域成功
[不足] Despite/However, 在 Y 子问题上还差 / 没解决
[方法] This paper introduces M, which ...
[实验] Experiments show M surpasses ... in both X and Y.
```

中文口诀：**背景 + 你的卖点 + 实现细节（粗糙）+ 实验结果**。

"实现细节" 不要写公式、不要列公式编号——abstract 层面只要 1-2 个关键模块名 + 一个量化加速 / 提升数字即可。

---

## 引用纪律（与 `resources/papers/` 一致）

- 外部论文**只存合规短摘录**（节选 + 省略号）+ 来源登记（标题 / arXiv ID / 会议 / 链接 / 许可状态 / 读取范围）。
- 完整摘要、章节正文不放进本仓；需要时从 arXiv / 会议页读原文，并按 `traceability-workflow.md` 落来源记录。
- "未核对"就是未核对，不要写成"已核对"；许可状态不确定时写 unknown。
