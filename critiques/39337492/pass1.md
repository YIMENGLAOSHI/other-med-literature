# 免疫细胞与免疫相关疾病中的 ETS 转录因子（*International Journal of Molecular Sciences*，2024）
证据基础：全文（*International Journal of Molecular Sciences*，2024；DOI: 10.3390/ijms251810004）

## 第一遍：研究方法与统计

### 全文没有检索方法一节

这是一篇综述，其"方法"就是文献检索与筛选。但正文从 1. Introduction 直接进入 1.1. ETS Family Profile，再进入 2. ETS Family in Immune Cells，中间没有任何描述检索过程的段落。唯一涉及检索的句子出现在 1.1 末尾："Through literature searches, we found that seven ETS family members, including PU.1, ETS variant transcription factor (ETV) 5 and 6, ETS Proto-Oncogene 1 and 2 (ETS1 and 2), ELK3, and E74 Like ETS transcription factor 1 (ELF1), play roles in the development and differentiation of immune cells."

这句话既没有给出数据库（PubMed、Web of Science、Scopus 或 Embase），也没有检索式、检索日期、语种限制、纳入与排除标准，更没有初检记录数、去重数、全文阅读数与最终纳入数。对这一类叙述性综述，期刊未必强制要求 PRISMA 流程图，但至少应当交代"七个成员"是如何被认定为"参与免疫细胞发育与分化"的：是全部有功能实验证据，还是包含仅有表达相关性的成员。

### "七个"这个数字缺定义，也不自洽

按 1.1 的列举，PU.1、ETV5、ETV6、ETS1、ETS2、ELK3、ELF1 恰好七个——前提是把 ETS1 与 ETS2 算作两个。若按"ETS1/2"作为一个亚家族计，则只有六个。综述全文没有说明计数规则，摘要与结论却反复使用"seven transcription factors"这一数字。

更值得追问的是排除标准。3.1 节在讨论白血病时明确写"The abnormal expression and chromosomal translocations of FLI1, ERG, ETV6, and PU.1 are often associated with leukemia [99]"，其中 FLI1 与 ERG 并不在这七个之内；同一节还引用了 ETV1 与结直肠癌免疫浸润的相关研究（[95]）。既然 FLI1、ERG、ETV1 在免疫相关疾病中有明确文献，为什么它们被排除在综述范围之外，文中没有给出任何理由。综述的范围因此不是由证据决定的，而是由一次未说明的筛选决定的。

### 一百余篇文献、四张图、零张表

参考文献编号至 107。全文有 Figure 1（同源树）、Figure 2（示意图）、Figure 3（表达谱截屏）、Figure 4（总结示意图），没有任何表格。值得注意的是，3.1 节引用的第 99 条本身就是一篇 2023 年的 ETS 家族综述（题为"ETS transcription factors: Multifaceted players from cancer progression to tumor immunity"），本文与它在范围与结论上的差别没有一句说明，读者无法判断为何需要新写一篇。

对一篇综述而言，最该有的恰恰是一张汇总表：行是七个转录因子，列是免疫细胞类型、证据类型（条件性敲除、全身敲除、过表达、抑制剂、患者样本相关性）、表型方向、关键参考文献。没有这张表，读者无法判断某一句结论来自小鼠遗传学、细胞过表达，还是人群相关性；也无法看出同一因子在不同细胞中是否出现相反结论。摘要声称"summarizes the role of the ETS family in immune cells and immune-related disorders"，而承载"汇总"的表格缺席，这项工作就停在了叙述层面。

### 图 1 的系统发育分析不可复现

Figure 1 的图注写"Homology tree of human ETS transcription factors. ETS factors mentioned in this review are shown in red. Neighbor-Joining test and MEGA11 software were used for the protein sequence alignment."

这里有一处概念错位：Neighbor-Joining 是建树方法，不是比对方法；比对算法（ClustalW、MUSCLE 或 MAFFT）、比对参数、序列登录号、是否包含全部 28 个人类成员、bootstrap 重复次数，全部没有交代。树上也未标注 bootstrap 值，读者无法判断分支的可靠性。图 1 本来承担"说明七个成员在家族中的位置"这一功能，但缺少上述信息后，它只能作为示意图看待，不能作为系统发育结论引用。

### 图 3 是截屏拼贴，不是可核查的数据

Figure 3 的图注由六条网址构成："PU.1 available from https://www.proteinatlas.org/ENSG00000066336-SPI1/immune+cell. ETV5 available from…（all accessed on 14 September 2024）"。没有说明使用了 Human Protein Atlas 的哪个数据集（consensus、single cell 或 tissue）、包含哪些免疫细胞类型、纵轴单位（nTPM 还是 pTPM）、颜色深浅如何映射数值、每个细胞类型对应的样本数。

综述引用公共数据库图像本身没有问题，但需要给出可复算的口径。当前的处理使图 3 无法被任何人检验：读者只能看到"有的细胞颜色深、有的浅"，却不知道差异是否落在批次或样本量造成的波动范围内，也不知道"high expression levels in immune cells"（1.1 节对 ETV5 的描述）是相对于哪些组织比较得出的。

### "to date"缺一个时间锚

结论段写"To date, seven transcription factors in the ETS family have been identiﬁed to be involved in the regulation of immune cells"。to date 的含义取决于检索截止日，而全文唯一的时间信息来自图 3 的"accessed on 14 September 2024"与投稿日期（Received 8 August 2024）。既有 2024 年 8 月投稿、又引用 9 月 14 日访问的网页，说明期间有过补充；但检索截止到哪一天、补了哪些文献，文中没有记录。对于断言"迄今已鉴定"的综述，时间锚不是形式问题，它决定了这一断言能否被更新或反驳。

### 无法核实（需补充材料）

检索的数据库、检索式与截止日期；初检与最终纳入的文献数；七个成员的纳入判定依据（功能实验还是表达相关）；FLI1、ERG、ETV1 被排除的理由；Fig. 1 的序列登录号、比对算法与 bootstrap；Fig. 3 所用的 Protein Atlas 数据集与单位；是否存在未纳入的重要反证文献。以上均未提供，本批判无法核实。

DeepSeek
