---
id: abstract.example.vaswani-2017-attention
kind: example
section: abstract
version: 1
status: verified
sources: ["P-ATTN-2017 — Attention Is All You Need（NeurIPS 2017；arXiv:1706.03762v7）"]
evidence_level: primary-source-read
tags: [abstract, machine-translation, transformer, real-paper]
---
# P-ATTN-2017 来源记录

## 书目信息

统计口径见[摘要分析](../analyses/vaswani-2017-attention-abstract-analysis.md)中的“实际统计”。下表句号编号对应完整摘要，不能用短摘录复算词数。

| 字段 | 内容 | 核实状态 |
|---|---|---|
| Paper ID | P-ATTN-2017 | 本 Skill 内部编号 |
| 标题 | Attention Is All You Need | 已核对 arXiv 页面 |
| 作者 | Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Lukasz Kaiser, Illia Polosukhin | 已核对 arXiv 页面 |
| 年份 | 2017（arXiv v1 2017-06-12；本页为 v7，2023-08-02 修订） | 已核对 |
| 会议 / 期刊 | NIPS 2017（NeurIPS 2017） | **未从会议官网二次核对**，仅据 arXiv 页面与广泛引用判断 |
| URL | https://arxiv.org/abs/1706.03762 | 已核对 |
| DOI | 未登记 | unknown |
| 许可 | arXiv 托管版本，作者保留版权；本页仅保存摘要短摘录与原创分析 | arXiv 许可声明未逐条摘录 |
| 实际读取范围 | **仅摘要（Abstract 段，7 句）** | 已核对 |
| 未读取部分 | 正文、图表、附录、实验设置、参考文献 | 未读取 |
| 核实方式 | 抓取 arXiv abs 页面并提取摘要原文、作者、版本历史 | 已完成 |

## 读取边界

- 本记录只覆盖摘要。正文与表格未读取，因此不得从本记录推出方法细节、消融结论或显著性主张。
- 摘要中的数值（28.4 BLEU、41.8 BLEU、3.5 天、8 GPU、超过 2 BLEU）按摘要原样登记，**未在正文表格中二次核对**。
- 会议归属（NIPS 2017）标为未二次核对；引用时以 arXiv 版本为准更安全。

## 可用定位

| Source ID | 定位 | 内容 |
|---|---|---|
| P-ATTN-2017-abstract-S1 | 摘要第 1 句 | 序列转导模型依赖 RNN/CNN 的现状 |
| P-ATTN-2017-abstract-S2 | 摘要第 2 句 | 最佳模型还用注意力机制连接编码器与解码器 |
| P-ATTN-2017-abstract-S3 | 摘要第 3 句 | 提出 Transformer，主张去掉循环与卷积 |
| P-ATTN-2017-abstract-S4 | 摘要第 4 句 | 两个翻译任务上的质量与训练效率结果 |
| P-ATTN-2017-abstract-S5 | 摘要第 5 句 | 英德翻译 28.4 BLEU 的具体数字 |
| P-ATTN-2017-abstract-S6 | 摘要第 6 句 | 英法翻译 41.8 BLEU 与训练成本对比 |
| P-ATTN-2017-abstract-S7 | 摘要第 7 句 | 泛化到成分句法分析任务 |

对应分析见 [abstract 分析](../analyses/vaswani-2017-attention-abstract-analysis.md)。
