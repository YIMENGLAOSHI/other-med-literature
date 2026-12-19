# SMC3 在胶质瘤中高表达并与较好预后及 B 细胞相关免疫特征相关（*Technology in Cancer Research & Treatment*，2026）
证据基础：全文（*Technology in Cancer Research & Treatment*，2026；DOI: 10.1177/15330338261454517，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 方法段列的反卷积算法与图注写的不是同一组

`## Immune Microenvironment Analysis` 写「the TIMER2.0 online platform ... was used to assess correlations between SMC3 expression and immune cell infiltration, incorporating multiple algorithms, including TIMER, EPIC, and MCPCOUNTER」。而 Figure 6 的图注是：「(A) SMC3 expression is significantly positively correlated with B cell infiltration (EPIC). (B) SMC3 expression is significantly positively correlated with plasma cell infiltration (XCELL). (C–D) SMC3 expression is significantly positively correlated with B cell infiltration (QUANTISEQ)」。

方法段列的是 TIMER、EPIC、MCPCOUNTER 三种，图注用的是 EPIC、XCELL、QUANTISEQ 三种。两组只有 EPIC 重合，TIMER 与 MCPCOUNTER 在结果中一次都没有出现，XCELL 与 QUANTISEQ 在方法中一次都没有提到。结果段的表述是「with results stable across multiple algorithms」，但读者无法知道这句话覆盖的是方法段声明的三个算法、图注展示的三个算法，还是两者相加的六个。

这类不一致在纯生信论文里影响不小：不同反卷积算法对同一份 bulk 数据的估计可以相差数倍，B 细胞与浆细胞的 R 值在 EPIC、XCELL、QUANTISEQ 之间并不等价。文章只给出「Spearman R > 0.25」与「R = 0.358」两个数，没有分算法列出，也没有说明哪一张图对应哪一次分析。

### 声明遵循 REMARK，但 REMARK 最看重的几项都不在正文

`## Data Acquisition and Expression Analysis` 的末句是「The reporting of this study conforms to REMARK guidelines」。REMARK 是为肿瘤标志物预后研究设计的报告清单，核心要求包括：标志物的检测方法与判读标准、切点（cutoff）的选择依据、全部候选标志物的清单（避免选择性报告）、多因素模型的完整结果（每个协变量的 HR 与 CI）、以及报告研究是否预设。

对照本文：检测方法写得较好（抗体货号 bs-5735R、稀释比 1:200、Allred 的 PS 与 IS 定义、两位病理医师独立评分、全片扫描仪型号）；切点缺失；候选标志物只有 SMC3 一个（这一点没有问题，但需要明确声明是单标志物研究）；多因素模型的结果被放进 Supplementary Figure 1，正文只有一句「did not retain independent prognostic significance」，五个协变量的 HR 一个都没有。

声明遵守一份清单，却在正文里缺少该清单要求的关键表格，这在报告规范上属于「声明与执行不一致」。更实际的做法是把多因素模型的完整结果放回正文（即使不显著），因为「不显著」本身是本文最重要的结果之一。

### 补充材料与数据可得性只有形式，没有内容

`## Supplemental Material` 一节只有一句「Supplemental material for this article is available online.」，没有列出文件清单、没有说明包含哪些图与表。正文两处依赖补充材料：多因素 Cox 的结果（Supplementary Figure 1）与 CGGA-301 的临床相关性验证（Supplementary Figure 2）。这两处在 PMC 正文中不可得，而它们承载的恰是「独立预后价值」与「结论可重复性」两项判断。

`## Data Availability Statement` 写「The datasets are available from the corresponding author on reasonable request.*」，句末有一个星号，全文没有任何一处给出对应的脚注。公共数据（TCGA、CGGA、GEO）本身是可获取的，真正需要说明的是本文的处理代码与 44 例 IHC 的评分数据，这两项都没有提及。对一篇以「多队列整合」为核心方法的论文，分析脚本的可获得性直接决定了结果能否复现。

### 结果小节的层级与顺序错位，基线表被放在表达结论之下

`## Results` 之下第一个三级标题是 `## SMC3 Is Highly Expressed in Gliomas`，紧接着的第二个三级标题却是 `## Baseline Characteristics of Datasets`，表 1 与整段人群特征都挂在这个「表达」小标题之下。读者按标题读，会以为表 1 是表达分析的一部分，实际它是全文唯一的人群基线表（325 例、301 例与 44 例的性别、年龄、放化疗、分级、IDH、1p/19q、MGMT 分布）。

同一节的标题层级还有一处：「`## Expression of SMC3 in Glioma.(A) CGGA-325 dataset...`」这一行是图注，却被排成了与三级标题同级的位置（其前后各有一个 `## ` 开头的图注行，Figure 2、3、4、5、6、7、8 的图注同样如此）。在 HTML 抽取的文本里，图注与节标题无法区分，读者需要靠内容判断哪一行是标题、哪一行是图注。这可能是抽取造成的，但它使「哪一段属于哪一节」在文本层面不可判定。

### 表 1 的多数百分比可以核对，一处舍入与一处结构性缺口值得单列

表 1 的三列基本可以逐项验算：CGGA-325 的性别 203+122=325，年龄 150+175=325，放疗 244+66+15=325，化疗 193+111+21=325，分级 103+79+139+4=325，1p/19q 67+250+8=325，MGMT 157+149+19=325；CGGA-301 的各项同样等于 301；验证队列各项均等于 44。这说明该表是按病例逐个统计的。

一处小错：CGGA-325 的 IDH 突变写作「175(53.9)」，而 175/325 = 53.8%；同表其余各项的百分比都与分母相符（如 149/325 = 45.8%、67/325 = 20.6%），只有这一处进位方式不同。

一处结构性缺口更重要：CGGA-301 的 1p/19q 共缺失一栏是「16(5.3) / 76(25.3) / 209(69.4)」，即 69.4% 的病例缺失该变量，可分析的只有 92 例。正文在 `## Correlation of SMC3 Expression With Clinical Characteristics` 里写「These associations with age, IDH mutation, and tumor grade were further validated in the CGGA-301 cohort (all P < 0.05)」，刻意只提年龄、IDH 与分级三项，没有提 1p/19q 与 MGMT；读者若不看表 1，不会知道这两个变量在该队列里几乎不可用。这个取舍本身是合理的，但应当在正文里说明，而不是留给读者从表格里发现。

### 术语、缩写与符号的书写不统一

可逐条列举：「1p/19q」在正文与图注中交替写作「1p19q」与「1P19q」（Figure 3 的图注写「(B) Non-1P19q deletion subgroup」，Figure 4 的图注写「(A) Correlation analysis between 1P19q deletion status and SMC3 expression」）；「Cor > 0.5」中的 Cor 既没有定义是 Pearson 还是 Spearman，也没有给出对应的 P 值阈值；显著性写成「P < 0.0001」「P < 0.001」「P < 0.01」「P < 0.05」四种粒度，同一小节内交替出现，同一个比较在不同段落使用不同粒度（正文 `## SMC3 Is Highly Expressed in Gliomas` 的 TCGA 比较写「P < 0.05」，而 CGGA 与 GEO 的比较写「P < 0.0001」）。

「GBM」与「glioblastoma」在摘要与正文中混用，摘要首句写「higher expression in lower-grade gliomas (LGG) than glioblastoma (GBM)」，正文写「GBM samples showing significantly lower SMC3 levels than LGG samples」，缩写首次出现时已给出全称，这一点做得规范；但表 1 的列名「CGGA-mRNAseq_325 (proportion %)」与「CGGA-mRNA-array_301 (proportion %)」使用了两种不同的连接符，读者需要判断这是两个平台名称还是两个数据集编号。

`## Introduction` 与 `## Discussion` 中有多处句子以「tissues ;」「patients .」结尾，空格之后直接跟标点，没有任何编号或作者年份。这提示原文使用的是数字上标引用，而在本次抽取中引用标记全部丢失。相应地，参考文献列表在文本中只剩标题（例如「The cohesin SMC3 is a target the for beta-catenin/TCF4 transactivation pathway」，标题本身含一处语序错误），没有作者、期刊与年份。因此本文的文献支撑在文本层面不可核查，这一点在「无法核实」中单列。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，没有页码也没有期刊页眉页脚，因此无法从版式判断这是出版方定稿还是接收后尚未排版的稿件。正文没有交代期刊采用何种同行评审类型（开放评审、单盲或双盲），也没有致谢审稿人的段落，评审方式无法核实。全文未见预印本标识，未见勘误、更正或版本更新的说明；`## Supplemental Material` 只写「available online」，未给出获取路径或版本号。数据可得性声明写「on reasonable request」并带一个没有对应脚注的星号，无法据此判断共享范围。上述各项均无法核实。

DeepSeek
