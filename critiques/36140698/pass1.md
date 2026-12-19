# 六种法医常见体液/组织 small RNA 图谱的大规模平行测序表征（*Genes*，2022）
证据基础：全文（*Genes*，2022；DOI: 10.3390/genes13091530，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 每组 5 人，却用差异表达直接定义"特异标志物"

样本设计是"Five people were sampled for each type of sample"，共 30 例（含一例技术重复 VB006）。差异分析用"q-value < 0.05 and the absolute value of Log2 Ratio >1"，在 5 对 5 的比较上执行。n=5 的组间比较对表达量的个体波动极其敏感：一份月经血样本若因经期天数不同而 miRNA 谱偏移，就足以把某个 RNA 推过 2 倍线或压回线下；全文没有功效分析，也没有给出各比较的实际检验统计量分布。更关键的是，"绝对特异标志物"（ASM）要求某个 RNA 相对另外五个组都满足 log2FC>1 且 q<0.05，这等于对同一个 RNA 连做五次检验；作者用的 DEGseq2 给出的是逐比较的 q 值，没有交代是否对五重比较再做校正。一个 RNA 只要在某一组里被两名高表达个体拉动，就可能同时通过五道门槛。以这样的样本量产生 90 个 ASM，每个 ASM 的后验可靠度都不会高。

### "any"与"all"的歧义直接改变 ASM 的定义

方法节写 ASM 的判据是"the criteria of log2FC of more than 1 when the expression was compared with any of the other five groups and a q-value less than 0.05"。"any"在英文里既可读作"与任一其他组比较时"（只需胜过一组），也可读作"与其余每一组比较时"（需全部胜过）。这两种读法产生的 ASM 集合完全不同：前者会把只在两组之间有差异的 RNA 也算作绝对特异，后者才是真正的六选一。从 Table 3 的记录方式（每行给出"I/II/III/IV 各几组"的计数，如"5""1 4"）看，作者实际执行的是后者；但正文用的是"any"。方法定义的这一处歧义，使读者无法仅凭文字复现 90 这个数字。

### 定量路径前后不一致：UMI 绝对计数与 RSEM 相对丰度并用

文中反复强调 UMI 的价值："the raw expression level of small RNA was calculated by counting the absolute numbers of molecules using UMI"，并称"Compared with the methods of counting reads directly, UMI could provide the absolute quantified estimates"。但紧接着写"they were standardized as EXP values with RSEM (v1.2.12)"。RSEM 是基于期望最大化、把读数分配到转录本的相对定量工具，其输出依赖有效长度与文库组成；用它去"标准化"UMI 分子计数，等于把绝对量重新变回相对量，UMI 的优势在这一步被抵消。作者既没有给出从 UMI 计数到 EXP 的公式，也没有说明 EXP 与"absolute numbers of molecules"之间的关系。这一处不澄清，全文所有以 EXP 为基础的比较（表达分级、ASM 表达水平、参考基因稳定性）都建立在一个未定义的量上。

### 参考基因筛出来之后没有用

另一处逻辑断裂是参考基因。"3.4 Reference Genes"一节用 ERgene 筛出 11 个参考基因（含 U6、let-7 家族、miR-22-3p、miR-26a-5p、miR-451a 与 piR-020829），并承认"it was almost impossible to find universal small RNAs"，结论是"the optimal reference gene should be selected according to the target sample types"。问题在于：全文的差异分析与表达分级都用 EXP 值直接比较，从未使用任何一个参考基因做归一化；若用了，就应给出归一化后的数值；若没用，这一节就只是一份与主分析无关的清单。把参考基因写成"predicted based on MPS data"也说明它们没有经过 RT-qPCR 验证，仅由同一批测序数据内部稳定性筛出。

### 唾液与皮肤有七成读数没有落到人类参考序列上

Table 1 给的平均比对率是：MB 77.34%、SA 29.31%、SE 94.21%、SK 33.90%、VB 89.18%、VS 77.94%。唾液与皮肤两组有约 66–71% 的读数没有比对上，作者的解释是"The low human RNA or high microbiome RNA could be one of the reasons"。但方法里已经声明"tRNA and rRNA were deleted"，而未比对读数的分类构成（microbial、adaptor dimer、primer contaminant、降解片段）从未报告。这直接影响结论：一个在唾液里"未检出"的 RNA，可能只是该样本人类 small RNA 占比过低；同理，皮肤组 10 个 ASM 全部是 RF 编号的 snoRNA，也可能只是非人类读数占比不同造成的相对丰度变化。没有未比对读数的去向表，缺失与存在都无法区分。

### 聚类与降维只给了"看起来分得开"

分辨力的验证是层次聚类（"based on Euclidean distance"）与 t-SNE。两处都有问题。其一，EXP 值的跨度从 0 到上千，直接算欧氏距离会使少数高表达 RNA 主导整个距离矩阵，文中没有说明是否做 log 转换或标准化。其二，t-SNE 没有给出 perplexity、迭代次数、随机种子，n=30 时不同参数会给出完全不同的邻域结构。其三，也是最重要的：没有任何量化判据——没有混淆矩阵、没有留一交叉验证、没有分类准确率，结论句是"most samples from the identical group were gathered together"与"four samples could cluster correctly except for one sample mixed with MB"。对一篇要推荐标志物用于法医鉴定的论文，聚类图本身不构成验证。

### 技术重复只有一个，且只覆盖文库制备

可重复性证据是 VB002 与 VB006 的 Pearson 相关系数 0.9794。这是一对样本、一次比较，只能反映同一份血样在两个文库之间的相关性，不能反映批间、操作者间或个体间的变异；Pearson 系数又由少数高丰度 RNA 主导，在表达谱上很容易接近 1。文中据此写"the quality of the library construction and sequencing were reliable"，把一次技术重复的结论扩大到了整体数据质量。

### 无法核实（需补充材料）

Table S1 的逐样本 RIN、浓度、读数、比对率；各组供者的年龄、性别、月经周期与用药信息；未比对读数的分类构成；UMI 去重前后读数与去重率；DEGseq2 的实际版本、参数与五重比较的校正方式；每个 ASM 的逐样本表达值；聚类所用距离与转换设置；t-SNE 参数。以上均为复现本文数字所必需，正文与可见补充材料中均不存在，本批判无法核实。

DeepSeek
