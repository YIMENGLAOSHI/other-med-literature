# KAT7 巴豆酰化与乙酰化的竞争性拮抗影响前中心粒形成与结直肠肿瘤发生（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-57546-7）

## 第三遍：写作、报告规范与可复现性

### 缩写的首次定义是错的

引言写 "In addition, post-transcriptional modifications (PTMs) of KAT7 are involved in tumor development"，把 PTM 展开为"转录后修饰"，而全篇讨论的乙酰化、巴豆酰化、磷酸化、泛素化都是翻译后修饰（post-translational modifications）。这不是一处无关的笔误：PTM 在本文中出现频率极高，读者第一次遇到它时得到的定义是错的，此后每一处"PTM"都要靠上下文自行纠正。同类问题还有 "crontonylate"（"showing that hMOF can crontonylate KAT7 at the K432 residue" 与 "hMOF interacts with KAT7 and crontonylates KAT7 in vivo and in vitro" 两处）、"medicating"（"the pivotal role of the K432 residue in medicating KAT7 HAT activity" 与 "a key site for medicating KAT7 HAT activity" 两处，应为 mediating）、"Animal experiments were proven by the Institutional Animal Care and Use Committee"（proven 应为 approved，且同一句的伦理主体在下一节又换成了另一个委员会）。

### 同一批细胞有两种名字

Methods 的 "Cell culture" 写 "HT-29, SW116 and HeLa were cultured in DMEM"，而 Fig. 2c 图注写 "(c) sw1116 cell line"。SW1116 与 SW116 是两个不同的结直肠癌细胞系编号，正文与图注必有一处错误，读者无法判断 Fig. 2c 用的到底是哪一个。同节列出 HeLa，但全文没有任何 HeLa 数据，属于列出而未使用。"Centriole duplication assay" 与 "Immunofluorescence" 两节都没有给细胞代数、支原体检测与 STR 鉴定，HCT116 只写 "purchased from the Cell Resource Center, Peking Union Medical College"，没有货号。对一篇以单一细胞系承载几乎全部机制结论的论文，细胞身份的可追溯性是可复现性的第一环。

### 数据来源在三处给了三个说法

Fig. 1a 图注写 "Graphs are drawn using Sanger Box based on TCGA database"；Fig. 1b–d 图注写 "based on the TCGA Human Protein Atlas database"；Data availability 则写 "The data supporting the findings of an association between KAT7 protein expression and tumor survival were obtained from UCSC Xena"。SangerBox 是一个在线分析工具，Human Protein Atlas 与 TCGA 是两个不同数据库，UCSC Xena 是第三个入口。三处合起来，读者无法确定 Fig. 1a 与 1b–d 的原始数据究竟来自哪一次下载、经过哪一步处理、生存分析的截点如何设定（图注只写 "high or low KAT7 expression"，未说中位数还是最优截点）。公共数据再分析的可复现性完全依赖这些细节。

### 图注给的 n 与它想表达的东西不匹配

Fig. 1a 图注写 "Data represent mean ± SD of samples. n = 1 technical replicate"，一张跨十余种肿瘤类型的箱线/柱状比较图，"n = 1 technical replicate" 无法解释每组里的点是什么。Fig. 1b–d 写 "n= tumor sample numbers"，但没有给出具体数字，读者无法判断每个癌种的生存分析基于多少事件。Fig. 3a 与 Fig. 5b 的 "n = 1 biological replicate" 是诚实的，但也说明位点鉴定与互作蛋白鉴定各只有一次。Fig. 7k–o 写 "One-way ANOVA was used and multiple comparisons were applied in these groups"，没有说明用的是哪种多重比较校正（Tukey、Bonferroni 还是 Dunnett），而这三者对同一组数据的结论可能不同。相对地，Fig. 7f–j 与 Fig. 8 的多处图注写 "Exact P-values represented in the figure"，这一点值得肯定——给出精确 P 值比只给星号更有信息量。

### 数字精度不统一

Results 写 "The colony forming assay also showed that the colony forming efficiency decreased by approximately 18.0%"，"approximately"与小数点后一位并列，读者不知道这是 18% 还是 17.5%–18.4%；同一句没有给对照组的绝对铺板数与克隆数。ChIP-seq 的三个百分比给到小数点后两位（23.68%、33.28%、35.13%），却合计只有 92.09%，精度与完整性不匹配。Fig. 1f 的 P 值写作 "P < 0.0001"，Fig. 8 各面板给 "Exact P-values"，同一篇文章里两种报告风格并存。这些属于编辑层面的不一致，但会直接影响读者对数字可信度的判断。

### 数据可得性：本批次中少见的高完成度

Data availability 同时给出四类资源：原始 RNA-seq 存于 GEO（GSE236701）；两批质谱数据存于 PRIDE（PXD043707 为 KAT7 乙酰化鉴定，PXD043664 为 KAT7 相互作用蛋白）；蛋白表达与修饰的定量数据存于 Figshare（10.6084/m9.figshare.28227701）；公共 ChIP-seq 指向 GSE33007 并标注 "(reuse)"；UCSC Xena 作为公共表达与生存数据入口；并声明 "Source data are provided with this paper"。Methods 另写 "All the uncropped and unprocessed scans of blots in this study can be found in the Source Data"——未裁剪的免疫印迹原图是分子生物学论文最常缺失的一项，本文提供了。缺口在临床侧：153 例与 74 例患者的个体级数据（表达比值、修饰比值、分期、生存时间与状态）没有独立数据集，Figshare 只覆盖汇总后的表达与修饰数值，第三方无法复算 KM 与分组。

### 伦理表述的三处不一致与报告规范

"Ethical statement and confirmation" 写 "approved by the Institutional Animal Care and Use Committees (IACUC) of Peking University (LA2022008)"；"Mouse tumor models" 写 "Animal experiments were proven by the Institutional Animal Care and Use Committee of Peking University Health Science Center"，末尾又写 "All animal used was approved by the Institutional Animal Care and Use Committee (IACUC) of Peking University, China"。三处指向不同层级（北京大学 / 北京大学医学部），只给出一个批号 LA2022008，读者无法判断该批号覆盖哪一处的机构。临床侧相对清楚：北京大学肿瘤医院临床研究伦理委员会 2021KT13，逐例知情同意，且明确排除接受过术前抗肿瘤治疗的患者。报告规范方面，文末有 "Nature Portfolio Reporting Summary" 链接，但未声明遵循 ARRIVE；动物实验部分缺少随机化、盲法、样本量依据与排除标准，与 ARRIVE 2.0 的关键条目有距离。

### 参考文献表未包含在所据文本中

正文编号排到 (61)，但 "## References" 之后为空；Supplementary information 一节有八个 [SUPPLEMENTARY] 占位标记，无实体内容。因此本批判无法核对任何一条引用，包括讨论中"KAT7 在多种肿瘤中上调并促增殖"这一与本文结论方向存在张力的既有叙述究竟引自何处。

### 无法核实（需补充材料）

Fig. 1b–d 各癌种的样本数与事件数；公共数据的下载与处理流程、生存截点设定；SW1116 与 SW116 哪一个正确、HeLa 数据何在；HCT116 的 STR 与支原体检测；多重比较所用方法；异种移植的随机化与盲法；患者级数据是否另行公开；LA2022008 覆盖的机构范围；参考文献与补充材料——以上均无法核实。

## 版本与同行评审状态

本文元数据没有 peer_reviewed 字段，因此本批判不把"已通过同行评审"当作来自元数据的事实。所据文本是 PMC/Europe PMC 形态的 JATS 全文，含摘要、引言、七个结果小节、讨论、Methods、致谢、Author contributions、Data availability、Competing interests 与 "Peer review information"，结构完整度较高；但参考文献表为空、补充材料只有占位标记，说明抽取至少丢失了一部分，不能断言与出版方 PDF 逐字一致。评审类型方面：正文明确写 "Nature Communications thanks Saadi Khochbin and the other, anonymous, reviewer(s) for their contribution to the peer review of this work. A peer review file is available"，据此可以确认该刊对本文采用署名评审人与匿名评审人并行的形式，且评审报告已随文公开——这是本文相对透明的一点。是否存在预印本、勘误、更正或版本更新，正文未提及，本批判无法确认。

DeepSeek
