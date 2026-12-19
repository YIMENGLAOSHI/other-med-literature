# 脂代谢相关关键基因作为急性心肌梗死新型生物标志物的鉴定与验证及泛癌分析（*Aging*，2024）
证据基础：全文（*Aging*，2024；DOI: 10.18632/aging.205860，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 数据集编号在四处出现三种写法

正文与表 1 对同一批数据给出了不同编号：`## Workflow diagram and RNA microarray profiles collection` 写"Three RNA expression datasets (GSE66360, GSE48060, and GSE60993)"，Table 1 的表头写"Data set AMI Control Platform GSE66350 49 50 GPL570"，把 GSE66360 写成了 GSE66350；Discussion 里又写"including GSE66360, GSE40860, andGSE60993"，把 GSE48060 写成了 GSE40860，且"andGSE60993"缺空格。数据编号是复现的入口，三个编号里两个在自己文中被写错，读者若按 Discussion 的编号去 GEO 检索，会得到完全不同的数据集。`## Data availability statement` 给出的三个编号是正确的一组，说明作者知道正确写法，只是正文与表格未同步。

### 摘要把基因名写错，而这是摘要里唯一的具体结论

摘要 Results 第一句写"TRL2, S100A9, and HCK were identified as key genes related to lipid metabolism in AMI"，结论句写"TLR2, S100A9, and HCK were identified as lipid metabolism related novel diagnostic biomarkers of AMI"。同一个摘要里先写 TRL2 后写 TLR2，前者是一个不存在的基因符号。摘要通篇没有样本量、没有 AUC、没有置信区间；正文里那些具体数字（0.853、0.839、0.705）一个都没有出现在摘要中。对一篇以"发现三个新标志物"为核心主张的论文，摘要把唯一的具体信息（基因名）写错，却把全部效应量省略，读摘要的人既拿不到可靠的基因名，也拿不到任何性能数据。

### Table 2 的列结构让读者无法确定每行属于哪个数据集

Table 2 的表头为"Data set Key genes AUC Cut-off value Sensitivity Specificity 95% CI"，但"Data set"一列只在每组三行的首行写出数据集名称，另两行为空；同时"Key genes"一列与数据集列在同一行并列，实际呈现为"TLR2 0.853 7.478 0.714 0.920 0.778–0.929 / GSE66360 S100A9 0.839 ..."，从文本抽取后顺序已经错乱。读者需要自己判断第一个"TLR2"属于哪个数据集。表中还有前一遍指出的置信区间倒置（GSE48060 的 S100A9 行"9.621–0.893"）与"p = 0.000"的写法。一张只有九行数据的表出现三类问题，说明它在投稿前没有经过逐格核对。

### 临床队列的方法描述不足以复制

`## Enzyme-linked immunosorbent assay (ELISA)` 写"Double antibody sandwich ELISA was performed. Human anti-TLR2 (E-AB-13835, Elabscience), anti-S100A9 (E-AB-40316, Elabscience), and anti-HCK (E-AB-14119, Elabscience) were coated on the enzyme plate. For detailed experimental steps, refer to previously published articles and product instructions."三个抗体都被描述为"coated on the enzyme plate"，而双抗夹心法需要一种抗体包被、另一种抗体检测，文中没有区分捕获抗体与检测抗体，也没有给出检测抗体的货号、稀释度、标准曲线范围、样本稀释倍数、板内与板间变异。关键步骤以"参照已发表文章与产品说明书"带过，读者无法重现。同一节把显色原理（TMB 变蓝、终止后变黄、450 nm 读数）写得比操作参数更详细，详略安排失衡。

### 把血清免疫测定称为"体外实验"

Discussion 写"Our results showed that HCK was significantly upregulated in patients with AMI, which was verified in validation data sets and in in vitro experiments."ELISA 检测的是患者血清中的蛋白浓度，属于人体样本的免疫测定，不是体外细胞实验；本文也没有任何细胞实验。同一处把"验证数据集"与"体外实验"并列，会让读者以为存在细胞层面的功能验证。类似的用词问题还有 `## Statistical analysis` 中的"compared using the Wilcoxon signed-rank test"与"Levels of key genes levels"，以及 Discussion 中"TLR 2"（带空格）、"Thl-type"（应为 Th1）、"GETx"（应为 GTEx）、"HCK, a member of the non-receptor protein tyrosine kinase (SFK) family"（HCK 是 SFK 家族成员之一，不是该家族本身）。

### 引言的流行病学数字缺单位、缺出处

`## INTRODUCTION` 写"In China, AMI-related mortality increased 5.6-fold 11.40 in 1987 to 64.25 in 2014"，两个数字之间缺"from"，也没有给出单位（每十万人？每十万人年？），"5.6-fold"与"11.40 到 64.25"之间的对应关系读者需要自行推算。同段写"the mortality was 104,280 in 2019"，104,280 显然是死亡人数而非率，却与前面的"死亡率"并列。同一段还写"All patients who have experienced AMI should use statins to reduce LDL-C"，把指南中的二级预防建议写成绝对化的"所有患者都应使用"，缺少禁忌证与个体化的限定。这些句子出现在引言开头，会影响读者对全文严谨度的第一印象。

### 报告规范缺失：既不是 STARD，也不是 STROBE

本文的核心主张是"三个基因可作为 AMI 的诊断标志物"，属于诊断准确性研究，应遵循 STARD 清单；其中的病例对照设计部分应遵循 STROBE。正文没有提到任何报告规范，也没有给出受试者流程图（谁被纳入、谁被排除、为何排除）、没有报告采血到检测的时间间隔、没有报告检测者的盲法状态、没有报告不确定结果的处理。诊断准确性研究最关键的四个数（真阳性、假阳性、真阴性、假阴性）在文中从未直接出现，只以灵敏度与特异度的点估计形式给出，而这两项正是由那四个数算出的。

### 数据可得性只覆盖公共数据，自有数据与代码都不在

`## Data availability statement` 写"Publicly available datasets were analyzed in this study. All the raw data used in this study are available in the public GEO database ... Accession numbers: GSE66360, GSE48060, and GSE60993"。这句话只覆盖了公共数据部分；本院 10 例 AMI 与 5 例对照的 ELISA 原始 OD 值、临床信息、标准曲线，以及 WGCNA、cytoHubba、ROC、泛癌分析的代码，均未提供。Supplementary Figure 1、2 与 Supplementary Table 1 在 PMC 文本中没有随文附上，只有正文引用。对一篇复现门槛本来不高的论文（三个公开数据集加一次 ELISA），这些材料本可以完整公开。

### 伦理与资助披露相对完整，但有一处时间与主体需要说明

`## Patient samples and ethics statement` 与文末 Ethical Statement 都给出同一批号（Research Ethics Committee of the second hospital of Hebei Medical University, 2021-R495）并写明获得知情同意，这一条是本文报告得最规范的部分。需要说明的是：批号为 2021 年，样本采集时间为 2022 年 1 月至 6 月，时间上不冲突，但文中没有说明该批件是否专门覆盖"血清标志物检测"这一研究内容，也没有提到是否符合赫尔辛基宣言。资助只列一项（河北省医学科学研究课题计划 20221076），与作者的贡献声明一致。文末的 Author Contributions 把"Hao Xiao, Yingping Tian, and Hengbo Gao"列在设计并执行实验的位置，而元数据中的第一作者为吕宝谱（Baopu Lv），后者在贡献声明中归入"collected and analyzed data"，两处对第一贡献者的描述不一致。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，故无页码与期刊页眉页脚，无法据版式判断是出版方定稿还是接收稿。正文未交代同行评审类型，也未提及评审报告是否随文发布，评审方式无法核实。全文未见预印本、勘误、更正或版本更新说明。文中数据集编号的三种写法（GSE66360/GSE66350/GSE40860）、Table 2 的置信区间倒置与"p = 0.000"，究竟源自原稿还是 HTML 抽取，仅凭文本无法判定，需比对出版方 PDF 与任何已发布的更正。

DeepSeek
