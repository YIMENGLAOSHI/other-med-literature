# 细菌群体感应编排纵向互作以塑造口腔生物膜菌群组装（*Microbiome*，2023）
证据基础：全文（*Microbiome*，2023；11:241；DOI: 10.1186/s40168-023-01699-4）

## 第一遍：研究方法与统计

### 体外模型的生物学重复数与统计效力

OBMA 主实验声称"8 replicates"，但 11 天培养、每天取样，随后做 shotgun 宏基因组测序。Methods 中没有给出这 8 个重复的测序深度（reads 数）、组装后的 contig 数量、去冗余后的基因数——这些是判断 metagenomics 结果可靠性的基础。8 个重复对于一个每日取样的时间序列研究来说尚可，但作者在结果中按 day 聚合数据并做时间差异分析时，没有说明每个 day 是否有完整的 8 个样本进入测序、还是有缺失。16S 扩增子的 AI-2 干扰实验用了 3 个生物学重复（对照组和干扰组各 3 个），3 个重复是微生物组研究的最低临界值，对 ssANOVA 和差异丰度分析的统计效力有显著限制。

### QS 蛋白同源物检索的阈值选择

QS 蛋白同源物通过 DIAMOND BLASTP 检索，阈值为 sequence identity ≥30%、alignment coverage ≥50%、e-value ≤1e-5。30% 的序列一致性是一个宽松的阈值——在蛋白质超家族中，30% identity 可能只对应保守的结构域折叠，不足以确认相同的生化功能。作者用了 CDD 保守域和 NR 注释进一步筛选，但没有报告经过这两轮筛选后，7531 个候选中有多少被保留为 2291 个；也没有给出被 CDD 丢弃的候选的 identity 分布。一个 30% 序列一致性的 BLAST hit 在 CDD 中能否被识别为对应功能域，取决于该蛋白家族的保守性。作者"careful screening"的具体操作步骤没有展开。

### 归一化方法的选择

QS 同源物的相对丰度除以 recA（单拷贝管家基因）丰度进行归一化，代表"每个细胞的平均拷贝数"。这个方法在 metagenomics 中是合理的，但依赖两个前提：(1) recA 在所有参与分析的细菌中确实是单拷贝；(2) recA 的表达或丰度不随生长阶段变化。作者没有提供任何数据验证 recA 在他们的模型系统中满足这两个假设。更重要的是，这种归一化只能给出"平均拷贝数"，无法区分"少数细菌有多个拷贝"和"多数细菌有一个拷贝"两种完全不同的生物学含义。作者在结果中将"归一化丰度"直接解读为"QS 信号传递的强度"，忽略了这种不确定性。

### 统计方法的报告不足

全文仅在 Methods 的 Statistical analysis 段列出"Shannon index、PCA、Spearman's correlation、MetaDprof with ssANOVA"，没有给出任何检验的具体输出：p 值、校正后 p 值（FDR）、效应量（如 r 值）、置信区间。Spearman 相关检验在 Fig. 2E 中用来关联核心菌属与代谢通路，但图注没有显示相关系数的具体范围，也没有报告是否做了多重比较校正。AI-2 干扰实验的 ssANOVA 用来比较 MetaDprof 的时间-丰度轨迹，但 Methods 只写"unpaired"，没有说明具体的模型设定、平滑参数的选择，也没有报告 FDR 校正的阈值。Microbiome 这类期刊在 2023 年已经明确要求统计结果应报告具体的统计量和 p 值，但全文中除了 Fig. 5B 图注提到"gray shaded area indicating significant time interval"，没有任何具体的数字。

### 时间序列的数据分析策略

OBMA 模型定义了 AP（day 0-2）、GP（day 2-5）、MP（day 5-11）三个阶段。阶段划分的依据是"successional characteristics"（Results 首段），但没有给出量化标准——是按 Shannon index 拐点、按优势菌属组成变化、还是按 PCA 的分组。作者还进一步细分 AP 为 AP1（day 0-1）和 AP2（day 1-2），因为"Shannon index on day 2 had a distinct increment"——这是一个基于数据的后验划分，而不是预先设定的。这种事后定义阶段边界，然后按阶段分组做统计检验，容易引入分析偏倚：如果阶段划分本身就是基于观察到的趋势，那么组间差异的显著性检验就不再是无偏的。

### 无法核实（需补充材料）

每个时间点实际进入测序的样本数；shotgun 测序深度（每个样本的 reads 数）；组装后的 contig 统计（总数、N50、总长度）；去冗余后的基因数；DIAMOND BLASTP 后 CDD 筛选的具体标准和丢弃比例；recA 归一化的验证数据；所有统计检验的具体 p 值、效应量和 FDR 校正结果；ssANOVA 的平滑参数设定；Spearman 相关检验的 r 值矩阵；AI-2 干扰实验中 D-ribose 的具体浓度和给药方式。

DeepSeek
