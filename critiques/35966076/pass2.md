# 血浆游离 DNA 的 5-羟甲基胞嘧啶谱反映糖尿病肾病的分子特征（*Frontiers in Endocrinology*，2022）
证据基础：全文（*Frontiers in Endocrinology*，2022;13:910907；DOI: 10.3389/fendo.2022.910907）

## 第二遍：证据强度、偏倚与结论边界

### 血浆 cfDNA 的差异首先可能是"来源构成"的差异

cfDNA 由全身细胞释放，其甲基化/羟甲基化谱反映的是各组织贡献比例，而不是肾脏本身的表观状态。本文的三组在肾功能上差距很大：eGFR 为 Control 未测、DM "98.4 (6.8)"、DKD "53.9 (25.0)"，CysC 为 "0.7 (0.1)" 与 "1.4 (0.6)" mg/L。肾功能下降会改变 cfDNA 的清除与片段分布，也会改变造血与免疫细胞的更新比例；DKD 组同时有 "2.5 (1.6) g/g" 的 UACR 与 "1.7 (0.4) g/d" 的蛋白尿，提示系统性炎症与内皮损伤。在这些条件下，血浆 5hmC 谱的组间差异完全可能来自"谁的 DNA 更多"，而不是"肾脏基因的修饰变了"。全文没有测 cfDNA 浓度、没有做组织来源解卷积（例如用甲基化谱推断细胞构成）、也没有以造血细胞来源的标记做归一化，因此"反映糖尿病肾病分子特征"这一标题层面的判断缺少排除性证据。

### 从"峰落在某基因附近"到"该基因在肾脏表达改变"

Methods 写 "We used the CHIP seeker package to annotate the 5hmC-enriched regions, and genes that were closest to the regions were used for the following analysis"。以"最近基因"赋值是常规做法，但它同时意味着一个峰可能落在两个基因之间、可能落在不表达的基因上，也可能来自另一个组织的细胞。作者随后把这批基因与 GSE30528（肾小球，9 例）与 GSE30529（肾小管，10 例）的差异表达取交集，得到 "A total of 72 overlapping gene markers"，并称之为 "kidney-related DhMGs"。这一步的隐含假设是：血浆 cfDNA 中某基因附近的 5hmC 变化，与肾组织该基因的 mRNA 变化同向。全文没有任何一处直接测量肾组织的 5hmC（如 hMeDIP 或免疫组化），这个假设既未被检验，也未被讨论。

### 整体下降与特定位点升高被并用，方向未交代

Fig. 2B 的结果是 "The total peaks detected per million reads in the DKD cfDNA cohort were signiﬁcantly less than in DM and Control cohorts"，即整体 5hmC 丰度下降；差异分析却同时给出 2366 个升高与 3430 个降低的基因，五个 hub 基因又都是"与 eGFR 负相关"（Fig. 5），而小鼠肾组织中这五个蛋白"remarkably overexpressed"（Fig. 6）。把这几件事串起来，作者写 "Western blot data revealed positive correlations of protein expression levels with the hydroxymethylation levels in plasma cfDNA"，并引文献说 "5hmC may be positively correlated with gene expression"。问题在于：如果整体 5hmC 下降而特定基因位点升高、蛋白也升高，那么"正相关"必须建立在位点层面而非全局层面，而文中既没有给五个基因各自的 5hmC 定量值（只有热图与箱线图），也没有给出 5hmC 与蛋白之间的配对测量——人群与小鼠是两批完全不同的个体。

### 诊断性能的声称没有任何判别指标

摘要的 "showed a good capacity to distinguish between DKD and DM" 与结论的 "might serve as a non-invasive epigenetic tool to distinguish DKD" 是全文的落点，但支撑它们的只有 PCA 图上"a small overlap"（Fig. 4E）与一张聚类热图（Fig. 4F）。没有 ROC、没有 AUC、没有最佳 cut-off、没有灵敏度/特异度、没有阳性/阴性预测值，也没有校准。更根本的是，这两张图用的就是筛选特征时的那 31 例样本，没有任何留出（hold-out）。在这种设计下，即便画出 ROC，AUC 也会被乐观偏倚抬高；作者连这个被抬高的数字都没有给。对一项以"非侵入性标志物"为定位的研究，判读切点的缺席意味着临床上无法使用，而过拟合的缺席意味着读者无法知道这个"能区分"是否只是样本内的假象。

### 炎症解释建立在未测量的变量上

Discussion 写 "we observed markedly increased levels of IL-6 hydroxymethylation in plasma cfDNA from DKD patients"，紧接着是 "Although IL-6 and CRP concentration were not measured in our collected clinical samples, but we believe that inﬂammation plays a role in the development of DKD"。句子本身诚实，但"we believe"之后被用于串联 CRP、微白蛋白尿与肾损伤的三段文献推理，最终落到"anti-inﬂammatory therapies may have renal protection"。蛋白层面的 IL-6、CRP 一次都没测，5hmC 的升高与蛋白升高之间也没有对应数据；这条推理链的起点是一个修饰信号，终点是一个治疗建议，中间没有一项本文数据。

### 药物-基因网络是数据库条目，不是本文发现

"Drug-gene interaction network" 一节写 "we used CTD database to construct drug-gene interaction network. Various drugs for the treatment of DKD could affect the mRNA expression levels of CD44, CTNNB1, MYD88 and VCAM1 (Figure 7). Curcumin can signiﬁcantly reduce the expression levels of these four genes."。CTD 汇总的是已发表文献中的报告，图 7 的箭头表示"文献报道可降低表达"，不是本研究的实验。把它放在 Results 里，且用 "significantly" 描述数据库条目，读者极易误读为本文验证的结果。作者在段末写了 "further experiments are needed"，但位置在结论之后，语气已被前面的肯定句带走。

### 一处"随机抽一个基因看看"被当作可靠性证明

"One individual marker, catenin beta-1(CTNNB1), was randomly selected and tested with a set of randomly selected patients and healthy donors (Figure 3C), which proved the reliability of the identiﬁed gene panels."。Figure 3C 是一张 IGV 截图，展示 CTNNB1 位点的信号强度；这段没有给例数、没有给挑选规则，也没有给定量。以单基因、单个位点的目视快照"prove the reliability"，在方法学上不成立：可靠性的检验需要预先设定的指标、全部样本与统计量。

### 单中心与单一人群，作者自陈的局限漏了最要害的一条

样本来自 "Peking University Third Hospital"，作者单位为新疆医科大学与北京大学第三医院等，三组共 44 例（13/14/17）。Discussion 末段列了三条局限：样本量小、需独立队列、物种差异、缺表观机制。四条里没有"无独立验证与无判别指标"这一条——而这恰是本文结论（"能区分"）最直接的缺口。把所有样本用于发现、又用同一批样本展示"区分"，再以"larger scale, independent cohorts will be necessary"一句带过，等于把验证责任完全推给未来研究，却在当下给出了"可作为非侵入性工具"的结论。

### 无法核实（需补充材料）

cfDNA 浓度与组织来源构成；五个 hub 基因各自的 5hmC 定量值与蛋白定量值；人群 5hmC 与肾组织表达的配对数据；ROC/AUC 或任何判别指标；DM 组是否做过 UACR 筛查；健康对照的肾功能；IL-6/CRP 的实测值；CTD 条目的具体来源文献；"randomly selected" 的抽样规则与样本量——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
