# 人类性别偏向性 microRNA 的鉴定与分析（*Genomics, Proteomics & Bioinformatics*，2018）
证据基础：全文（*Genomics, Proteomics & Bioinformatics*，2018；DOI: 10.1016/j.gpb.2018.03.004）

## 第一遍：研究方法与统计

### 八个数据集里没有一处给出男女样本数

Results 只写 "Finally, we obtained 8 miRNA expression datasets suitable for further analysis (Figure 1A)"，随后在 "Identification of the sex-biased miRNAs" 一节列出组织与数据集编号，Table 1 给的是每个数据集的 miRNA 数目与 MmiR/FmiR 计数，唯独没有每个数据集的男性与女性样本数。Wilcoxon 检验的效能完全取决于两组样本量，若某个数据集只有三男两女，任何 P < 0.05 都可能来自个体差异而非性别。作者在讨论中承认 "the number of male and female samples could be imbalanced in a particular dataset, resulting in additional bias"，却在正文与表格中都没有公开这个关键变量，读者无法判断 73 与 163 这两个数字建立在什么样的样本基础上。这一点对后续所有特征分析都是前提性的：簇集、保守性、组织特异性与疾病谱宽度都要在这 236 个基因上比较，若其中三成是噪声，其余四项分析的效应量都会被稀释。

### P < 0.05 是唯一门槛，既无 FDR 也无倍数变化

Methods 写 "Using Wilcoxon's test (P < 0.05), sex-biased miRNAs are identified"，Results 更直接："we took 0.05 as the P value threshold and did not consider fold change"。这是一个需要在数量级上核算的选择：Table 1 中单个数据集的 miRNA 数目最高到 1653，若按 α = 0.05 做单次检验，仅凭随机波动就期望得到约 83 个"显著"结果；八个数据集合并、再去掉方向冲突者之后仍留下 236 个，其中相当比例可能是抽样噪声。当代价极低的检验被用于上千个特征时，未校正的 P 值实际上不构成筛选。作者没有给出任何 FDR、q 值或置换检验的零分布，也没有报告阳性结果的效应量分布。换算成比例更直观：236 个候选占分析总 miRNA 的 14.0%，而在纯噪声下按 α = 0.05 也只能期望约 5% 的假阳性，两者之间的差距需要作者用 FDR 或置换分布来解释，而不是用"保留足够 miRNA 供后续分析"这一实用性理由。

### 跨数据集"合并"的规则只在方向冲突时生效

Methods 写 "The final list of sex-biased miRNAs was obtained by merging the results from each dataset and excluding the miRNAs showing conflicting bias directions across different tissues"，Results 举例 "hsa-miR-553 exhibits female bias in brain but male bias in peripheral blood"。问题在于，剔除方向冲突项恰恰等于剔除最可能由噪声产生的部分：一个 miRNA 若在一个数据集中偶然显著、在另一个数据集中偶然反向显著，它就会被删掉；而一个只在单个小样本数据集中偶然显著的 miRNA，则会被保留。这种单向剔除会在合并结果里系统性放大一致性。文中也没有规定"至少在几个数据集中显著"才算数，Fig. 1B 的 14.0% 因此缺少可复算的定义，读者无法重建这 236 个基因的清单。更合理的合并方式是要求"在两个以上独立数据集同向显著"，或对每个 miRNA 做跨数据集的合并 P 值（如 Fisher 法或 Stouffer 法）；本文选择了最宽松的一种，然后把不一致的样本剔除掉。

### 染色体距离的两两比较把同一基因重复计数

Results 写 "the median intra-chromosomal distance between two MmiR genes is significantly smaller than that for FmiR genes (median distance 1.09E+7 bp vs. 3.67E+7 bp, Wilcoxon's test P = 4.71E−7) or NmiR genes (median distance 1.09E+7 bp vs. 3.46E+7 bp, Wilcoxon's test P = 3.43E−55)"。这里的观测单位是"基因对"，而每一对都由两个基因组成，同一个基因会与同组的其他基因构成数十乃至上百对；这些对之间高度不独立。把全部基因对当作独立样本做秩和检验，P 值会被压到极端小，3.43E−55 这种量级正是伪重复的典型产物。要检验簇集性，应使用最近邻距离、Ripley 的 K 函数或按染色体分层并做置换检验，而不是对两两距离做秩和。作者在 Methods 里写 "We next calculated the intra-group distance of any miRNA gene pair on the same chromosome"，"any pair" 一词本身就说明了重复计数的来源。若按基因计而非按对计，MmiR 组只有数十个观测，检验效能会大幅下降。

### 染色体分布的"非随机"结论没有正式检验

Results 的论据是 "For 19 out of 23 chromosomes, the proportion of MmiR genes to the total number of miRNA genes on the same chromosome is higher than that of the FmiR genes"，以及"某些染色体上 MmiR 比例高出四倍"。两处都是描述性计数：没有二项检验、没有超几何检验、没有按染色体上 miRNA 基因总数做期望校正，也没有考虑染色体长度与基因密度。作者自己提供了一个替代解释——"MmiR genes outnumber FmiR genes in total so that the proportion of MmiR genes would be randomly expected to be higher"——却没有用统计方法排除它，而是以"四倍差异不能简单解释"作结。要在描述性比例上主张非随机分布，最低限度是给出零模型与 P 值。Fig. 2A 的柱状图也没有误差棒或置信区间，读者只能看到 19 根高于 1 的柱子，无法判断这些高度是否超出随机波动。

### 两个贴线的 P 值与一次未校正的多重比较

关键比较中，组织特异性是 "Wilcoxon's test P = 0.050"，疾病谱宽度是 "median: 0.013 vs. 0.012, Wilcoxon's test P = 0.049"，保守性一项是 "FmiR families are present in more species than MmiR families (Wilcoxon's test P = 0.050)"。三个核心结论全部由恰好落在 0.05 边界上的 P 值支撑。全文至少有二十处显著性检验，没有任何多重比较校正；若按 Bonferroni 把阈值降到 0.0025，这三项全部不成立。0.013 与 0.012 的疾病谱宽度差异本身也小到缺乏实际意义，作者却据此写 "DSW of FmiR genes is significantly higher"。更值得注意的是，Fig. 4A 与 Fig. 4D 的箱线图中位数差异极小，而箱体高度与离群点数量都很大，视觉上几乎重叠；在这种分布下，秩和检验的显著性更多反映样本量而非分布位置。

### 实验验证只覆盖了预测方向的一半

Methods 写 "Blood samples from 9 healthy males and 9 healthy females were obtained"，Fig. 1D 图注写 "N = 8–10"，两处样本量不一致，且未说明是否有样本被剔除。验证对象是 "hsa-miR-296-5p, hsa-miR-548m, and hsa-miR-1262, all of which show biased expression between women and men and defined as FmiRs"，三个全部是女性偏向，没有一个男性偏向的 miRNA 被验证。三个阳性结果对 236 个候选的整体错误率几乎没有约束力；要验证一套筛选流程，至少应随机抽取若干候选（含阴性对照）并报告全部结果，而不是只报告与预测一致的三例。此外，三个候选的效应量在 Fig. 1D 中也没有给出（只标 "*"），读者无法判断女性偏向是两倍还是两成。三个候选全部来自同一组织（全血），因此这组验证也无法说明组织间的一致性。

### 无法核实（需补充材料）

每个数据集的男性与女性样本数；合并规则与"至少几个数据集显著"的判定标准；FDR 或置换检验的零分布；基因对检验的替代方案与分层结果；染色体富集的零模型与 P 值；组织特异性指数的覆盖比例（345 个 miRNA 中有多少属于 236 个候选）；RT-PCR 的实际样本数与剔除情况；男性偏向 miRNA 的验证结果——正文与所附表格均未提供，本批判无法核实。

DeepSeek
