# 全基因组关联研究在中国人群中识别血吸虫病进展的新风险位点（*Frontiers in Cellular and Infection Microbiology*，2022）
证据基础：全文（*Frontiers in Cellular and Infection Microbiology*，2022；DOI: 10.3389/fcimb.2022.871545，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 六个"新位点"里有三个只是提示性水平，却被并列陈述

讨论开头写「We found four novel loci related to liver damage (14q32.2 …, 20q13.31 …, 19q13.33 …, and 15q22.2 …), a locus associated with portal hypertension (3p21.1 [SNP rs2239548]), and a locus associated with ascites grade (10q11.23 [SNP rs1258172])」。按 Table 2，这六个位点的 P 分别是 1.415×10⁻⁸ 与 6.78×10⁻⁸（14q32.2）、6.52×10⁻⁷（20q13.31）、1.72×10⁻⁷（19q13.33）、4.39×10⁻⁷（15q22.2）、6.06×10⁻⁶（3p21.1）、8.79×10⁻⁶（10q11.23）。按作者自己设定的 1×10⁻⁷ 阈值，前四个（严格说是前两个位点加两个"接近"位点）可称全基因组显著，后两个只在提示性水平（1×10⁻⁵ 到 1×10⁻⁷ 之间）。摘要的措辞是「was associated with」与「was related to」，没有给 P 值，读者会以为六个位点处在同一证据等级。标题「New Risk Loci」同样没有区分。对一个以"发现"为卖点的 GWAS，把提示性信号与全基因组显著信号并列，是最容易误导的一处。

### SMR 与 HEIDI 的 LD 参考与 GWAS 人群不匹配

「Summary Mendelian Randomization」写「We conducted the SMR analysis with GTEx.v8 eQTL as the instrumental variables, gene expression as the exposure, and each of the five traits as the outcome」，随后报告了 βSMR、PSMR 与 PHEIDI（例如 ITIH4 的 PHEIDI=0.45）。SMR 的 HEIDI 检验依赖一个与 GWAS 样本 LD 结构匹配的参考基因型；本文的 GWAS 是江西鄱阳湖周边的中国人群（637 人），而 eQTL 与 LD 参考都来自 GTEx v8 的欧洲样本。方法一节没有提到为 SMR 单独使用 EAS 的 LD 参考。在 LD 结构不同的两组人群之间做 HEIDI，会系统性地产生"不能拒绝连锁"或"错误拒绝连锁"的结果，从而直接影响"ITIH4、PMEPA1、MAMSTR 是因果基因"这一结论。同一问题也出现在 FUMA 的基因定位上——方法明确写「All LD information was calculated using the 1000 genome phase III EAS genotype data as a reference」，说明作者知道 LD 参考要匹配人群；但 SMR 一节没有做同样的说明，两处的标准不一致。

### 小鼠的表达方向与人类遗传学的方向相反，却被当作支持证据

这是本文最需要说明而未说明的一处。SMR 给出的效应方向是：PMEPA1 的 βSMR=−0.722，即表达越低、HA 越高（病情越重）；ITIH4 的 βSMR=−2.1863，即表达越低、PVD 异常的风险越高；MAMSTR 的 βSMR=−1.181，方向同样是"表达越低、AST 越高"。而小鼠实验的结果是：这三种基因在重度感染小鼠肝脏中**上调**（Figure 4B、4C、4F），作者把这一结果写成「This result suggested that the six associated genes were involved in the regulation of the schistosomiasis process」，并在讨论中分别以「PMEPA1 is upregulated in the liver of mice with severe schistosomiasis (Figure 4C)」与「our findings in the livers of schistosome-infected mice are consistent with that finding」来支持因果性。人类遗传学指向"低表达者更易出现严重表型"，小鼠模型显示"严重表型时表达更高"，这两个方向在逻辑上是相反的：若低表达导致更重的纤维化，那么在重度感染的肝脏中该基因更可能下调而非上调。要弥合这一矛盾，至少需要区分"遗传决定的基础表达水平"与"疾病状态下的反应性表达"，或说明小鼠取材时点、细胞来源（肝细胞、星状细胞还是浸润免疫细胞）与人类 eQTL 所测组织（全血、成纤维细胞）不同。文中一句也没有涉及。

### 只招募感染者这一设计，会引入碰撞偏倚

作者把"全部样本都来自感染者"作为优点来陈述：「All samples were collected from schistosome-infected patients, which may avoid the type II error (false-negative error)」。对"严重程度"这一表型而言，只招感染者确实是对的选择——把未感染者放进来比较的是"是否感染"而不是"感染后是否严重"。但作者没有讨论这一设计的另一面：如果"是否感染"本身受宿主遗传影响（暴露行为、免疫易感性都可能部分遗传），那么在感染者中做病例对照就是一种条件于碰撞节点的分析，可能人为地在与感染易感性相关的位点上制造关联。本文报告的 14q32.2 位点与欧洲人群的嗜酸性粒细胞计数相关，而嗜酸性粒细胞恰恰是抗蠕虫免疫的核心，这条线索本应促使作者讨论"该位点究竟影响感染易感性还是影响感后严重程度"，但正文只把它当作"生物学合理性"的旁证。

### 没有重复队列，替代性验证的强度有限

局限性第一条写「we did not replicate the candidate loci in the other independent schistosomiasis cohort. This is due to the impact of the COVID-19 pandemic on the investigation and collection of case samples」。这一解释可以理解，但它没有回答一个方法上的问题：即使不能新采样本，也可以在同一批 637 人中做分裂样本验证（例如按县分层、一半发现一半验证），或在中国其他流行区已发表的血吸虫病队列中查证这些位点。文中没有任何这样的尝试。现有的替代验证是三项：eQTL 映射、SMR、以及小鼠肝脏 qRT-PCR。前两项共用同一套 GTEx 参考，第三项是不同物种、不同组织、不同方向的表达；三者都不能替代"在独立人群中重复出同一个关联"。以这样的验证强度，摘要写「identified two novel, genome-wide significant single-nucleotide polymorphisms」，"novel"成立，"确证"不成立。

### 无法核实（需补充材料）

SMR/HEIDI 所用的 LD 参考人群；六个位点在独立样本或分裂样本中的重复结果；小鼠实验的取材时点、细胞来源与蛋白层面验证；嗜酸性粒细胞相关位点对"感染易感性"与"感后严重程度"的区分；637 人的检验效能计算；Figure S1–S6 与 Table S1–S18 的内容。以上正文均未提供，本批判无法核实。

DeepSeek
