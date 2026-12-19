# 左右半结肠癌差异及各自预后预测模型的综合分析（*BMC Gastroenterology*，2022）
证据基础：全文（*BMC Gastroenterology*，2022；DOI: 10.1186/s12876-022-02585-3，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 列线图到底包含哪些变量，摘要有三种说法

摘要写"The nomogram of L_cancer included prognostic genes, age, pathological M, pathological stage, and gender"，右半为"prognostic genes, pathological N, pathological T, and age"。结果段写"the Risk, pathological M, pathological stage, gender, and age were the only six independent prognostic factors ... in L_cancer"（列出五项却称 six），右半为"the Risk, pathological N, pathological T, and age"。Discussion 里又写左半列线图包含"prognostic genes (KNG1...), pathological N, pathological T, and age"，右半包含"..., age, pathological M, pathological T, pathological stage, and gender"。三处对同一组列线图的变量清单互不相同：左半在摘要把 N 排除、在讨论把 N 与 T 都纳入；右半在摘要只有 N、T、age，在讨论却有 M、T、stage、gender。正文与图 8、图 9 的说明也无法与之对齐。预测模型的变量清单是模型本身的定义，三处不一致等于没有给出模型。

### Table 1 的列结构无法自解释

Table 1 的首个数据行把十个组别压成一行："L_cancer P Value R_cancer P Value TCGA data sets and Patients in our hospital P Value TCGA data sets Patients in our hospital TCGA data sets Patients in our hospital Training set Internal validation set External validation set Training set Internal validation set External validation set Total L_cancer Total R_cancer (n = 103) (n = 43) (n = 51) (n = 133) (n = 56) (n = 51) (n = 197) (n = 240)"。读者需要自己判断哪三个 P 值分别对应哪两组比较：第一列 0.064 附在 Age 行下，第二列 0.067 也附在 Age 行下，第三列 0.014 才是左右半比较？正文写"The L_cancer patients found a significant difference between R_cancer patients regarding age, stage N, and survival rate (P < 0.05)"，其中"stage N"不是本文任何变量的名称（表中是 T、N、M、Stage 四个），而表中 T 的 P 值小于 0.001、N 的 P 值为 0.992。"stage N"与"age"的说法与表格内容对不上。

### 图注与正文的样本量与图号互相错位

Fig. 10 的图注写"A–E qRT-PCR validation of the expression of DAND5, SMPD1, KNG1, NKPD1, and CYP11A1 in 50 pairs of L_cancer patients. F–J qRT-PCR validation of the expression of ZC3h12c, LPO, METTL11B, PTGS2, and MOCS1 in 50 pairs of R_cancer patients"，正文两处却都写"In 51 pairs of L_cancer patients"与"In 51 pairs of R_cancer patients"。Table 1 的外部队列也是 51 例，因此图注的 50 与正文的 51 至少有一个错。生物信息学分析的图号同样混乱：Fig. 5 的图注写作"B Volcano plot for DEGs between R_cancer and R_narmal patients"（narmal 应为 normal），图 2 的图注把 DEG、GO/KEGG 与 GSVA 混在一段"A Survival rates difference... F Heatmap demonstrated the top 10 different gene set enrichment analysis (GSVA) pathways"，而正文对 Fig. 2A 的引用是"we observed lower survival after R_cancer versus L_cancer (Fig. 2A)"，两者能对上，但图注没有给出任何一个分图的样本量。

### 一座列线图的两个 AUC 用了不同的有效位数

`## Predictive performance of the established nomogram` 写"The AUC of the nomogram was 0.8 in the training set and 0.905 in the testing set"与"The AUC of the nomogram was 0.836 in the training set and 0.850 in the testing set"。第一处的 0.8 只有一位小数，其余都是三位，读者无法判断 0.8 是 0.800 还是四舍五入后的约值。同一段把校准曲线与决策曲线分析的结果只用"similarly corresponded with actual survival outcomes"一句概括，没有给出校准斜率、截距、Brier 分数或净收益的具体数值。对一份预测模型论文，这三项是判断临床可用性的核心，全部缺失。

### 差异表达与富集分析的阈值组合无法复现

`## Differential gene analysis and functional annotation` 写"To screen for DEGs, |log2 FC (fold-change)|> 1 and P < 0.05 were set as thresholds"，用的是未校正 P；`## Identifying DEGs and functional annotation in tumor and normal patients` 报告肿瘤与正常比较得到 4,788 个上调与 4,062 个下调，合计 8,850 个差异基因；富集分析一处写"FDR < 0.5"、一处写"FDR < 0.05"。同一篇论文里，DEG 用未校正 P、两组富集用相差十倍的 FDR、GSVA 用"|log2FC|> 0.2, all P < 0.05"，四套阈值彼此不可比。读者无法判断某个通路被报告为显著是因为生物学信号，还是因为阈值宽松。

### 统计学一节只有一句话

`## Statistical analysis` 全文为"A two-sided significance level of 0.05 was used to determine statistical significance in all analyses using R software (version 3.6.3). All significance levels were two-sided."没有说明生存分析的类型、缺失值处理、多重比较、LASSO 的 λ 选择规则（是 lambda.min 还是 lambda.1se）、交叉验证的折数与随机种子、Cox 模型的比例风险假定检验、列线图的校准方法。全文的统计方法散落在各小节，且互不衔接：`## Survival analysis` 说用 survival 包做 log-rank 与 Cox，`## LASSO cox regression analysis` 说用 glmnet 与 survminer，`## Statistical analysis` 只说了一个显著性水平。这种组织方式使读者无法判断每一步分析是否共享同一份预处理数据。

### 数据可得性只指了 TCGA，本院队列与代码都没有

`## Availability of data and materials` 全文为"The datasets used and/or analyzed during the current study are available from TCGA repository: https://portalgdccancer.gov"，文中还把网址写成"portalgdccancer.gov"（缺少斜杠与层级）。TCGA 数据本来就是公开的，这句话没有提供任何新信息；真正需要共享的是本院 102 例的临床与表达数据、十个基因的风险评分计算脚本、基因名到转录本编号的映射。伦理与知情同意一节写得比多数同类论文规范（Protocol Code: HBYDYY2018003005，书面知情同意），但数据共享与伦理承诺之间没有衔接。

### 术语、拼写与基因命名的错误影响可读性

正文出现"color cancer tissue"（两处，应为 colon）、"R_narmal"（图注，两处）、"L_ancer"（一处）、"MOSC1"（Discussion 中讨论 MOCS1 时写错）、"waterfall lot"（应为 plot）、"P < 0.001 "与"P < 0.001"混用全角与半角、"anplicon chr20q11"（应为 amplicon）、"20Q11"（应为 20q11）、"MIS vs. MSS"（应为 MSI）。基因命名错误在预测模型论文里不只是文字问题：MOCS1 与 MOSC1 是两个不同的基因，读者无法确认模型里用的到底是哪一个。Discussion 同时写"we confirmed that there exist significant differences in the TMB and immune microenvironment"与"the study lacked experimental verification"，前后对"确认"的用法不一致。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，故无页码与期刊页眉页脚，无法据版式判断是出版方定稿还是接收稿。正文未交代同行评审类型，*BMC Gastroenterology* 通常会公开评审历史，但本文文本中没有相应声明或链接，评审方式无法核实。全文未见预印本、勘误、更正或版本更新说明；文中 332 与 335、11.981 与 1.981、50 与 51 这几处矛盾究竟源于原稿还是 HTML 抽取，仅凭文本无法判定，需比对出版方 PDF 以及任何已发布的更正。

DeepSeek
