# 甲病毒 M1 经非结构蛋白 NSP2 破坏骨肉瘤中超级增强子驱动的致癌转录（*Nature Communications*，2026）
证据基础：全文（*Nature Communications*，2026；DOI: 10.1038/s41467-026-75013-9，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 全文没有统计方法节，检验只散落在图注里

Methods 从 "Cell culture and viruses" 到 "Patients and clinical database"、再到各项实验方法，没有任何一节叫统计方法；Nature Communications 常规的 "Statistics and reproducibility" 一节在本文中不存在。读者能看到的检验信息全部散在各图图注的后半句，例如 Fig. 1 的 "These data were analyzed by two-way ANOVA (b), one-way ANOVA (c), and two-tailed unpaired Student's t test (d,f)"，Fig. 5 的 "two-tailed Pearson correlation test (b,j), two-tailed unpaired Student's t test"，Fig. 3 的 "one-way ANOVA (a), two-tailed unpaired Student's t test (b,d) and two-tailed Pearson correlation test (e)"。

这种写法有三个实际后果。第一，无法知道每个检验是否做过正态性与方差齐性检查，而在 n = 3 的样本上这两个前提基本无法评估。第二，无法知道多次比较是否校正——本文有十余个细胞系、数十个 western 定量、上百个基因的表达比较，图注里没有任何一处提到多重比较校正。第三，无法知道"独立实验"的次数，因为图注同时使用 "n = 3 biologically independent samples"、"three independent experiments"、"at least three independent exp…" 三种说法（Fig. 6 图注原文为 "All experimental data (b–j) were verified in at least three independent exp"），三者不一定是同一个量。

### "n = 2 个实验批次、每批三个生物学样本"这种分母无法支撑结论

Fig. 1e 的图注写 "n = 2 independent experimental batches for each condition, each batch including three biologically independent samples"。这一句是全文最关键的敏感性数据的分母——它比较的是八株经典骨肉瘤细胞系加三株原代细胞系对 M1 的敏感性。

两个批次、每批三个孔，合起来六个数值。同一批次内的三个孔共享同一批病毒、同一次稀释、同一块板、同一批胎牛血清，它们之间不独立；真正独立的单位是"批次"，而批次只有两个。用两个批次做统计，无论用 t 检验还是方差分析，分母都小到无法给出稳定的 P 值。正确做法是以批次为 n（≥3）、在批次层面比较，或把每个细胞系当作一个观测、在细胞系层面报告剂量-反应曲线与 EC50。

同一张图的 Fig. 1f 把这个问题放大：它比较 11 株骨肉瘤细胞系（n = 11）与 70 株非骨肉瘤细胞系（n = 70）在 MOI 10 下的存活率，用的是 "two-tailed unpaired Student's t test"。这里有两重问题：一是 70 株细胞系的数据来自 "a previously published pan-cancer dataset"（Supplementary Table 1），与本文 11 株不是同一批实验、同一批病毒、同一时间测的，跨数据集比较的批次效应没有任何校正；二是 t 检验假设两组独立同分布，而细胞系是"品系"而非个体，把它们当作 81 个独立样本，等于把组织来源、培养条件、传代历史带来的差异全部算进了组内变异。以 70 对 11 的悬殊样本量做 t 检验，即使两组真实分布几乎重合，也容易得到"显著"。

### 生存分析的呈现方式与分层都不规范

Fig. 5f 是 116 例骨肉瘤患者的 Kaplan-Meier 曲线，图注写 "The data are presented as the means ± 95% CI"。生存曲线不是均值，它在每个时间点上给出的是生存概率，其不确定度应画成置信带（Greenwood 法）或在中位生存处给 95% CI；写成 "means ± 95% CI" 说明这张图的误差表达方式是从其他连续变量图复制过来的。

同一图注没有给出三样必要信息：RPB1 高/低的判定阈值（是免疫组化评分的中位数、三分位还是某个预设值）、两组各多少例、以及 log-rank 的 P 值。正文给的只有 "Analysis of osteosarcoma specimens from 116 patients revealed a negative correlation between RPB1 protein level and both overall survival (OS) and lung metastasis-free survival (LMFS)"。没有任何多变量分析——而骨肉瘤的预后与转移状态、坏死率、手术切缘、年龄强相关，单变量 KM 无法说明 RPB1 是独立预后因素。

队列本身也限制了结论：Methods 写标本来自 "between August 14, 2003, and May 12, 2010" 的单中心连续病例，随访信息完整。2003 到 2010 年间的治疗范式（新辅助化疗方案、手术方式、影像随访手段）与现在已有差距，而在这样一个历史队列里得到的蛋白标志物阈值，不能直接搬到今天的患者身上。

### 组学分析参数基本缺席

本文有五类计算分析：H3K27ac 与 RPB1 的 ChIP-seq、RNA-seq、TMT 定量蛋白组、IP-MS、以及基于 ROSE 算法的超级增强子鉴定。

Methods 里没有任何一节描述这些分析的流程：没有比对工具与基因组版本、没有 peak calling 的参数与 FDR、没有 ROSE 的 stitching 距离与背景设置、没有 GSEA 的基因集库与版本、没有差异表达的阈值。图注里能看到的只有零星几句，例如 "KEGG pathway enrichment analysis was performed using a one-sided hypergeometric test"、"GSEA was performed using permutation-based testing"、"P values were calculated by permutation testing"。

这些短语都不构成可复算的方法。单侧超几何检验做 KEGG 富集需要背景基因集与 FDR 校正；置换检验需要置换次数与是否做多重校正。"permutation-based testing" 这一句出现在 Fig. 4e、Fig. 5d、Fig. 7g 三处，三处都是支撑核心结论的 GSEA，全部没有具体参数。

Fig. 4f 的分母也值得一看："In U2-OS cells, n = 15,805 genes for ALL, n = 15,672 genes for TE, and n = 133 genes for SE. In SJSA-1 cells, n = 14,454 genes for ALL, n = 13,510 genes for TE, and n = 944 genes for SE"，检验用 "one-way ANOVA"。一万五千个基因的表达变化放进单因素方差分析，与前面提到的位点级检验同理：这些基因不独立，P 值由基因数决定。这里真正有信息量的是三组的中位数与分布形状，而不是 ANOVA 的星号。

### 把"性别不作为生物学变量"写成了理由，但这套理由对生存分析不成立

Methods 的 "Patients and clinical database" 一节写 "Sex and gender were not considered as biological variables in the analysis because the study focused on cell-based and molecular mechanisms rather than sex-specific clinical outcomes"。

这句话对细胞实验成立，对 Fig. 5f 的 116 例生存分析不成立。这一节的数据是临床结局：116 例中 "81 males and 35 females"，男女比例 2.3:1 与骨肉瘤的流行病学一致，而性别在骨肉瘤的预后研究中是被反复检验过的变量。在一个单中心历史队列里，如果男性比例在 RPB1 高/低两组之间不均衡，那么 RPB1 与生存的关联就可能部分由性别构成解释。作者既没有报告两组的性别构成，也没有在模型里调整，还在方法里预先声明了不分析性别——这使一个本来可以排除的混杂变成了无法评估的混杂。

同一段还写了一处与主题无关的细节："Sex and gender were determined based on self-report"——不对，原文写的是性别与年龄的分布，没有说自报；但无论如何，对一份病理档案回顾性研究，性别来自病历而非自报，这类表述属于模板句残留。

### 无法核实（需补充材料）

统计方法与重复次数（"n = 2 批次"与"至少三次独立实验"并存）；多重比较校正；Fig. 1f 中 70 株细胞系数据的来源批次与检测时点；Fig. 3e 相关系数的 r 与 P 值；Fig. 5f 的 RPB1 高低阈值、两组例数、log-rank P 值与多变量分析；ROSE、ChIP-seq、RNA-seq、GSEA、蛋白组的全部分析参数；患者队列的性别构成在两组间的分布；动物实验的随机化与盲法（肿瘤体积测量、肺转移结节计数）；病毒剂量的剂量-反应关系。以上在正文与可见方法中均未给出，本批判无法核实。

DeepSeek
