# 灭活 SARS-CoV-2 疫苗 CoronaVac 免疫特征的综合分析（Vaccines，2022）
证据基础：全文（Vaccines，2022；DOI: 10.3390/vaccines10060878）

## 第一遍：受试者结构、分析单位与统计方法

### 免疫表型部分实际只有两名受试者

2.9 节写得很清楚："For the multiple-timepoint immune cell percent in total PBMC of the two participants in the vaccination group, one-way RM ANOVA and Tukey's multiple comparisons test were performed"。也就是说，DC、Tfh 各亚群、B 细胞各亚群随五个时点的变化，全部来自 H1 与 H2 两个人。Fig. 4f 又对这两人做了 two-way RM ANOVA。以 n = 2 做重复测量方差分析，误差自由度接近零，F 检验在数学上无法成立；即便软件给出 P 值，也不具备推断意义。而 3.2 节的叙述方式是"we observed a significant expansion of circulating Tfh cells in PBMCs"，主语是"participants"，读者会误以为这是 13 人的群体结果。

### 抗体滴度用非配对检验处理配对数据

同一批受试者在 Day 0、14、28、35、45 反复采血，滴度是典型的重复测量。统计却用 Kruskal–Wallis 加 Dunn 多重比较（Fig. 1b），把同一个人不同时点当作独立组比较。这样做忽略了个体内相关，标准误被高估或低估取决于缺失结构；5 名受试者在中途退出（2.1 节给出的理由是"poor compliance or for getting bored with blood sampling"），使后期时点的样本构成发生变化，退出者的基线滴度若系统性偏低，Day 45 的均值就会被抬高。

### 十二种细胞因子乘多个时点，只用"多次 t 检验"

3.3 节报告 12 种细胞因子，方法写"multiple t tests were performed between stimulated and unstimulated groups"，没有任何跨 cytokine、跨时点的校正。同时把"# p < 0.1"作为一档显著性符号印在图上——把趋势线当作结论线使用，会显著提高假阳性。文中还写"Other cytokines ... did not generate significant differences after stimulation, indicating that CoronaVac induces minimal adverse events associated with inflammation"，用体外刺激后的细胞因子谱去推断临床不良事件，属于跨层推论，与方法学无关，但决定了结果如何被读。

### 组学部分的样本矩阵不完整，方法几乎空白

2.7 与 2.8 节交代：67 份样本中蛋白组做了 59 份、代谢组 64 份、脂质组 67 份，另 63 份做了细胞因子。缺失不是随机的（"some samples were exhausted"），而分析时未见缺失机制处理。更关键的是 2.8 节对质谱只写了一句"were also detected by mass spectrometry"：没有仪器型号、色谱柱、流动相、采集模式、搜库软件与数据库版本、归一化与缺失值填补策略，也没有多重检验校正与差异阈值。3.5 节直接给出"132 serum proteins had significant changes"，读者无从判断这个 132 是在什么 FDR 下得到的。

### 单细胞部分的可比性

scRNA-seq 用了 2 名接种者（21 岁与 42 岁，各四个时点）与 3 名康复者（各一个时点），共 11 个样本、103,931 个细胞。方法只写了 Cell Ranger 与 Loupe Browser（版本 5），没有写整合与批次校正方法，也没有写差异表达所用的检验与阈值。把"33 个差异基因""62 个""13 个"这三个数字当作相似度指标（3.4 节），前提是三次比较的功效相同；而康复组只有 3 人、接种组只有 2 人，样本量与细胞数都不同，差异基因的数目主要反映功效而非生物学距离。

### 没有样本量与效能说明

全文未出现任何样本量估算或效能分析。对以"多时点动态"为核心的设计，13 人、5 人退出、部分分析降到 2 人，这一衰减过程应在前言或方法中交代可检测的最小效应，文中没有。

### 无法核实（需补充材料）

免疫表型各面板的逐人数据；退出者的基线特征；组学的搜库参数与 FDR；scRNA-seq 的整合方法与差异表达阈值；细胞因子检测的复孔与标准曲线范围。

DeepSeek
