# 用词与学术文风规范（Lexical Register）

管“用哪个词”，不管“写哪个语步”（语步与信息顺序见 [template-guide.md](template-guide.md)）。适用于 Mode A/B 的起草与润色，也适用于模板里“参考表达”的选词。

## 1. 简单词优先（Plain Academic English）

优先用朴素动词和具体名词：先写清“谁做了什么”，再考虑修饰。能用高频简单词表达的意思，一律不用华丽词。

- **动词具体**：`we compare X with Y`、`X reduces errors by …`、`we keep … and drop …`。
- **主语实在**：写方法、模块、数据集、指标，不写“机制 / 范式 / 闭环 / 权衡”这类空壳名词。
- **少名词化**：`analyze` 优于 `perform an analysis of`；`we use` 优于 `the utilization of`。
- **修饰语只加限定，不加气势**：删掉 `very`、`extremely`；`significantly` 只在确指统计显著性时保留。

## 2. 用词复查与候选表达

写完每段扫一遍；在原意和证据强度不变时替换，保留必要术语与专名。术语如 decouple、mitigate 若准确描述技术操作就保留。不要为了避免重复给同一概念换名。

| # | 避免 | 改用 | 备注 |
|---|---|---|---|
| 1 | leverage / leveraging | use | |
| 2 | utilize | use | |
| 3 | delve into | study, examine | |
| 4 | tapestry | （删） | 纯修辞，无信息 |
| 5 | holistic | full, complete, end-to-end | 末项仅在确指端到端时用 |
| 6 | pivotal | key, important | |
| 7 | showcase | show, present | |
| 8 | facilitate | help, let, allow | |
| 9 | multifaceted | complex, several | |
| 10 | reconcile | combine, align, resolve | `resolve` 仅在确指冲突时 |
| 11 | mitigate / alleviate | reduce, cut, ease | |
| 12 | bolster / ameliorate | improve, strengthen | |
| 13 | underscore | show, point to | |
| 14 | elucidate | explain, clarify | |
| 15 | harness | use | |
| 16 | paradigm | approach, method, setup | 仅当确指“范式”这一学术概念时保留 |
| 17 | seamlessly | （删）或 `without extra steps` | |
| 18 | intricate | detailed, complex | |
| 19 | realm / landscape | field, area, tasks | |
| 20 | endeavor | effort, attempt | |

**复查词**（全篇扫描重复使用，尤其检查相邻句）：`demonstrate`、`comprehensive`、`novel`、`robust`、`significant`、`crucial`、`effectively`。用 show 替代泛用的 demonstrate，删除无信息的修饰，保留统计显著性等准确表述。

## 3. 词汇分层：工程底层词 vs 学术概念词

| 层 | 例子 | 常用位置 |
|---|---|---|
| 学术概念层 | 任务名、问题名、方法名、能力主张 | 标题、摘要、引言、贡献条 |
| 机制实现层 | 模块名、token 级操作、训练/推理细节 | 方法节、实验设置、附录 |
| 内部工程层 | 内部代号、实验 run id、内部核对细节、排查过程 | 只进 `writing-records/` 或对话，**不进正文** |

- 标题与贡献条突出研究问题、发现或方法思想。只有实现约束本身就是贡献且有证据时，才突出 token 数等细节。摘要和正文分别在首次使用时解释必要缩写。
- 机制实现层的词首次出现时给一句可读的说明，不堆代号。
- 内部核对留在记录，影响结果解释或复现的口径差异须简明披露（见 `SKILL.md` 铁律 2 补充条款）。

## 4. 从抽象模板回到正文：必须重新具体化

模板要求抽象到论证功能层（[template-guide.md](template-guide.md) §1），但**回到正文时必须重新具体化**：把模板里的抽象名词换成用户研究里的具体动作与对象。

| 模板里的抽象词 | 正文里应写成 |
|---|---|
| 机制 | 具体动作：`we compare the two candidates`、`the selector drops …` |
| 范式 | 用户真实设定：`declarative and imperative forms` |
| 闭环 | 首尾呼应的具体句：`this is why … , which we measure in §4` |
| 权衡 | `we trade X for Y` / `this costs … but gains …` |

禁止把抽象词直译成英文大词后堆叠成句（`mechanism` / `paradigm` / `closed loop` / `trade-off` 连用）。

## 5. 写后复查

- **朴素、具体、直接**。读者能否一次说清谁在什么条件下做了什么，和谁比，结果如何？若连续堆叠抽象名词，回到事实账本写动作和观察。不要把“未检出差异”改写为“等效”，也不要为追求具体补造数字。
- **证据强度**。consistently 要检查所指范围内的反例，significantly 要有对应检验，robustly 要说明扰动条件，substantially 要给幅度和参照，universally 不能由有限测试外推。只掌握部分结果时明确范围。
- **信息密度**。约 40 词以上的英文句、一次超过 5 篇引用、多项指标或新缩写集中出现时复读。按论点分组，优先保留一项主要发现及必要限定。长短和数量只提示复查。摘要末句避免罗列补充实验，段落优先回答一个问题。
- **术语一致**。在已有记录中给易混概念记“内部别名 → 论文用名 → 首次定义位置”，复查标题、贡献、图例和附录。保留准确术语，无需逐词写豁免说明。

Light 按段、Full 按句检查。只记录影响理解或证据强度的改动及未解决项。
