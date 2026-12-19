# circTmeff-1 在小鼠吗啡成瘾记忆形成中的作用（*Cells*，2023）
证据基础：全文（*Cells*，2023；12: 1985；DOI: 10.3390/cells12151985）

## 第二遍：证据强度与结论边界

### "circTmeff-1 是 NAc 特异的"结论被 qPCR 数据部分反驳

摘要写"QRT-PCR analysis revealed that circTmeff-1 was highly expressed in the NAc core but not in the NAc shell"，但正文（Results 节）没有展示 qPCR 的原始数据，只给了一张柱状图。如果 circTmeff-1 真的只在 NAc core 高表达，那它的功能应该局限在 core 区域，但作者同时在 NAc shell 中敲低了 circTmeff-1 也观察到了 CPP 评分变化——这两处数据矛盾。如果 NAc shell 中 circTmeff-1 本来就不高，knockdown 后不应该有效果，除非 AAV 在 shell 中的脱靶或非特异效应。作者没有解释这个矛盾。

### "调控成瘾记忆"的结论缺少通路层面的直接证据

作者说 circTmeff-1"可能通过 MAPK 和 AMPK 通路"调控成瘾记忆——但这完全是 GO/KEGG 富集分析的推断。正文没有任何 Western blot 数据显示 circTmeff-1 敲低后 p-ERK/p-JNK/p-p38 或 pAMPK 的变化。更关键的是，如果 circTmeff-1 真的通过 MAPK 调控成瘾记忆，那药理学阻断 MAPK（如 U0126）应该能逆转 circTmeff-1 敲低的效应——作者没有做这个正交验证。

### 特异性：只有吗啡 CPP，没有区分"成瘾特异" vs "一般学习/奖励"

作者做了吗啡、可卡因、甲基苯丙胺和食物四种 CPP，但正文 Results 只展示了吗啡的结果——其他三种 drug CPP 和食物 CPP 是真的做了还是计划做了没展示？Methods 提到了"cocaine/methamphetamine/food CPP was consistent with the aforementioned strategy"，但 Results 和 Figure 里没有出现任何 cocaine/methamphetamine/food CPP 的数据。

如果 circTmeff-1 只调控吗啡 CPP，那它是吗啡特异的；如果调控所有 drug CPP 但不调控食物 CPP，那它是药物成瘾特异的；如果连食物 CPP 都调控，那它可能只是一般性的记忆调控因子。这个区分对理解 circTmeff-1 的功能至关重要，但作者完全没有呈现相关数据。

### 重复实验的数据与统计方法不透明

Methods 说 RNA-seq 用了 n=3，但 knockdown 实验的每组小鼠数量、每个实验的重复次数都没有统一列出。CPP 评分的统计方法——如果是配对设计（同一组小鼠 pre-training vs post-training），应该用配对 t 检验或 Wilcoxon signed rank test；如果是两组独立小鼠比较（WT vs KD），应该用独立 t 检验。正文没有说具体用了什么检验，也没有报告统计软件和版本。

### NAc core vs NAc shell 的功能定位缺乏足够证据

NAc core 和 shell 在成瘾中的功能差异已有大量文献（shell 与奖励正性强化相关，core 与行为执行相关）。作者发现 circTmeff-1 在 core 高表达，并在两个区域做了 knockdown。但：（1）如果 shell 中 circTmeff-1 表达本来就不高，knockdown 有效应说明它在 shell 中也有功能，或者 AAV 有脱靶；（2）作者没有做 circTmeff-1 的原位杂交来验证 core vs shell 的表达模式，只用了 qPCR，而 qPCR 从 600 µm punch 取样可能包含了邻近区域。

### 与作者之前的研究重复度

Introduction 提到"Our previous study found that circTmeff-1 in the NAc plays an essential regulatory role in incubating context-induced morphine craving [23]"——但本文的核心方法（CPP 模型、NAc core/shell knockdown、circRNA-seq）与之前研究有大量重叠。正文中没有详细讨论本文与之前研究的区别（例如之前研究发现了什么、本文在此基础上新增了什么数据）。

### 无法核实（需补充材料）

AAV knockdown 在 NAc core vs shell 的效率验证；circTmeff-1 敲低后 MAPK/AMPK 通路的 Western blot 数据；其他 drug CPP（cocaine/methamphetamine）和食物 CPP 的结果；circTmeff-1 环状结构的 divergent primer 验证；所有行为测试的精确样本量与原始数据；与之前研究的详细区分——正文均未提供，本批判无法核实。

DeepSeek
