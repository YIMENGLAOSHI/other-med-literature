# PLOD1 表达水平与胶质瘤预后的公共数据库分析（*PeerJ*，2021）
证据基础：全文（*PeerJ*，2021；DOI: 10.7717/peerj.11422，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 三个 GEO 数据集的编号在全文任何位置都没有出现

`## Data collection and download` 写"we searched "glioma" and "GEO" in the Gene Expression Omnibus (GEO, https://www.ncbi.nlm.nih.gov/geo/) database and selected , and as validation sets"，"selected"与"and"之间是空的。随后三句只给数量："The dataset contains 153 glioma samples and 23 normal samples, the dataset contains 80 glioma samples and 4 normal samples, and the dataset contains 117 glioma samples and 13 normal samples." Figure 2 的图注同样是"(B) dataset. (C) dataset. (D) dataset."。一篇以公共数据库为唯一数据来源的研究，把三个验证集的登录号全部留空，等于把可复现性从根上切断：读者无法知道这三个队列的平台、肿瘤级别构成、生存数据是否存在、正常对照是尸检脑还是瘤周组织。Figure 1 的缩写表里出现了"GSE, GEO Series"，说明作者知道应写 GSE 编号，但正文一处未填。这不是排版小疵，而是数据来源不可核验。

### CGGA 的 1018 例到 636 例之间没有流程

`## Data collection and download` 写"Two datasets were downloaded containing 1018 samples up to May 6, 2020, and 20 non-glioma brain tissues were downloaded for analyzed"，`## Characteristics of the samples` 却写"After screening, a total of 636, 592, 153, 80 and 117 glioma patient samples were obtained from the CGGA, TCGA, , and datasets"。1,018 减到 636，掉了 382 例（37.5%），唯一给出的理由是"All these databases were screened to eliminate samples missing clinical information."没有逐步剔除数，没有说明缺失发生在哪些变量上，也没有说明剔除后的队列与原始队列在级别、年龄、IDH 状态上是否发生漂移。以"临床信息完整"为纳入条件，在胶质瘤数据库里通常意味着优先保留接受过规范治疗、随访完整的病例，这会系统性地剔除生存极短或失访者，从而夸大任何预后标志物的效应量。Table 1 的分期构成（WHO IV 占 41.7%）看上去并不异常，但这只能说明剔除后仍保留高比例高级别，不能排除选择性。

### 以中位数切分连续变量，把预后标志物变成了队列内的相对排名

`## Correlations between PLOD1 expression and clinical outcomes and clinicopathologic characteristics` 写"According to the median expression level of PLOD1, high and low group were divided"。这一处理有三个具体后果。其一，切点由每个队列自身的中位数决定，CGGA 与 TCGA 的切点数值不同，因此"高表达组"在两个队列里指的不是同一表达水平，跨队列的 HR 不可直接比较。其二，中位数切分丢弃了表达量的绝对信息，把最强的预后信息（分布的极端尾部）压缩成一个二分类，通常导致效应量被低估而假阳性率上升。其三，Figure 5A 的年龄又用 42 岁做切点，全文没有说明 42 是预设的临床界值、队列中位数还是扫描得到的最优切点；若是后者，P 值必然被乐观偏倚污染。至少应报告连续变量 Cox 的 HR 与限制性立方样条，或说明切点来源。

### 单基因的时间依赖 ROC 给出 0.816，却没有置信区间

`## Survival analysis and prognostic values of PLOD1 in glioma patients` 报告 ROC 的 1、3、5 年 AUC 分别为 0.816、0.793、0.707（CGGA）与 0.786、0.805、0.796（TCGA），方法一节说是"using the "survival ROC" package to calculate receiver operator characteristic (ROC) curves for PLOD1 at 1, 3, and 5 years using the Kaplan–Meier method"。这里没有任何 AUC 的置信区间，也没有与已知强预后因子（级别、IDH、1p19q）的 ROC 对比。单基因表达量在胶质瘤中达到 0.8 的 AUC 属于异常高的水平，通常提示三种情况之一：标签泄漏（切点在同一数据内选定）、队列内级别构成差异被表达量间接编码、或时间依赖 ROC 的删失处理不当。没有置信区间与对照模型，读者无法区分生物学信号与上述人为因素。同一节的"(AUC = p < 0.001, Fig. 3C)"更是把 AUC 与 P 值写进了同一个括号，说明这两类量在写作时已被混同。

### 多因素 Cox 的显著性阈值与统计一节自相矛盾，且未报告 HR 的单位

`## Correlations between PLOD1…` 的方法段写"Univariate and multivariate Cox analysis were also performed to assess the predictive value of PLOD1 at a significance level of P < 0.001"，而 `## Statistical analysis` 写"Data were considered significant at P < 0.05"。两条阈值并存，读者无法判断 Fig. 4 中哪些变量是预先设定的检验、哪些是事后挑选。多因素结果写"PLOD1 expression (HR = 1.283; 95% CI [1.128–1.460]; P < 0.001)"，但没有说明 1.283 对应的自变量单位——是每增加 1 个 log2 表达单位，还是每增加 1 个标准差，还是高/低二分类。单因素 HR 1.986 到多因素 1.283 的衰减幅度（约 35%）说明级别与 IDH 吸收了相当一部分效应，而模型里同时放入 grade、IDH、1p19q 三个高度相关的变量，没有共线性诊断，也没有比例风险假定检验，没有缺失值处理说明。

### 列线图在同一队列上既是训练集又是校准集

`## Independent prognostic analysis and development of nomogram of PLOD1 in glioma` 写"we constructed a nomogram in CGGA cohort using the "survival" and the "rms" package"，随后"Calibration curves indicated that actual and predicted survival matched very well, especially for 3-year survival (Fig. 4D–Fig. 4F)"，图注称其为"the CGGA training cohort"。全文没有划分训练集与验证集，没有报告 C-index，也没有在 TCGA 上重新校准。用拟合模型回代同一批数据画校准曲线，几乎必然贴合，这一步不构成对模型性能的检验。更基本的问题是预测时点：列线图预测 1、2、3 年生存，ROC 却用 1、3、5 年，两套时间轴不衔接，读者无法判断模型究竟在哪个时间尺度上被评价过。

### Table 1 的 MGMT 百分比与 Figure 5E 的 IDH 人数各自算错

Table 1 中 CGGA 列的 MGMT 甲基化为"Yes 347 54.6%"与"No 289 43.4%"，347 加 289 恰为 636，但 289 除以 636 等于 45.4%，不是 43.4%，两行百分比合计 98.0%。同表 IDH 一行为"Yes 336 52.8%"与"No 300 47.2%"，而 Figure 5E 的图注写"IDH mutation status (Mutant, n = 347; Wildtype, n = 289)"。347 与 336 相差 11 例，野生型 289 与 300 也相差 11 例，说明表与图用的是两套计数。IDH 状态是本文多因素模型与列线图的核心变量，它的人数在表与图之间不一致，意味着模型里那一列的实际取值来源不明。这类错误单独看很小，叠在"数据库筛选无流程"之上，就使读者无法重建任何一个分析集。

### DEG 的筛选标准在方法与图注之间不一致

`## Differential genes expression analysis and enrichment analysis for significant pathways` 写"DEGs ... were screened with an adjusted p value <0.05 and absolute log2 fold change (FC) >2"，Figure 6A 的图注却写"Red nodes represent the significantly up-regulated genes with logFC > 2 and p < 0.05. Green nodes represent the significantly down-regulated genes with logFC < −2 and p < 0.05."一处用校正后 P，一处用未校正 P，而 67 个 DEG（61 上调、6 下调）这个数量级更接近未校正的结果。更关键的是，DEG 的比较分组是 PLOD1 高表达组对低表达组，两组本身按中位数切分，于是"与 PLOD1 共变的基因"在定义上就包含了与级别、纯度、坏死程度共变的基因，后续 GO 与 GSEA 命中的 ECM 通路因此无法与肿瘤分级这一混杂分开。

### 无法核实（需补充材料）

三个 GEO 数据集的 GSE 登录号；CGGA 与 TCGA 从原始例数到分析例数的逐步剔除；PLOD1 表达值的归一化方法与单位（log2 TPM、FPKM 还是芯片信号）；20 例非胶质瘤脑组织的来源（尸检、癫痫手术、瘤周）；每一例的生存时间、随访截断与事件定义；Cox 模型中 PLOD1 的取值形式（连续、二分类或标准化）；比例风险假定检验与共线性诊断；校准曲线的重抽样方法；共表达分析中 Pearson 与 Spearman 的选择依据与具体相关系数；GSEA 的 FDR 值。以上信息正文均未提供，本批判无法核实。

DeepSeek
