# β2 肾上腺素受体信号通过激活自噬促进神经母细胞瘤细胞增殖（*Oncology Reports*，2019）
证据基础：全文（*Oncology Reports*，2019；DOI: 10.3892/or.2019.7266，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复核性

### 一处把文献结论写反的引述

引言在讲自噬的双面性时写 "the ablation of Atg7+/+ tumor cells in a KRASG12D mutation-driven lung cancer mouse model has been shown to be accompanied by the accumulation of defective mitochondria and cell growth arrest, resulting in the inhibition of tumorigenesis"。"Atg7+/+" 表示野生型，敲除野生型基因在语义上不成立；该经典实验敲除的是 Atg7（Atg7fl/fl 或 Atg7−/−），结论是自噬缺失导致线粒体缺陷与生长停滞。作者本意应是引述"Atg7 缺失"的结果，写成 "+/+" 之后，句子的因果主体变成"清除了野生型 Atg7 的肿瘤细胞"，读者若照字面理解，会得到与原文相反的印象。这类符号错误在综述性段落里尤其危险，因为它出现在本文用来自证"自噬作用依赖情境"的关键引证位置。

### 结果段用占位语代替了具体参数

`## Materials and methods` 与 `## Results` 反复出现 "the indicated reagents"、"the indicated time periods"、"the indicated antibodies"。对方法学论文而言，"indicated" 应当指向图注或表格，而本文随文没有图注，正文也不给浓度与时长，于是"indicated"指向了空处。同类的还有 "treatment with the β2-AR antagonist ICI118,551 suppressed the cell viability in a concentration-dependent manner"，全文找不到一个 ICI118,551 的浓度数字。这种写法在投稿模板里常见，但它把最关键的可复现信息交给了读者去猜。相较之下，试剂货号、抗体稀释比（1:200、1:1,000、1:6,000）、细胞接种数（3×10³、5×10³、2×10⁵、5×10⁵）、siRNA 浓度（100 nM）与序列都写得很细，说明作者有能力写细——缺的是剂量与时间这两类最要紧的参数。

### 全文没有一处 n

正文没有任何一处的样本量或独立实验次数，图注也不在抽取文本中，因此无法判断某个 "P<0.05" 背后是三次独立实验还是三个复孔。这在细胞学论文里是可接受的最低要求（通常写 "data are representative of three independent experiments"），本文连这一句也没有。统计段只写 "Student's t-test and one-way ANOVA with post hoc contrasts by a Newman-Keuls test were used to assess the differences between two or three groups"，既未说明每组例数，也未说明方差齐性与正态性检验，更未说明多重比较的家族范围。对 n=3 的数据使用 Newman-Keuls，其名义显著性水平与实际 I 类错误之间的偏差不小，而全文没有任何校正后的显著性表述。

### 讨论与结果大面积重合，"novel" 反复出现

`## Discussion` 的前两段几乎是 `## Results` 各小标题的连缀：β1/β2-AR 在 NB 中升高、β2-AR 是促生长关键受体、分期无关联、自噬标志物升高、与 β2-AR 正相关、ISO 促自噬、3-MA 取消促增殖、CREB 敲低取消 ULK1 升高。真正属于讨论的部分（与前列腺癌、乳腺癌、胰腺癌、非小细胞肺癌的对照）占了不到一半，且多为他人结论的罗列，没有与本研究的差异点作比较——例如他人报道 β2-AR 促进转移，本文说"与转移无关"，这一分歧没有得到解释，只以"可能有其他通路"一句带过。"novel" 一词在摘要、引言末段、结果过渡段、讨论首段与结论段共出现多次（"a novel regulatory mechanism"、"a novel crosstalk"、"a novel therapeutic approach"），密度偏高而每次所指相同。

### 讨论缺一节局限

作者确实承认了一处："we only investigated the effect of autophagy on NB cell growth, and not its role in NB cell invasion and metastasis"。但设计层面的局限一条也没有写：单中心回顾性组织芯片、评分规则未定义、仅两株 MYCN 扩增细胞系、自噬阻断只用了 3-MA、CREB 与 ULK1 之间无直接结合证据、无体内实验、无凋亡测定、无生存分析。这七项里任何一项被写进讨论，都会实质改变读者对结论强度的判断。反过来，讨论在结尾处的措辞比结果更硬："our findings demonstrated the presence of a new regulatory mechanism"、"provide a novel therapeutic strategy for treating NB more effectively by specifically targeting β2-AR and autophagy"，把体外与半定量染色的结果推向治疗建议。

### 报告规范的合规部分与缺口

合规的部分是清楚的：`## Ethics approval and consent to participate` 一节写明 "This study was approved by the Human Ethics Committee of the Affiliated Guangzhou Women and Children's Medical Center, Zhongshan School of Medicine. All patients gave informed consent before participation in this study"；`## Competing interests` 声明无；基金列了七项国家自然科学基金与多项省部级项目，编号完整。缺口有三处：一是伦理批号未给，只有机构名称；二是 `## Patient consent for publication` 写 "Not applicable"，而本文使用了患者肿瘤组织并做了免疫组化与临床信息关联，这一声明与材料性质之间的对应关系没有解释；三是 `## Availability of data and materials` 只写 "available from the corresponding author on reasonable request"，组织芯片的评分原始表、TMA 芯位图、Western 原图均未提供，而本文最核心的两组数字（IHC 评分与相关系数）恰好只存在于作者手中。

### 作者贡献与文献标注

`## Authors' contributions` 的分工写法值得注意："PJ and TY analyzed and interpreted the IHC staining results"、"JD, MH, JX and CL designed and drafted the manuscript"、"WQ, TZ, ZY, GG and XY finally approved the version to be published"。最后一句把五位作者的贡献限定为"批准发表版本"，按现行 ICMJE 标准，这不足以构成作者身份，通常会要求补写实质贡献。文献标注方面，正文使用 "Magnon et al found"、"Yang et al demonstrated"、"Cai et al reported" 这类叙述式引用，多数没有年份，参考文献表在抽取文本中只剩题名而无编号，因此无法核对某条论断对应哪一篇；这一点很可能是文本抽取所致，不作作者过失论，但它确实使外部读者无法完成引用溯源。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，不是出版方 PDF 排版版，因而没有页码、没有期刊页眉页脚，无法凭版式判断所见是出版方定稿还是接收后未排版的稿件。正文未交代该刊的同行评审模式（开放评审、单盲或双盲），也未附评审历史、审稿意见或作者回复，评审过程无法核实。文中未见预印本声明、勘误或版本更新说明，检索范围内无法确认是否存在后续更正，此项同样无法核实。可以确认的是文章具备伦理声明、知情同意、利益冲突、基金与数据可得性等常规板块，构成正式发表版本的基本要素。

DeepSeek
