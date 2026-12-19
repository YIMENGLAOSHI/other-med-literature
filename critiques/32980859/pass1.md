# RNF115 缺失抑制自噬体成熟与胃癌生长（*Cell Death & Disease*，2020）
证据基础：全文（*Cell Death & Disease*，2020;11:810；DOI: 10.1038/s41419-020-03011-w）

## 第一遍：研究方法与统计

### 全篇只有一条 shRNA，靶点之外没有第二道验证

Results 开头写 "Using RT-PCR and western blot to evaluate the expression of gene and protein products, an effective shRNA against RNF115 (shRNF115) was identiﬁed (Fig. 1a)"，Materials and methods 只给出一条靶序列 CGTCTGAATAGAATTAATT，配一句"negative control shRNA sequence consisted of an oligonucleotide sequence with no sequence homology to any known human gene"。全文没有第二条独立 shRNA，没有 siRNA 交叉验证，也没有 CRISPR 敲除。回复实验只做到 SQSTM1 这一个自噬底物（Supplementary Fig. S2b：在沉默细胞中转染 RNF115 表达质粒后 SQSTM1 下降），而荷瘤与腹腔种植两个表型（Fig. 5d–f）没有任何 rescue。于是"敲低 RNF115 抑制肿瘤生长"这一句，读者无法排除它来自 shRNF115 的脱靶效应。在只有一个试剂、一个胃癌细胞系（BGC823）的条件下，这是最便宜也最必要的对照，却没有做。

### 自噬通量只报了"加 CQ 后不再升高"，没报增量

判定通量的关键句是："the levels of LC3B-II were not further increased in RNF115-depleted cells treated with CQ compared with control cells, indicating that the loss of RNF115 may block autophagic ﬂux"（Fig. 2a, b；CQ 50 μM, 4 h）。问题在于 Fig. 2a, b 呈现的是 LC3B-II/GAPDH 的归一化值，而不是"加与不加 CQ 的差值"。通量分析的标准读法是看 ΔLC3B-II(CQ+) − ΔLC3B-II(CQ−)：只有敲低组的这个差值显著小于对照，才能说通量被阻断；若只是两组绝对值都不再升高，也可能仅仅是敲低组的基础水平已经饱和。作者没有给出该差值，也没有做巴弗洛霉素 A1 的平行实验。同一问题出现在过表达方向：Supplementary Fig. S2a 报告 RNF115 过表达使 LC3B-II 与 SQSTM1 同时下降，正文写成 "may promote the rate of autophagic ﬂux and/or increase the degradation of autophagic substrates"——一个 "and/or" 把两种互斥解释并列，而这两者在实验上可分（加溶酶体抑制剂后是否回升）。

### 共定位与斑点计数把同一张玻片上的细胞当成独立重复

Fig. 1d、1f、3a、3c 的图注一律写 "Data are means ± s.d. of at least 50 cells scored"，Fig. 3 的 GFP+RFP+ 斑点同样以 50 个细胞为单位。统计方法节只有一句 "Differences between groups were analyzed using the Student's t test for continuous variables"。把同一次转染、同一张盖玻片上的 50 个细胞当作 50 个独立观测做 t 检验，等于把"细胞间变异"当成了"实验间变异"，n 被人为放大，P 值随之偏小。正确做法是以独立实验次数为统计单位（文中 Western 只写 "at least three independent experiments"），或使用嵌套/混合效应模型。全文没有一处这样做，也没有说明斑点是人工计数还是软件计数、是否盲法计数。

### 细胞接种量在两个位置对不上

Materials and methods 的 "Tumorigenicity in nude mice" 写 "subcutaneously injected in the right axilla of randomized BALB/c nude mice (3 × 10^6 cells/mouse, n = 6)"；Fig. 5d, e 的图注写 "(4 × 10^6 cells/mouse) were injected subcutaneously in BALB/c nude mice. At day 19, excised xenograft tumors were imaged and weighed (n = 6)"。同一实验的接种量相差三分之一，而核心结论正建立在两组肿瘤重量差之上。n = 6 没有样本量依据；"randomized" 只出现在一句话里，没有说明随机单位与随机方法；没有盲法；没有肿瘤体积随时间的变化曲线；正文不出现任何克数、比例或具体 P 值，Fig. 5e 只有照片与星号。

### 二十余组比较共享一个 t 检验

"Statistics analysis" 全节三句话：mean ± s.d.、Student's t test for continuous variables、p < 0.05 双侧。但全文至少包含 Fig. 1b–g 的 6 组比较、Fig. 2a–g 的 7 组、Fig. 3a–d 的 4 组、Fig. 4e–g 的 3 组、Fig. 5a–f 的 5 组，另有 Supplementary Fig. S1–S7 的多组对照。其中 Fig. 5a 是"血清饥饿 18 h 后用 10% FBS 刺激的多个时间点"，属重复测量结构；Fig. 5c 是 100、200、400 cells/well 三个接种密度的克隆计数，三个密度是否各自统计、是否合并，方法节只写 "cells were plated in triplicate at 100, 200, and 400 cells/well, and cultured for 2 weeks in 24-cell plates"，读者无法还原。既未做多重比较校正，也未说明时间点之间如何处理，更未报告任何一组的具体 P 值（全文只有星号档位）。统计软件与版本同样未写——方法节没有出现 GraphPad、SPSS 或 R 的任何版本号，读者无法据此复算。qRT-PCR 的定量方法、Western 的扫描设备与条带定量软件也一并缺失。

### 半衰期与泛素化实验既没有时间点，也没有定量

STX17 的稳定性被写成机制的核心，实验却只有一句 "We next measured the half-life of STX17 using the protein translation inhibitor cycloheximide (50 μg/ml) in RNF115-silenced cells"，结果指向 Supplementary Fig. S4，正文的结论是 "knockdown of RNF115 promoted the decay of STX17 protein comparing with that control group"。这里缺三样：CHX 加入后的取样时间点、每个时间点的条带定量、以及由这些点拟合出的半衰期数值。没有这三样，"promoted the decay" 就是对着一条没有标注的印迹作出的判断，而"半衰期缩短"本应是一个带单位的数字。泛素化实验同样：Supplementary Fig. S5 以 "ubk48-linked or ubk63-linked" 描述结果，方法节却完全没有交代两种链特异抗体的来源、IP 的输入量与洗脱条件，也没有说明是否做过 MG132 预处理（MG132 只出现在 GFP-TRAP 一节，20 μM、4–6 h）。一个以"蛋白稳定性"为核心表型的机制研究，稳定性的度量方式却是全文最模糊的一处。

### 无法核实（需补充材料）

第二条 shRNA 或基因敲除验证；Supplementary Fig. S1–S7 的数值与重复次数；CQ 实验的 ΔLC3B-II 与巴弗洛霉素 A1 对照；STX17 半衰期（CHX 50 μg/ml）的拟合曲线与半衰期数值；K48/K63 泛素化实验的重复次数与定量结果；荷瘤实验的随机化方法、盲法、肿瘤重量原始值与 P 值；Kaplan–Meier Plotter 876 例的截点定义、HR 与 95% CI；组织芯片的例数、评分标准与统计方法——正文与可见图注均未提供，本批判无法核实。

DeepSeek
