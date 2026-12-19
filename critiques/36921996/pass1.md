# ALOX5 介导的铁死亡在亨廷顿病氧化应激中构成独立细胞死亡通路（Genes & Development，2023）
证据基础：全文（Genes & Development，2023；DOI: 10.1101/gad.350211.122）

## 第一遍：实验安排、剂量与统计

### 细胞死亡的重复被当成独立样本

多张图注写"Cell deaths were calculated from three replicates"，随后接"P-values were derived from two-tailed unpaired t-test"。三个复孔来自同一次铺板、同一次处理，属于技术重复；以此做 t 检验，n 被人为放大，方差被低估。真正的独立单位应是"一次传代—一次诱导—一次计数"。文中没有一处说明这三个数字是三次独立实验还是三个孔。

### 抑制剂组合的比较没有校正

Fig. 3A/B 同时比较铁死亡抑制剂（Ferr-1、Lip-1、DFO）、凋亡抑制剂（zVAD）、自噬抑制剂（3MA）与坏死抑制剂（Nec-1），每组再与单用 TBH 对照，全部用两两 t 检验。六条通路、多组比较，未提任何多重校正。这类设计的目的是"排除其他死亡方式"，而排除性结论恰恰最经不起假阳性——只要 zVAD 组偶然落在 0.05 以下，结论方向就会反转。

### 两种细胞系的氧化应激剂量相差三十余倍

HT-22 用 10 μmol/L TBH 处理 8 小时，SK-N-BE(2)C 用 350 μmol/L 处理 24 小时（Fig. 3A 与 3C）。同一条"ACSL4 非依赖"的结论建立在两种截然不同的氧化强度上。TBH 剂量决定脂质过氧化的起始速率与亚细胞定位，高剂量下谷胱甘肽系统被迅速击穿，通路归属可能随之改变。作者没有解释为何两株细胞需要相差 35 倍的剂量，也没有在任一株内做剂量梯度来检验结论是否稳健。

### siRNA 浓度写成了微摩尔级

RNA 干扰一节写"transfected with 60 μM siRNA duplex"，FSP1/GCH1/DHODH 一组写"40 μM"。常规 siRNA 工作浓度是 10–50 nmol/L，两者相差约三个数量级。若按字面执行，这种浓度下的脱靶效应与细胞毒性足以单独改变死亡读数；若属单位笔误，则应更正。无论哪种情况，读者都无法据此复现。每组只用一个 SMARTpool，没有第二条独立序列，也没有回补实验。

### 筛选缺少"转染成功"的横向标尺

六个脂氧合酶同工酶各敲一次，只有 ALOX5 组的死亡下降。qPCR 显示六组敲低效率各自成立（Fig. 4B），但那是每条序列对自身靶标的效率，不能证明六次转染的递送效率可比。若 ALOX5 那一组的转染效率恰好更高，结论就会被系统性夸大。缺一个跨组通用的阳性对照（例如敲一个已知影响该死亡模型的基因）。

### 两组生存曲线的样本量不对称

Fig. 2F：HD 21 只、HD/Acsl4-null 7 只，P = 0.1356。以 7 只动物得出的阴性结果被写成"inactivation of the ACSL4-dependent ferroptosis fails to show any effect on the life span"，并且这两组小鼠没有做任何表型分析（作者自己写"Future studies are required to further characterize the pathological phenotypes"）。与之对照，Fig. 6D 的 HD 21 只对 HD/Alox5-null 25 只、中位生存 94 天对 134 天、P < 0.0001，这一条是站得住的。

### 组织学定量的 n 前后不一致

Fig. 6E 图注写"four mice for each group"，而 Fig. 6F 与 6H 的图注写"n = 6"，测的却是同一批 TfR1 阳性神经元计数。同一指标出现两个样本量，读者无法判断哪一个是实际用于统计的。此外，TfR1 阳性细胞的计数、clasping 评分与旷场行为均未交代是否盲法、是否随机化测试顺序。

### 半衰期估计越出观测窗

Fig. 5C 由放线菌酮追踪的密度定量拟合 FLAP 半衰期，结论是"from 6 to >12 h"。">12 h"意味着真实半衰期落在采样时间之外，只能给出下界；图注也未说明拟合模型、时间点个数与 R²。

### 统计描述只有一句话

统计节写：GraphPad Prism 9、mean ± SD 或 SEM、生存曲线用 log-rank Mantel–Cox。没有说明何时用 t 检验、何时用方差分析，没有多重比较策略，除 0.1356 与 <0.0001 外一律以星号表示。

### 无法核实（需补充材料）

三次"replicates"的性质；TBH 剂量的选择依据；siRNA 的实际终浓度与转染效率；TfR1 计数与行为评分的盲法；生存队列的性别与批次构成；动物伦理批号。

DeepSeek
