# U3 snoRNA 与 DDX21 在染色体周围区相互调控有丝分裂（Cell Death & Disease，年份未标注）
证据基础：全文（Cell Death & Disease，年份未标注；DOI: 10.1038/s41419-024-06725-3）

## 第三遍：文字、报告与可复现性

### 图题与措辞上的硬伤
每一节的结果标题在 HTML 中重复出现两次（如"Depletion of U3 snoRNA leads to mitotic defects"），这是页面上图题与节标题并列造成的抽取形态，不宜据此评价原文排版。真正的文字问题是讨论里的"DDX21 depletion photocopied the U3 knockdown-induced mitotic catastrophe"：想写的应是 phenocopied（表型模拟），photocopied 是"影印"，一字之差把机制描述变成印刷比喻。Fig 3F 的图注出现"nå 100"，是"n > 100"的编码损坏。全文"Data was summarized"与"Data were summarized"交替使用，第三人称单复数的规范不统一。Fig 1C 的标准差写到三位小数（30.636），与同图其他数值的有效位不一致。

### 图注给的信息量不均
Fig 1C、3C 给了每组细胞数与检验方法，做得对；Fig 4C、4G、5C 只给"incidences of each pattern"与星号，不给每组细胞总数、不给判读者的盲法说明，也不给分类阈值的定义（什么样的信号算"aggregate"、什么算"diminished"）。免疫荧光的模式分类天然带主观性，若没有双人独立判读与一致性系数，38.03% 与 12.9% 之间的差就可能有一部分来自判读漂移。Fig 6C 给了 n>30，却没给独立实验次数；Fig 7B 给了 n>200 根纤维，也没给独立制样次数。

### 统计描述与数据形态不一致
Methods 的"All data met the assumptions of the tests"是一句无法核对的断言。以 Fig 1C 为例，U3 ASO 组 SD 为 101.82，均值 148.32，这种分布几乎不可能满足方差齐性；稿件没有提供任何检验结果来支撑这句话。对时长、面积、纤维尺寸这类右偏量，报告均值±SD 加 t 检验，是本文统计报告最主要的形态问题。

### 数据与材料的可得性
Data availability 写"All data generated and analyzed in this study are included in the paper and the supplementary materials"。这句话对显微图像大致成立（补充图 S1–S12、补充表 S1），但对两类数据不成立：其一，MS2 pull-down 的质谱原始文件（Fig 2A 的银染胶与 LC-MS/MS 结果）按惯例应存入 ProteomeXchange/PRIDE，文中没有登录号；其二，FRAP 的原始荧光曲线、ImageJ 定量脚本与液滴尺寸的逐颗测量值都没有提供，Fig 7B 的分布无法重建。质粒（pcDNA-U3-MS2、各 Flag/His-DDX21 突变体）也未说明是否可索取。

### 细胞系与试剂的可追溯性
HeLa 与 GFP-H2B+RFP-α-Tubulin HeLa 的来源写清楚了（后者由 D. W. Gerlich 实验室提供），这一点比多数同类文章好。缺的是 HeLa 的身份认证（STR 谱）与支原体检测的具体频率，文中只有"routinely tested for Mycoplasma contamination"。ASO 与 siRNA 序列全部给出，可复现；抗体给了货号，也可复现。

### 伦理、资助与署名
本文不含人体样本与动物实验，因此没有伦理批号是正常的，不应算作缺陷；文中也确实没有伦理声明一节。资助列了三项（国家自然科学基金 82372631、82173024，北京市自然科学基金 7212061），利益冲突声明为无，作者贡献逐人写明（YJ 承担大部分实验并撰稿，XD 设计课题与修改），这几项在同类文章中属于规范。

### 版本与同行评审状态
所据文本为 PMC 全文 HTML，含"Edited by Francesca Bernassola"与 Publisher's note，说明对应 Springer Nature 的正式排版版本，但文本中没有卷期页码与出版年，故年份标为"年份未标注"。没有随文公开的评审意见、作者回复或编辑决定记录；该刊是否提供透明评审，无法从文本确认。是否有预印本、发表后有无更正或撤稿，同样无法核实。可以确认的是补充材料编号完整（Fig S1–S12、Table S1、Videos 1–5），属于终稿形态。

### 一处应当保留的写法
讨论明确写出"His-DDX21 failed to form liquid-like spherical droplets in vitro, even in the presence of U3 snoRNA"，并主动引入 FuzDrop 的预测与 fibrillarin 的阴性结果来限定自己的模型。这种把反证摆到台面上的写法，比许多"完美机制图"更可信，也让读者知道作者清楚自己的模型停在哪一步。

DeepSeek
