# 全外显子组关联研究揭示遗传变异对鼻咽癌肿瘤微环境组分的影响（*The Journal of Clinical Investigation*，2025）
证据基础：全文（*The Journal of Clinical Investigation*，2025；DOI: 10.1172/jci182768，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 把 λ = 0.89 当作「保守」的证据，是对膨胀因子的反向解读

「Single-variant–based association test」一节写：「Top 5 PCs were chosen as this already secured a quite conservative EWAS, with the genomic inflation factor (λ) of 1.07 for the comparison between ALLNPC and control and 0.89 for the comparison between FHNPC and control」。

基因组膨胀因子小于 1 意味着观测到的检验统计量分布比零假设下更窄，也就是结果偏于保守甚至「deflated」。它可能来自过度校正（主成分过多、样本结构被削平），也可能来自样本量不足导致的统计量离散度偏低——家族性病例只有 409 例，恰恰符合后一种情形。作者把 0.89 列为「quite conservative」的正面证据，等于把一个提示检验效能不足的信号当成了质量控制合格证。合理的做法是报告该亚组的效能计算，或在 λ < 1 时说明其来源；直接把它写成优点，会让读者误以为 FHNPC 组的 EWAS 比 ALLNPC 组更可靠，而实际结论恰好相反——FHNPC 组的 OR 更大（1.575 对 1.242），一部分原因很可能就是这一组的小样本波动。

### 多重检验的分母在两处不一致，基因水平检验还漏算了一层搜索

结果节写「PBonferroni_threshold < 3.2 × 10–7, ntested_variant = 157,009」，方法节写「Bonferroni’s method was applied in multiple testing correction (n = 157,024) with a significance threshold P value of 3.2 × 10–7」。两处相差 15 个检验。数字本身很小，不影响 3.2 × 10⁻⁷ 这一阈值（157,009 与 157,024 对应的阈值分别为 3.185 × 10⁻⁷ 与 3.184 × 10⁻⁷），但它说明文稿在定稿时没有把检验数对齐，读者无法确认最终用的是哪一个。

更实质的问题在基因水平检验。「SNV-set–based association analysis 1: gene-based test」一节明确写：「For each gene tested using each SNV type for each phenotype, the result from the algorithm with the most significant P value was kept.」每个基因有两种 SNV 类型（全部 SNV、仅编码影响 SNV）× 四种算法（SKAT、Burden 及其包含常见变异的版本），共八次检验，取最小 p 值后再对 22,228 个基因做 Bonferroni（阈值 2.3 × 10⁻⁶）。取最小值这一步本身就把零分布往下推了：八次独立检验的最小 p 值，其一型错误率约为单次的八倍。若要做严格的 Bonferroni，分母应当是 22,228 × 8 而不是 22,228。RPL14 的基因水平 p 值恰好压在阈值附近（Table 2 报告的显著性水平为 2.3 × 10⁻⁶），这一层漏算足以改变它是否「超过严格阈值」的判断。

### 遗传力分解的数字与引言给出的区间几乎正面相撞

「Genetic contributions of common and rare variants to NPC susceptibility」一节报告：「15.2% of NPC susceptibility (with a standard error of 3.6%) could be attributed to genetic effects from all WES-derived SNVs, including 4.4% linked to variants in the HLA region and 10.8% linked to those in the non-HLA regions. Notably, rare variants (MAF < 0.01) accounted for a substantial proportion (82.4%) of the WES SNV heritability in the non-HLA regions」。

引言的表述是「a substantial portion (>90%) of NPC heritability (approximately 10%–61.3%) remains unexplained」。如果 NPC 的总遗传力下限是 10 %，那么仅 WES 捕获的 SNV 就解释 15.2 %（置信区间约 8 %–22 %），意味着外显子区域几乎吃掉了全部遗传力，常见变异 GWAS 已发现的位点与罕见变异之间没有多少剩余空间。这在数量遗传学上是一个很强的断言，而作者没有讨论它与引言区间的关系，也没有给出 HLA 与非 HLA 两个组分各自的置信区间——4.4 % 与 10.8 % 相加恰为 15.2 %，看起来像是把总估计按比例拆开后再分别报告，而非三次独立估计。

「82.4 % 的非 HLA 遗传力来自罕见变异」这一比例同样需要谨慎对待。GREML-LDMS 在 Exome Chip 或 WES 数据上估计罕见变异遗传力时，对 LD 分层与等位基因频率分层的划分高度敏感，且 WES 只覆盖外显子，捕获区间之外的调控变异全部缺席。作者在方法节只写「Details in SNV groupings are described in Supplemental Note 6」，正文没有给出分层方案与各层的遗传力估计，读者无法判断 82.4 % 是稳健结论还是分层参数的产物。

### 多基因风险评分的提升幅度只有 0.01 到 0.017 个 AUC，且没有做统计检验

「Polygenic risk prediction improved by identified loci and mediated by EBV infection」一节的核心数字是：「the rcPRS demonstrated superior predictive performance, with an AUC ranging from 0.659 to 0.666 in the discovery and replication samples, outperforming the existing GWAS-based PRS (gPRS; AUC = 0.649; Figure 3C)」。

差值在 0.010 到 0.017 之间。文中没有任何一句给出这个差值的置信区间、DeLong 检验的 p 值、或是重分类改善指标（NRI）与判别改善指标（IDI）。在 AUC 已经达到 0.649 的基线上，0.01 的增量在个体风险分层上的实际意义非常有限；若置信区间跨越 0，这一「outperforming」就不成立。更重要的是，rcPRS 的权重来自本研究的发现集，而评估也在发现集（「the subset of 1,382 cases and 912 controls with both GWAS array and WES data available」）与复制集上分别进行，两个数字被合并成「0.659 to 0.666」一个区间报告，掩盖了发现集的乐观偏倚。

「leave-one-out analysis」也不足以支撑归因。留一法只移除单个变异后重算分数，并没有重新拟合权重；而新加入的两个常见变异（HLA-B 的 rs1050462 与 RPL14 的 rs2276868）本身就是在同一批数据里被挑出来的，它们在留一分析中的重要性天然偏高。要证明这两个位点带来了增量，需要在一个独立队列上重新估计权重后再比较。

### 交互作用被写成「中介」，而被当作中介的变量是肿瘤负荷的标志

同一节写：「Interaction analysis further confirmed that the polygenic risk in NPC is significantly mediated by serum EBV status (Pinteraction = 0.03)」。摘要也写「we reveal that the polygenic risk for NPC is mediated by EBV infection status」。

这里有两个层次的问题。其一，作者做的是交互检验（Pinteraction），结论却是中介（mediated）。交互回答的是「遗传风险在不同 EBV 状态下的效应是否不同」，中介回答的是「遗传风险是否通过 EBV 状态影响疾病」。两者需要不同的模型与不同的因果假设，交互显著既不是中介的必要条件，也不是充分条件。

其二，即便只看交互，被用作分层变量的 EBV VCA-IgA 也不是一个中性的暴露标志。它是鼻咽癌的筛查与诊断标志物，其滴度随肿瘤负荷上升；在病例中检测到 IgA-VCA 阳性，很大程度上是疾病的结果而非原因。用这样一个反向因果风险极高的变量去说明「多基因风险由 EBV 状态中介」，在因果方向上站不住。真正需要的是前瞻性队列中「先测 EBV、后发癌」的设计，而本文用的是横断面的病例对照。

### 单细胞 eQTL 把细胞当独立样本，病人只有 35 例

「rs2276868 regulates RPL14 expression through the NKRF transcription factor」一节写：「An scRNA-Seq–based expression quantitative trait loci (eQTL) analysis of 15,623 malignant epithelial cells from 35 NPC patients revealed that the CC or CT genotype of rs2276868 was significantly associated with higher RPL14 expression compared with the TT genotype」。

15,623 个细胞来自 35 位患者，平均每人约 446 个细胞。以细胞为单位做基因型—表达回归，等于把同一位患者的上百个细胞当作独立观测，患者间的差异被缩小、自由度被放大。在 MAF = 0.36 的情况下，35 位患者中 TT 基因型大约只有 4 到 5 人，这 4 到 5 人的细胞数足以让 p 值极小，而实际的信息量只相当于 35 个样本。规范做法是按患者聚合（取中位数或伪批量）后再比较，或用混合效应模型把患者作为随机截距。文中没有说明用了哪一种。

### 功能实验的因果链每一环都少一个对照

「RPL14 suppresses EBV activities and tumorigenesis in NPC」一节用了敲低与过表达两条线：敲低增加 EBV 感染与裂解基因表达，过表达则相反；过表达抑制增殖、迁移与移植瘤生长。这些方向一致，但三处对照缺失使因果强度受限：只有一条 siRNA（序列在 Supplemental Table 20），没有第二条独立序列，也没有在敲低背景下回补 RPL14 的 rescue；EBV 感染的读出是「flow cytometry analysis of GFP-positive cells」，测的是报告病毒进入并表达 GFP 的细胞比例，与「EBV 生命周期」之间还隔着潜伏/裂解切换这一层，文中却用后者来描述前者；移植瘤实验在方法节只写「5 × 106 CNE2-EBV cells」，没有给出每组小鼠数、随机化方式与伦理批件编号。

### 无法核实（需补充材料）

FHNPC 亚组的效能计算；157,009 与 157,024 两个检验数的取舍；基因水平检验是否对八次算法搜索做了校正；GREML-LDMS 的 LD 与 MAF 分层方案及各层遗传力估计；4.4 % 与 10.8 % 各自的置信区间；rcPRS 与 gPRS 的 DeLong 检验、NRI/IDI 与校准曲线；rcPRS 权重的估计样本与评估样本是否重叠；Pinteraction = 0.03 所对应的交互模型与协变量；eQTL 是否按患者聚合；RPL14 第二条 siRNA 与回补实验；每组小鼠数与 IACUC 批号；生存分析是否校正治疗与分期。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
