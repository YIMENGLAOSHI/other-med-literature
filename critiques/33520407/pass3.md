# NFATc3 通过正向调控 RIG-I 介导的干扰素转录抑制肝癌发生与 HBV 复制（*OncoImmunology*，2020）
证据基础：全文（*OncoImmunology*，2020；DOI: 10.1080/2162402x.2020.1869388）

## 第三遍：写作、报告规范与可复现性

### 自产的转录组数据没有登录号

本文有一步完整的 RNA-seq（WT 与 NFATc3-KO SMMC7721，SeV 刺激，每组三次培养），Figure 4a–d 全部由它产生。Methods 只写"the data were analyzed on the free online platform of Majorbio Cloud Platform"，全文没有 GEO/SRA/GSA 登录号，也没有"数据可向作者索取"的声明。补充材料一节只有一句"Supplemental data for this article can be accessed on the publisher's website"。外部数据倒是给了出处（TCGA 经 MEXPRESS 与 cBioPortal、GSE83148），但这不能替代自产数据的公开。以本文的核心结论依赖那次 RNA-seq 的差异基因列表与 P 值而言，第三方无法复核 Figure 4c 中 IFNL1 的 2.21 倍变化是怎么算出来的。

### 全文没有资助段落

作者贡献里写"Xiangmei Chen and Fengmin Lu: study concept and design, obtained funding"，说明研究有经费支持，但文本中没有独立的 Funding 或 Grant 段落，没有任何基金编号。对一篇 2020 年发表、涉及 75 例患者标本与多轮动物实验的论文，资助披露的缺失使读者无法判断是否存在资助方对设计或解读的影响，也无法核对项目来源。

### 伦理与动物福利只写到机构名

人体部分写"The study protocol was approved by the Ethics Committee of Peking University Health Science Center. Informed consent was obtained from each participant"，没有批号、没有批准日期、没有说明郑州采集点的伦理备案。动物部分两处都只写"conducted according to institutional guidelines of Peking University Health Science Center"，没有动物伦理批号、没有许可证号。按 ARRIVE 2.0 对照，随机化、盲法、样本量依据、排除标准、安乐死方法、饲养密度六项全部缺失；裸鼠实验只给了周龄与性别，水动力注射实验连周龄与每组只数都没有。

### 正文与图注的图号错位了两个字母

Figure 5 的图注顺序是：(e) 肝癌细胞系 qRT-PCR、(f) NFATc3-KO 细胞 qRT-PCR、(g) TCGA 中 NFATc3 与 RIG-I 的相关、(h) 蛋白水平、(i,j) 患者癌旁组织中的相关。而正文写"mRNA levels … were significantly upregulated in hepatoma cell lines (Figure 5g)"（应为 e）、"a positive correlation was found between RIG-I and NFATc3 mRNA expression in TCGA-HCC database (Figure 5e)"（应为 g）、"RIG-I protein level was increased … (Figure 5f)"（应为 h）。这不是个别笔误，而是整段的字母整体偏移，读者按正文找图会落到错误的子图上。类似的小问题还有 Figure 4a–d 的"n = 3 cultures"与正文"cells were sent for sequencing"之间的口径差异。

### 统计报告缺少效应量与区间

除 Figure 1b 的 P = .048 与 Figure 1e 的 P = .021 外，全文比较一律以星号呈现，没有精确 P、没有效应量、没有 95% CI。免疫印迹的定量只在图注写"data were representative of three experiments"，没有说灰度是用什么软件、如何标准化（内参？同批胶？）。Figure 5d 的 ChIP 半定量写"integrated optical density of each band was measured and analyzed"，同样没有给软件与重复次数。对以"倍数变化"为核心论据的文章，缺这些参数意味着读者只能接受作者的判断。

### 补充材料承载了过多关键结果

临床病理特征在 Supplementary Table S1，NFATc3 与肿瘤大小/数目/TNM/BCLC 的相关性在 Table S2（正文只用一句话否定），甲基化数据在 Figure S1d,e，拷贝数共缺失在 Figure S5c,d。其中 Table S2 是判断"抑癌基因"这一标签是否成立的关键负面结果，把它放在补充材料、正文只写"no significant correlation was found"，等于把对结论不利的证据降到了最低可见度。补充材料本身也没有清单或编号索引，读者需要逐条翻查。

### 术语与命名的一致性

同一株细胞在不同位置写作 NFATc3-KO SMMC7721、SMMC7721-KO、SMMC7721-KO 细胞（Figure 7e 图注"WT and SMMC7721-KO"），基因型与细胞名的顺序不统一；"wide-type"在 Figure 1c、Figure 3d 图注中反复出现（应为 wild-type）；"3.5 kb HBV RNA"与"pgRNA"两种说法交替使用，未说明是否等同。这些不影响结论，但会增加复现时的检索成本。

## 版本与同行评审状态

本文本取自 PMC 全文 HTML，对应 *OncoImmunology*（Taylor & Francis）的在线版本（DOI: 10.1080/2162402x.2020.1869388），保留了 Abbreviations 列表、Disclosure of potential conflicts of interest、Author's contributions 与 Supplementary Material 各栏。文本中没有 Peer review information 栏，没有审稿人姓名、轮次或评审报告链接，该刊是否公开评审文件亦无法从文本判断，评审历史无法核实。是否为预印本、有无更正（Correction）或撤稿记录，文本中没有任何说明，无法核实。利益冲突声明为"No potential conflicts of interest were disclosed"。期刊分区与影响因子不在文本内，无法核实。

DeepSeek
