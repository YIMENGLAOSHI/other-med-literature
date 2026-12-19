# AKT 诱导的 lncRNA VAL 通过削弱 Trim16 依赖的 Vimentin 降解促进 EMT 非依赖性转移（*Nature Communications*，2020）
证据基础：**非全文批判（仅摘要+元数据）**（DOI: 10.1038/s41467-020-18929-0）

## 第三遍：写作、报告规范与可复现性

### 两个副词替摘要承担了论证

"Herein, based on long non-coding RNA (lncRNA) profiling induced by active AKT, we identify that VAL ... functions as a potent pro-metastatic molecule"，随后是 "Impressively, chemosynthetic siRNAs against VAL shows great therapeutic potential"，再往后是 "Interestingly, similar to activated AKT in LAD cells..."。三段转折各由一个副词引导，而每个副词之后应当出现的量化信息（效应倍数、敲低效率、转移灶数目）一个都没有。在这种写法里，"Impressively" 与 "Interestingly" 不是修辞，而是论证位置的占位符：读者被提示"这里有值得注意的发现"，却拿不到判断其分量的数字。摘要写作的基本要求是让不读全文的人也能估出效应大小，这里没有做到。

### 给了两个名字，仍然定位不到这条 lncRNA

"VAL (Vimentin associated lncRNA, LINC01546)"。LINC01546 是 NCBI 的基因符号，但摘要没有给 RefSeq 或 GENCODE 登录号、没有染色体坐标与转录本长度、没有说明所研究的是哪一个转录本异构体。lncRNA 领域的命名混乱是公认问题：同一符号在不同数据库中可能对应不同转录本，而 siRNA 的靶序列若落在某个异构体特有的外显子上，敲低结果就只对一个转录本成立。作者既已给出两个名字，补一个登录号本不增加篇幅，却是其他实验室复现实验的第一步。

### 术语与语法层面的几处硬伤

"chemosynthetic siRNAs" 不是通行说法，化学合成应为 "chemically synthesized siRNA"；同一句的 "siRNAs ... shows" 主谓不一致。机制句里的 "Trim16-depedent" 拼作 depedent（dependent）。缩写处理也不统一："epithelial-mesenchymal transition (EMT)" 与 "lung adenocarcinoma (LAD)" 都在首次出现时给了全称，而 "anoikis resistance" 作为本文三大表型之一，从定义到测量方式一字未提；对一个跨学科读者，"失巢凋亡抗性"需要一句解释。此外 "Vimentin associated lncRNA" 中的 associated 未加连字符，作为正式命名的一部分，这一点在后续检索中会造成分词差异。

### 三个终点被并列成一句话，句法上像清单

"functions as a potent pro-metastatic molecule and is essential for active AKT-induced tumor invasion, metastasis and anoikis resistance in lung adenocarcinoma (LAD)"。invasion 是体外读数、metastasis 是在体终点、anoikis resistance 是体外存活表型，三者证据层级不同，被并列在同一个 "essential for" 之后，读者无法判断哪一项是在体数据、哪一项是细胞数据。摘要没有提到任何一个实验系统（细胞株、小鼠品系、注射途径），因此这句话在信息上等于"我们做了很多实验，结果都支持 VAL 很重要"。以并列结构替代分层陈述，是摘要把证据压平的典型方式。

### 元数据能核实的只有标题、DOI 与出版类型

所据文本包含：标题、第一作者与单位（中山大学中山医学院免疫学教研室）、DOI 10.1038/s41467-020-18929-0、年份 2020、PubMed 摘要，以及 "[PUBLICATION TYPES] Journal Article; Research Support, Non-U.S. Gov't"。缺的是卷期页码、收稿与接受日期、基金编号、作者贡献、利益冲突声明、数据可得性声明、以及任何图表的指引。也就是说，连"这篇论文有几张图"都无法从文本得知。可复现性在此处不是打折，而是无法评估：没有方法、没有序列、没有数据落点、没有代码。

### 数据、材料与伦理披露

摘要在这一层完全沉默：没有数据可得性声明（*Nature Communications* 通常要求给出 GEO、PRIDE 或 Figshare 等落点，但摘要层看不到），没有动物伦理批准信息，没有说明所用小鼠品系与饲养条件，也没有 siRNA 序列与化学修饰的披露。对以"siRNA 具有治疗潜力"为结论之一的论文，序列与修饰方式属于最低限度的材料披露；缺失意味着他人无法重复给药实验，也无法判断结论是否依赖某一种特定化学修饰。这些缺项不影响摘要作为"方向性假说"的可读性，但使本文无法在材料层面被复用。

### 无法核实（需补充材料）

- 卷期页码、收稿与接受日期；
- 基金来源与编号（出版类型只说明受非美国政府资助）；
- 数据可得性声明与原始数据落点；
- 动物伦理批准与小鼠品系；
- siRNA 序列、化学修饰与对照设置；
- 细胞株名称、来源与鉴定；
- 图表数量与图注；
- 是否存在预印本版本。

## 版本与同行评审状态

本文在 PubMed/MEDLINE 中有收录记录（PMID 33046716），出版类型标注为 "Journal Article; Research Support, Non-U.S. Gov't"，但本库元数据没有 peer_reviewed 字段，本批判不把"已通过同行评审"当作来自元数据的事实。所据文本只有摘要与元数据，无卷期页码与收稿、接受日期，也无评审人信息，因此评审类型、修回幅度、以及有无预印本或后续勘误全部无法确认。写作层面的判断只能按"已发表版本的摘要"对待，不能代表全文写法。

DeepSeek
