# 人类性别偏向性 microRNA 的鉴定与分析（*Genomics, Proteomics & Bioinformatics*，2018）
证据基础：全文（*Genomics, Proteomics & Bioinformatics*，2018；DOI: 10.1016/j.gpb.2018.03.004）

## 第二遍：证据强度与结论边界

### 同一套四项特征在 TCGA 数据里方向全部反转

正文的四项核心结论是：MmiR 更簇集、MmiR 进化更快、MmiR 组织特异性更高、FmiR 疾病谱更宽。换到 TCGA 的癌旁组织后，作者自己的数字给出的是相反方向——"FmiR genes are more clustered on chromosomes than MmiR genes (median distance 8.20E+6 bp vs. 3.03E+7 bp)"、"MmiRs' families are found to be present in more species than FmiR families (median: 32 vs. 18)"、"the tissue specificity of NmiRs is significantly higher than that of FmiRs (median: 0.94 vs. 0.79)"、"MmiR genes also show significantly higher DSW than FmiR genes (median: 0.057 vs. 0.029)"。四项、四项反转。作者把这整段放在 Supplementary 段落里，用 "noticeable distinctions" 与"背景依赖"来解释，而没有承认这正是原结论不稳健的直接证据。更值得注意的是，两个数据集的分析在同一套流程下得出相反方向，说明四项特征中至少有三项对样本来源极为敏感；在一个需要"跨组织普适性"的命题里，这种敏感性本身就是核心发现，应当放在正文而非补充材料里讨论。

### 疾病谱宽度的差异小到无法承担结论重量

DSW 的定义是"某个 miRNA 关联的疾病数除以任一 miRNA 关联的疾病总数"，作者用 "578 miRNA genes, 383 diseases, and 10,381 miRNA gene–disease associations" 重算（Table S4）。在这一尺度下，0.013 与 0.012 的差异约相当于 383 个疾病中的 0.4 个疾病；换言之，两组的差异可能只是某个 miRNA 多关联了一条记录。摘要却据此写下"MmiR 疾病谱更窄、FmiR 疾病谱更宽"这一整条结论。效应量与 P 值在这里严重脱节：样本量足够时，任何微小差异都能达到显著，而显著不等于有意义。作者没有报告 Cliff's delta、AUC 或其他秩效应量。一个可以自查的办法是把 DSW 的差异换算成"关联疾病数的差异"：以 383 个疾病为分母，0.001 的 DSW 差值对应不到半个疾病，这种量级的差异即使统计显著，也不宜写进摘要。

### 由表达水平推出"癌种谱更宽"，中间少一步

原文的推理是："the expression level of FmiR genes is significantly higher than that of MmiR and NmiR genes for most tissues, in line with the extensive associations between FmiRs and cancers"，随后写 "these results indicate that FmiR genes are associated with wider spectrum of cancer types"。前半句说的是表达量高低，后半句说的是关联癌种的广度，两者是不同的量。同一段里作者其实已经测过癌种特异性（"MmiR genes and FmiR genes show comparable cancer type specificity (median: 0.30 vs. 0.29, Wilcoxon's test P = 0.83)"），这个阴性结果恰恰不支持"谱更宽"，却没有被纳入结论句。若要主张"癌种谱更宽"，应直接统计每个 miRNA 在 HMDD 中关联的癌种数目，或比较两组在 TCGA 十二个癌种中的显著性别偏向比例；这两项数据本文都有，只是没有这样分析。这一处推理跳跃在摘要里被压缩成一句结论，读者若不回到正文，几乎不会注意到中间缺了一环。

### TF 调控分析用的是细胞系的 ChIP 数据，不是组织

Methods 写 "we obtained transcription factor (TF) binding sites in each tissue from ChIP-Atlas"，但 ChIP-Atlas 收录的是各实验室在细胞系或特定组织上做的 ChIP-seq，其"组织"标签取决于实验材料，而非取样组织的真实生理状态；一个在 HepG2 中测得的 TF 结合位点，被当作"肝组织"的调控证据，中间隔着细胞系与组织、体外与体内的差异。表述上也有问题："each sex-biased miRNA gene has 15.7 TF binding sites in vicinity, which is significantly higher than that of a non-biased miRNA gene (9.1 ...; P = 1.47E−19, OR = 1.73, Fisher's exact test)"——比较的是两个均值，报告的却是 Fisher 精确检验的比值比，读者无法知道这个 OR 对应的是哪张 2×2 表。此外，"preferentially regulating"的判定标准是"至少 5 个结合位点"，这个阈值同样是任意的：换成 3 个或 10 个，33 与 56 这两个 TF 数目都会改变。阈值敏感性分析在这里是必需的，因为它直接决定"哪些 TF 参与性别偏向调控"这一清单的成员。

### 功能富集没有多重校正，条目叙事却写得很确定

功能分析用 TAM，疾病分析用 DAVID，两者都只设 P < 0.05 的阈值；一个 miRNA 基因集在数百个 GO 条目上做富集，若不控制 FDR，排在前列的条目很容易是假阳性。作者据此写 "MmiR genes tend to be enriched for terms like histone modification, circadian rhythm, and cell reprogramming"，并立即用雄激素与组蛋白修饰酶的文献为这一条目提供生物学背书。这种"先取显著条目、再找文献解释"的写法会让读者把一条未经校正的富集结果读成机制线索。文中也没有给出背景基因集、miRNA 靶基因的预测数据库与打分阈值，富集的输入端本身不透明。值得注意的是，"组蛋白修饰"与"昼夜节律"这两个条目最容易被写成故事，也最容易被读者记住；在缺少 FDR 的情况下，它们与其余数十个同样 P < 0.05 的条目在证据地位上没有区别。

### 结论的转化口径超过了数据的层级

摘要写 "could serve as a starting point for gender-stratified personalized medicine"，正文写 "provide new insights into the biological differences between females and males and facilitate the exploration of sex-biased disease susceptibility and therapy"。实际证据是八个公共数据集的二次分析与三个 miRNA 的 RT-PCR 验证，没有一个与临床结局、药物反应或疾病易感性直接相连的测量。LINCS 或药物基因组学层面的验证在本文中完全没有出现，"precision medicine"这一表述因此只是研究方向的修辞。值得肯定的是，讨论的局限段写得比多数同类论文诚实，作者明确列出样本量有限、性别比例失衡、年龄与种族信息缺失、无法校正混杂等四条。这种自我限定在计算生物学论文里并不常见，值得记一分；但它也反过来说明，正文前几节那些确定性较强的表述需要按同一标准下调。

### 无法核实（需补充材料）

TCGA 各癌种的男女样本数与癌旁组织取材标准；DSW 的效应量与置信区间；癌种特异性的图 S2 具体数值；ChIP-Atlas 数据的细胞系来源与组织映射规则；TF 结合位点比较所用的 2×2 表；TAM 与 DAVID 的背景基因集、靶基因预测方法与 FDR；任何与临床结局或药物反应的关联分析——正文与所附表格均未提供，本批判无法核实。

DeepSeek
