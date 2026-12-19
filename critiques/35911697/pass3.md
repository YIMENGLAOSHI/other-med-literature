# 肠道菌群特征用于血吸虫病无创检测的潜力（*Frontiers in Immunology*，2022）
证据基础：全文（*Frontiers in Immunology*，2022；DOI: 10.3389/fimmu.2022.941530，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 缩写表把 HBV 定义成了丙肝病毒

`Abbreviations` 一节的原话是"HBV, Hepatitis C virus; HCV, Hepatitis C virus"。HBV 是乙型肝炎病毒，被写成丙肝病毒；同一行里 HCV 也是"Hepatitis C virus"，两条定义完全相同。这不是一次笔误可以解释的：正文中 HBV 出现在十几处关键论证里（"none of these gut microbiota features was associated with liver injuries induced by the non-parasitic factor (hepatitis B virus, HBV)"、"two half-and-half detect"），缩写表出错会让读者对全篇的病毒学背景产生怀疑。同一段还有"PCR, Polymerase chain reaction"这类大小写不统一的条目，以及"LDA, Linear discriminant analysis"与"LEfSe, Linear discriminant analysis effect size"并列时未说明二者关系。

### 94 个样本的来源在正文里加不起来

`Overview of the Sequencing Information Gut Bacterial Samples` 一节写"a total of 94 bacterial samples obtained from sequencing and NCBI"，摘要也写"94 human and mouse stool samples using 16S rRNA gene sequencing"。可加的部分是：人 26 例（11 病例 + 15 对照）、小鼠 56 只（39 + 17），合计 82 例。差的 12 例没有交代来自哪个数据集、多少人、什么分组。`Data Availability Statement` 提到两个既往数据集（PRJNA759360 与 PRJNA625383），如果那 12 例来自其中，正文必须写清楚并说明合并时如何校正批次；如果不来自，那么 94 这个数字本身就无法核对。同一段还写"over 800 and 504 operational taxonomic units (OTUs) with 97% minimum identity were annotated from human and mouse sequences"，800 多个 OTU 出自 26 份人粪样，这一数字与样本量的关系也值得说明。

### 16S 分析缺了最关键的一项：参考数据库

方法给了 QIIME 1.8.0、mothur 1.33.3、R 2.15.3 三个软件版本，这一点值得肯定；但分类学注释所用的参考数据库（Greengenes、SILVA 还是 RDP）及其版本完全没有写。"Bacteroides""Blautia""Alloprevotella""Mucispirillum"这些属名在不同数据库版本下的归并与命名并不一致，尤其是 Mucispirillum 与 Candidatus Saccharimonas 这类在 SILVA 与 Greengenes 中分类层级不同的类群。缺了数据库与版本，任何人都无法复现从 OTU 表到"属水平显著差异"这一整段。同样缺席的还有稀疏化深度（只写"we rarified the OTU table using mothur"）、序列质控的截断参数、以及嵌合体去除方法。

### 图注与表格没有给出读者需要的最小信息集

Fig 3 的图注只有两句"Spearman correlation for variables in S. japonicum-infected mice was shown. The circle size indicates the magnitude of the correlation. The circle in color indicates P <0.05, P <0.01 or P <0.001."没有样本量、没有变量个数、没有是否校正多重比较、也没有说明相关是在全部感染鼠上算的还是分剂量算的。Table 1 的表头写"Combinationa Humans Mice AUC Significanceb"，两个上标 a、b 对应两条脚注，但"Significance"一列只给 P 值，没有说是哪种检验（DeLong？置换？），也没有给 AUC 的置信区间。Fig 5 的图注倒是有用——它交代了三档离群剔除比例——但这条信息放在图注而不是方法里，读者要翻到最后才知道数据被动过。

### 语言与术语的硬伤集中在方法段

方法一节里可以逐条找到："twenty-six stool samples (15 controls, 11 patients) were colllected"（多一个 l）；"Information of participants of study on liver fibrosis induced by non-parasitic factors wes shown in Table S1"（wes 应为 was）；"The participants were subjected to two kind of Liver stiffness measurements"（two kinds of）；"second liver two half-and-half detect provided reliable clinical test results"（"乙肝两对半"的直译，英文读者无法理解）；"These paraffin slices were dewaxed for the Masson's trichrome staining"；以及讨论里的"S. Mekongi"（种加词应小写）。单条都是小错，但方法段是复现的依据，一段里出现五处以上这类错误，说明这段文字没有被任何一位英文母语或专业编辑通读过。

### 可复现性上有实有虚

加分项是明确的：`Data Availability Statement` 给出了本研究自己的登录号 PRJNA836144，并列出两个复用的既往数据集（PRJNA759360、PRJNA625383）；`Ethics Statement` 给出了三个批准号——人体研究[2019]02-424-01、动物伦理 2016-104、SYSU-IACUC-2019-B517，这在同类文章中不算常见。不足的是：随机森林、LEfSe、ROC 的具体参数与脚本没有公开；离群剔除的判据没有写成可执行规则；补充材料只给了一个期刊页面的链接（"can be found online at: https://www.frontiersin.org/articles/10.3389/fimmu.2022.941530/full#supplementary-material"），没有逐份列出 Table S1、S2、S3 与 Figure S1–S5 的内容。此外，人类样本来自"the previous study"，对这批样本做新的菌群分析是否在原知情同意范围内，正文没有交代。

### "treatment"一词在文中指两件不同的事

`S. japonicum Cercariae and Infection` 一节写"the mice were infected with 5, 15, 20 or 60 S. japonicum cercariae per individual via the shaved abdominal skin, and treatment was continued for 7 or 8 weeks"；`Distinct Signatures of Gut Microbiomes in S. japonicum-Infected Mice With the One-Time Point` 一节又写"regardless of the treatment on mice"。这两处的"treatment"指的都是感染后的观察时长，而不是药物处理；但在一个同时出现吡喹酮、益生菌与 HBV 抗病毒治疗语境的文本里，"treatment"会被绝大多数读者读成"给药"。同一段还把枯草芽孢杆菌组称为"mice treated with Bacillus subtilis (non-pathogenic factor)"，那里的 treated 确实是给药。同一个词承担两种含义，且都在方法段，读者极易在"感染时长"与"干预分组"之间错位。这不是文风问题：如果读者以为 7 周或 8 周是给药时长，整篇文章的设计就被误读了。

### 结果段里"normal"与"control"混用

Fig 5 的正文写"The ratio of Bacteroides could help discriminate between S. japonicum-infected patients and normal with an AUC of 0.8385"，同段又写"the diagnosis of S. japonicum-infected and uninfected mice"；图注里则统一用"Control, without S. japonicum infection humans"。于是同一批对照在不同句子里被称作 normal、uninfected 与 Control 三种。用"normal"描述对照是最危险的一种：这些人是否真的"正常"（有无其他肝病、有无既往感染史）在正文中没有任何筛查描述，而"uninfected"只排除了血吸虫。一个词的替换，把"未感染血吸虫"偷换成了"健康"。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录；所据文本为 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为出版方定稿还是接收稿。Frontiers 通常在文末标注评审类型与评审者姓名，本抽取文本中没有这一板块，文本中也没有审稿意见或作者答复，因此其同行评审类型无法核实。文中未见预印本、勘误、更正或版本更新的声明，是否存在这些记录无法核实。可确认的是：`Funding` 列出国家重点研发计划 2021YFC2300800 等四项、国家自然科学基金 82161160343 与 82002168 等，并声明资助方未参与研究设计；`Conflict of Interest` 声明无利益冲突。

DeepSeek
