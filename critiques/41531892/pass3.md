# KIF13B 通过稳定 PLIN5 减轻脓毒症诱导的心肌功能障碍（Research，年份未标注）
证据基础：全文（Research，年份未标注；DOI: 10.34133/research.1033）

## 第三遍：报告规范、文字与可复现性

### SICD 被写成 SCID
Results 第二段有一句"to identify the alteration of KIF13B in these 2 cell types in the context of SCID"。SCID 是重症联合免疫缺陷，与本文的 sepsis-induced cardiac dysfunction 只差一个字母。这一处出现在结果叙述的关键句里，读者若只看这一段，会以为作者在用免疫缺陷模型。全文另有"a important pathogenic driver""a important reduction""lipidomics revealed a important decrease"等句式，冠词与形容词的用法提示文字经过非母语改写而未终校。

### 图注的模板化
Fig 3A 的图注是"Schematic diagram of in vitro sepsis-induced cardiomyocyte dysfunction model construction"，Fig 4A、Fig 5D、Fig 5J 的图注几乎逐字相同。四张图的实验设计并不一样（敲低、过表达、回补、敲低加回补），用同一句话描述会让读者无法从图注复原每个面板的分组。Fig 4 的图注末尾突然出现"DOX, doxorubicin; HA, hemagglutinin; GFP, green fluorescent protein"，可正文与图注都没有涉及多柔比星，这一串缩略语应是从别处带入的残留。

### 统计报告只有星号，且术语不规范
Statistical analyses 一节写"Data were considered important at P < 0.05"，"important"应为"significant"。全文除少数几处外，几乎不出现精确 P 值；没有效应量，没有置信区间，没有事后检验方法与校正说明。Fig 2D、2G、2I 用双因素方差分析，但交互项是否显著、事后比较用的是什么，图注未写。对一项结论依赖"KO 组更差"的文章，读者无法判断差多少、稳不稳。

### 数据可得性的口径偏松
正文写"The datasets that support the findings of the study are available from the corresponding author upon reasonable request"，Data Availability 一节重复了同一句话。本文自产的三类数据都没有登录号：心脏转录组（Fig 2K）、蛋白组学（Fig 5A/B）、靶向脂质组（Fig 2J）。GSE267388 是作者引用的公共数据，不是本文数据。在 2020 年代的心脏代谢研究里，"应要求提供"已难以满足可复现的最低要求，至少蛋白组学应存 PRIDE、转录组应存 GEO。

### 伦理：动物的写全了，人的没写
动物部分给了可核对的信息：北京大学实验动物伦理委员会，批号 LA2023460；品系、周龄、性别、给药剂量、麻醉与安乐死方式（5% 异氟烷诱导后颈椎脱位）都写了，这在同类文章中属于较完整的一档。问题在人体部分：讨论里提到脓毒症患者与健康对照的外周血甲基化，正文没有任何伦理审批、知情同意或样本来源的说明，Methods 里也没有对应小节。这不是抽取能解释的缺失，因为该段落在讨论中是有意写入的。

### 报告规范：ARRIVE 的缺项
随机化、分组盲法、样本量依据、剔除标准四项在 Methods 里都找不到；超声测量是否盲法（操作者对分组不知情）也未说明。生存实验的 humane endpoint 缺失尤其需要补。上述缺项不影响"KO 更差"这一方向性结论，但影响效应量估计的可信度。

### 有一处做法值得肯定
Methods 开头写"Biological replicates are incorporated for all datasets in this study"，虽然这句话本身过于笼统，但全文至少在每张图注里标了 n，读者能看出哪些是 3、哪些是 6、哪些是 8，比完全不标的文章要好。

### 版本与同行评审状态
所据文本为 PMC 全文 HTML，含 Research 特有的"Translational perspective"栏目与 Supplementary Materials 链接，说明对应期刊正式排版版本。文本中没有卷期页码与出版年，故年份标为"年份未标注"。没有随文公开的评审意见、作者回复或编辑决定；该刊是否公开评审记录，无法从文本确认。是否有预印本、发表后有无更正或撤稿，同样无法核实。可以确认的是补充材料编号完整（Fig S1–S6、Supplementary Methods），属终稿形态。

DeepSeek
