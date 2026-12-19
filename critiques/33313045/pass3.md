# 肠道菌群调控日本血吸虫感染小鼠的肠道病理损伤（*Frontiers in Medicine*，2020）
证据基础：全文（*Frontiers in Medicine*，2020；DOI: 10.3389/fmed.2020.588928，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### ALT 与 AST 被写成了同一个酶

`Sampling and Histopathological Analysis` 一节的原文是"Serum was collected for Alanine transaminase (ALT) and alanine transaminase (AST) measurements in KingMed Diagnostics"。ALT 是丙氨酸氨基转移酶，AST 是天门冬氨酸氨基转移酶，后者在英文中应为 aspartate transaminase。两个肝功能指标在同一句里被写成同一个名字，读者无法知道检测单上第二项究竟是什么。这不是无关紧要的笔误：本文有两处依赖这两项指标来论证"肝功能未改善"（"there were no differences of ALT and AST between infected infected mice with the antibiotic treatment or not"、"The hepatic function was showed no improvement in infected mice which co-housed with normal mice"），而这两句正是"肠道受益、肝脏不受益"这一核心不对称的证据之一。指标名字都写错，这条证据的可信度自然打折。

### 数据可得性声明是循环的，正文里没有一个登录号

`Data Availability Statement` 全文只有两句："The datasets presented in this study can be found in online repositories. The names of the repository/repositories and accession number(s) can be found in the article/Supplementary Material."而正文与可见的补充材料说明中都没有出现任何 SRA、GEO 或 ENA 编号。这句声明的结构是"编号可以在本文中找到"，但本文里找不到——这是一个自我指涉的空声明。本文的 16S 数据是 Fig 1、Fig 2、Fig 5 三组结论的唯一来源，没有登录号意味着这三组图无法被任何人复核。

### 声明遵循 ARRIVE，但 ARRIVE 的关键条目大多缺席

方法开头写"All the procedures of animal experiments and reporting follow to the ARRIVE guidelines"。按 ARRIVE 的必报条目逐项对照，本文缺的是：样本量如何确定（只说 n = 4–5，没有功效计算或先验依据）、随机化的具体方法（只说"randomly divided"，没有说用什么序列或由谁执行）、是否盲法（病理与免疫组化定量完全未提）、排除标准（有无死亡个体、有无被剔除的样本）、以及每组的笼数。已报告的条目是：品系、周龄、体重、来源、饲养温湿度与光周期、麻醉方式与剂量（"pentobarbital sodium at a dose of 150 mg/kg"）、伦理批准号（"Permit No: 2016-104"）。也就是说，ARRIVE 的"描述动物"部分做得不错，"控制偏倚"部分基本空白。既然主动声明了遵循该规范，读者会按规范去核对，落差反而比不声明更明显。

### 图注与正文在比较对象上对不上

Fig 5B 的图注写"Alpha diversity (Shannon and ACE index) analysis for each group"，正文对应的句子却是"Both the number of OTUs (p < 0.05) and the Shannon index (p < 0.05) were significantly lower in infected mice than in separately housed groups (p < 0.05), but no differences were observed cohoused infected mice and normal mice"。三处错位：图注说的是 Shannon 与 ACE，正文说的是 OTU 与 Shannon；正文把比较对象写成"than in separately housed groups"，而正确的比较应是"than in normal mice"（"separately housed groups"里既有正常鼠也有感染鼠）；同一句里"(p < 0.05)"出现了两次，第二个悬在句尾不知修饰哪一个比较。此外，Fig 1 的图注只有一句"* = p < 0.05"，没有 n、没有误差棒定义、没有说明检验方法；Fig 3、Fig 4、Fig 6、Fig 7 同样如此。七张图里没有一张能让读者独立判断比较的是什么。

### 数字在两组实验之间漂移而没有解释

Fig 5C 相关的正文写"The ratio of Bacteroidetes to Firmicutes was 0.8 in normal mice and 1.87 in infected mice under separate housing conditions, while the ratio was 2.8 in normal mice and 2.18 in infected mice under cohousing conditions"。正常鼠的比值在前一个比较里是 0.8、在后一个比较里是 2.8，相差 3.5 倍。若两组"正常鼠"来自同一批动物、同一时间点取样，这个差异需要一个解释（不同笼、不同批次、不同测序深度）；若来自不同批次的独立实验，则必须在文中说明，并且不能把两个比值放在同一句里做平行比较。正文选择了"这说明了菌群可以在同笼鼠之间转移"这一解释，却没有处理正常鼠自身比值不一致这一更基础的问题。同一段还有一处：讨论写"Mixed broad-spectrum antibiotics depleted the majority of Firmicutes and Bacteroidetes, leaving only Parabacteroides at detectable levels"，而 Parabacteroides 属于拟杆菌门，与"拟杆菌门降到 <1%"并存需要一个限定说明。

### 拼写与语病集中出现，且多落在结果句上

可以逐处指出的有："The average OTU numbers were 372 and 302 in nromal group"（normal）；"de-waxed for hamatoxylin and eosin (H&E) staining"（haematoxylin）；"In this study, we examed the expression of IL-4"（examined）；"The mRNA levels of these cytokines in intestine exihibited the same trend"（exhibited）；"there were no differences of ALT and AST between infected infected mice"（infected 重复）；"the exact functions of these taxa in schisosomiasis"（schistosomiasis）；"the intestinal immune response was probably get involved into this process"（语法）。另有一句"The positivity is presented as the positive area vs. the total area."与"In addition, there were no significant differences in worm burden or deposited egg burden deposition in the liver"（burden 与 deposition 重复）。这些错误本身不改变结论，但它们全部出现在结果与讨论的关键句里，说明最后一稿没有经过一次逐句校对。

### 关鍵证据被放进补充图，正文只剩一句转述

正文对补充图的依赖程度相当高：`Supplementary Figure 1A–F` 承担了"感染后肝与肠的肉芽肿与纤维化基线"这一整组病理证据，`Supplementary Figure 2A–D` 承担了"肝脏病变仅轻微改善、ALT/AST 无差异、共居后肝功能未改善"四条，`Supplementary Figure 3` 承担了抗生素组肝脏五种细胞因子的全部免疫组化结果，`Supplementary Figure 4A–F` 承担了共居组六个属的逐一比较，`Supplementary Figure 5` 承担了共居组肝脏细胞因子的全部结果。正文对这些内容只用一句话带过，例如肝脏那一句是"these changes were slightly ameliorated with antibiotic treatment"。"slightly"没有量化，读者必须翻到补充图才能知道差多少；而补充图本身是否给 n 与误差棒，正文的图注规范提示大概同样不会给。更值得注意的是 `Gut Microbiota Depletion Modulated the Intestinal Immune Response` 一节的一句"All cytokines were expressed at basal levels in normal mice with and without the antibiotic treatment, and no visible differences were observed between treated and untreated mice (data was not shown.)"——这是一条关键的阴性对照（抗生素本身不改变正常鼠的细胞因子基线），作者却明确写"data was not shown"。既然这条数据支撑着"细胞因子变化来自菌群而非抗生素"的推论，它就不该只以一句括号存在。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录；所据文本为 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为出版方定稿还是接收稿。Frontiers 通常在文章页面标注评审类型与评审者姓名，本抽取文本中没有这一板块，因此其同行评审类型无法核实；文本中也没有审稿意见或作者答复。文中未见预印本、勘误、更正或版本更新的声明，是否存在这些记录无法核实。可确认的是：`Ethics Statement` 给出动物伦理批准号 2016-104 并说明遵循 NIH 指南，`Author Contributions` 与 `Conflict of Interest` 齐备，但资助信息与数据登录号在本次抽取的文本中均未出现。

DeepSeek
