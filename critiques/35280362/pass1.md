# 非小细胞肺癌患者的基因组图谱与预后（*Annals of Translational Medicine*，2022）
证据基础：**非全文批判（仅摘要+元数据）**（DOI: 10.21037/atm-22-412）

## 第一遍：研究方法与统计

### 一个 P=0.13 的结果被写成了"相关"

结果段写 "the presence of TP53-MUT was associated with shorter OS in patients with LUAD (49 vs. 54 months, respectively; P=0.13)"。按常规判据，0.13 不构成统计学显著，而这句与紧接其后的 "significantly longer OS in those with LUSC (62 vs. 29 months, respectively; P=0.015)" 并列排布，读者很容易把两句读成同一强度。摘要内部把不显著的结果用 associated 表述、把显著的结果用 significantly 表述，这一对措辞的落差本应是结论的一部分，却被排版抹平了。若这是笔误，只需把一个词改掉；若不是笔误，则意味着作者在有意识地保留一个未达显著的方向性发现，那么必须同时给出置信区间，让读者看到不确定性有多大。

### 一段之内换了分析人群

DFS 的结论限定得很清楚："In patients with stage I-III NSCLC who had undergone surgery, there was no significant difference in DFS ... irrespective of histology or mutation type"。紧接着的 OS 比较却只写 "in patients with LUAD" 与 "in those with LUSC"，没有说明是全部病例还是同一手术亚组，也没有给该亚组的例数与事件数。若 OS 用的是全队列而 DFS 用的是手术亚组，两个终点的分母不同，把它们放在同一段里对照就会误导；若两者分母相同，则应写明。摘要给出的两个比例（264/566 与 401/487）合计为 1053 例，但从未说明其中有随访、可进入生存分析的是多少例——这一差额在中位生存的计算里会直接改变结果。

### 十余次比较，没有一次校正

摘要报告的检验至少包括：两个组织学的突变率、两组共突变格局、两个组织学的 TMB 关联、DFS（按组织学与突变类型分层）、以及两个组织学的 OS。以十次为基数做 Bonferroni 校正，阈值约为 0.005，LUSC 的 0.015 将不再显著；若按错误发现率校正，也需要报告校正后的值。摘要未提任何多重性处理，也未声明哪一项是预设的主要分析。

### 共突变只给了"看起来互斥"，突变类型又无定义

"KRAS mutations and TP53-MUTs appear to be mutually exclusive" 用了 appear to be 这一模糊限定，却没有给出检验方法与统计量：互斥性通常以 Fisher 精确检验或共现比值比来量化，并报告预期共现数与实际观测数。同样，"The most frequently co-mutated genes ... included EGFR and ALK" 中的 co-mutated 若指显著共现，需要 P 值与 OR；若只是"同时出现的常见突变"，则用词应改为 coexist，两种含义在肿瘤基因组学里差别很大。与此并列的另一处缺口是分层定义：DFS 的结论写 "irrespective of histology or mutation type"，说明作者按突变类型做过分层，但摘要从未说明类型如何划分——错义、无义、移码，还是按 DNA 结合域热点与非热点，或按致病性注释。热点与非热点突变在功能获得上的差异是 TP53 研究的核心区分，缺少这一定义，"irrespective of mutation type" 无法被复核。

### TMB 的检测口径与切点都缺席

摘要只说 "A higher TMB was significantly associated with TP53-MUTs in patients with LUAD but not in those with LUSC"，未给 TMB 的计算平台（全外显子还是靶向 panel）、panel 覆盖长度、单位（每兆碱基突变数）、以及"higher"是按连续变量还是按分位数分组。不同 panel 的 TMB 不可直接比较，这一条对结论的可迁移性影响很大。更实际的问题是，腺癌与鳞癌若来自同一批测序数据，其 TMB 的可比性还取决于两组织学的纯度与测序深度；若分别调用，则需要说明两套流程是否一致。摘要对这些一笔未提，"higher TMB"因此只是一个方向词。

### 生存分析的方法层面几乎全部留白

摘要给出四个中位生存月数与两个 P 值，却没有说明检验方法（log-rank、Wilcoxon 还是 Cox 的 Wald 检验）、没有说明中位生存的置信区间、也没有给出随访中位数与删失比例。中位生存是一个对随访长度敏感的量：若某组的随访尚未成熟，中位数会偏高，两组之间的差距也会被压缩或放大。在鳞癌野生型仅约 86 例的情况下，29 个月这一数字的稳定性尤其值得怀疑，而摘要未提供任何可以评估稳定性的量。

### 无法核实（需补充材料）

- 总样本量、各亚组例数与事件数；
- OS 分析所用的人群是否与 DFS 的手术亚组一致；
- 多重比较的校正方法与预设的主要终点；
- 共突变与互斥性的检验方法与统计量；
- 突变类型的划分标准与注释数据库；
- TMB 的检测平台、覆盖长度、单位与切点；
- 是否校正分期、年龄、性别、吸烟与辅助治疗；
- TCGA 数据版本、下载日期与纳入排除流程；
- 生存分析的检验方法（log-rank 或 Cox）。

DeepSeek
