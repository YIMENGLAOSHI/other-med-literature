# 升高的 CD36 通过激活 Hippo-YAP 介导的失巢凋亡抵抗驱动乳腺癌淋巴结转移（*Communications Biology*，2025）
证据基础：全文（*Communications Biology*，2025；DOI: 10.1038/s42003-025-09346-4，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 图注内部出现了两处主客体错位

Fig. 7H 的图注写 "(H) Chip assays were performed to verify BCL2 binding to the BCL2-PS promoter"。这句的主语是 BCL2，谓语是 binding，读起来是 BCL2 蛋白结合在自己基因的启动子上。而这幅图做的是抗 YAP 抗体免疫沉淀后的 PCR，验证的是 YAP 结合 BCL2 启动子；图注自己在后面四行里已经把 lane 说清楚了——"Lane 3: BCL2 ChIP primer generated PCR product derived from immunoprecipitation by an anti-YAP antibody"——引物是 BCL2 的，抗体是 YAP 的，两者不能混为一句。

同一张图的另一处：Fig. 7G 图注写 "Luciferase reporter assays of mutant YAP-P3 promoter transcriptional activity"。全文没有任何叫 YAP-P3 的启动子；被突变的是 BCL2-PS 片段里 −433 到 −421 的 TEADs 位点（Methods 的 "Dual-luciferase reporter assay" 一节写 "the mutant site spans nucleotides −433 to −421 within BCL2-PS region (BCL2-PS-Mut)"）。"YAP-P3"这个写法把"YAP 结合的位点"与"启动子的名字"压缩成一个不存在的术语，读者按字面去找会找不到对应质粒。

图注是读者核对结论的最后一道关。当交互作用、结合位点、启动子片段这三样东西的名字在图注里都发生了位移，正文那句 "YAP-TEADs directly bind to the BCL2 promoter region" 就需要回到 Methods 才能读懂。同一篇里还有 Fig. 5C、D 的图注——"C, D IHC staining (A) and quantification (B) of the expression of YAP"——在 C、D 的说明里引用 A、B 的编号，属同类错位。

### Results 的每个小节标题都被重复了一遍

全文 Results 的六个小节，每一节都是先一行标题、紧接着一行几乎相同的句子。例如标题是 "CD36 is highly expressed in BC and positively correlated with N stage and poor prognosis"，下一行就是 "CD36 is highly expressed in BC and positively correlated with N stage and poor prognosis."（只多一个句号，去掉了缩写）；再如 "Aberrant CD36 promotes lymph node metastasis of BC cells in vivo" 与紧随其后的 "CD36 promotes lymph node metastasis of BC cells in vivo."。

这种重复是结构化 XML 导出时"标题字段"与"图题字段"被同时渲染的痕迹，说明成稿没有经过一次通读清理。它对阅读的实际干扰是：每进入一个新小节，读者要先读两遍同一句话才知道正文从哪里开始；六节累计十二行无效文本。期刊的排版系统通常不会自动做这种去重，需要作者在 proof 阶段自行处理。

### 拼写与数值错误密集到影响可读性

可逐一指出的包括：摘要 "Elevated CD36 faciliates the uptake of fatty acids"（facilitates）；"embedded in parafn"（paraffin）；"Serial 5 μm sections were analyzed by green fuorescent protein (GFP) imaging"（fluorescent）；讨论 "YAP-TEADs pathway palys a vital role"（plays）与 "participating in organ development and regeneration, wound healing, immune modulation, and tumor supression"（suppression）；"compared with luminial T-47D cells"（luminal）；"within FAs-rich conditioins"（conditions）；Fig. 6 图注 "Bars =represent the mean ± SD"；抗体表里的 "β-tublin"（tubulin）；"strained with JC-10"（stained）；仪器产地 "Mäannedorf, Switzerland"（Männedorf）。

数值方面有两处值得单独提。其一是 CCK-8 的取点："10 μL of CCK8 was added to each well after 12, 24, 34, 48 h"——12、24、34、48 这个序列在 24 与 48 之间插了一个 34，按等比或等差都不成立，很可能是 36 h 的笔误，但图上的横轴究竟画了什么，正文没有交代。其二是荧光素剂量：足垫模型写 "luciferin (Promega, 150 ug/g mice weight)"，原位模型写 "D-luciferin (Beyotime, 150 mg/kg mouse body weight)"，两个数值等价（150 µg/g = 150 mg/kg），却用了两种单位写法，且试剂来源不同。同一篇文章里同一操作出现两种计量表述，读者无法判断是同一方案还是两套方案。

### 声明遵循 ARRIVE，但 ARRIVE 的核心条目大多缺席

Methods 的 "Popliteal lymph node metastasis model" 一节末尾写 "The work has been reported in accordance with the ARRIVE guidelines (Animals in Research: Reporting In Vivo Experiments)"。对照 ARRIVE 的必报条目，本文缺的是最关键的几项：动物如何分配到各组（全文没有任何随机化描述）、结果判读是否盲法（淋巴结体积测量与 GFP 计数均由谁完成、是否知晓分组，未写）、样本量如何确定（每组 4 到 8 只，无依据）、麻醉与镇痛方案（足垫注射与淋巴结切除是有痛操作，正文只写 "The mice were then sacrificed"）、人道终点（肿瘤长到多大时提前处死）。

声明与执行之间的落差，在本文里有一个具体的落点：Fig. 6 的回补实验每组 4 只，而结论是"敲低 YAP 显著削弱 CD36 促转移"。在 4 只对 4 只的二分类结局上，任何非盲法的判读都容易偏向预期方向。ARRIVE 之所以把这些条目列为必报，正是因为它们决定了小样本动物实验的可信度。

### 伦理批件的覆盖范围与两中心、两时段的结构不匹配

Methods 的 "Clinical specimens" 一节写 "the use of medical records and histological sections has been approved by the Ethics Committee of Sun Yat-Sen University (B2024-088-01), and Shanghai Xinchao Biotech Co., Ltd (YB M-05-01)"。但样本来自两个中心、两个时段：中山大学肿瘤防治中心 2009 年 1 月 1 日至 2015 年 12 月 31 日的 77 例，以及中山大学附属第七医院 2017 年 1 月 1 日至 2024 年 12 月 31 日的 80 例。

一个 2024 年编号的批件同时覆盖 2009 年起的前瞻性知情同意与两家医院的病历调阅，需要说明各采样点是否备案、第二家医院的本地伦理审查在哪里。正文对此只有一句 "All procedures were performed under consensus agreements and in accordance with the Chinese Ethical Review Committee"——"consensus agreements" 这个说法在伦理文件里没有对应物，指的应当是知情同意书，但措辞本身不成立。同一段还写 "The study methodologies conformed to the standards set by the Declaration of Helsinki"，属常规表述。动物部分的两套许可证号也值得核对：裸鼠实验写 "SYXK (Guangdong) 2019-0209"，BALB/c 实验写 "SYXK (Guangdong) 2024-0081"，供体单位则分别是 "SCXK (Beijing) 2016-0006" 与 "SCXK (Beijing) 2021-0006"，两组实验跨了五年，若确为两个阶段分别执行，正文没有说明。

### 数据可得性没有覆盖真正需要复算的三样东西

`## Data availability` 的原句是 "SEER data was downloaded from SEER database and extracted by SEER*Stat software. The TCGA BC data was downloaded from the LinkOmics database for analysis. The CCLE database was retrieved from BROAD Institute … The source data behind the graphs in the main manuscript can be found in 'Supplementary Data file'. All data generated or analyzed during this study are included in this article and its supplementary information files."。

公开数据库的入口写全了，图背后的源数据也提供了，这两点合格。真正缺的是三样：一是 157 例组织芯片的 SI 原始评分表（每例的比例分与强度分），没有它，68 对 89 的分组无法复现，Fig. 1H、1I 的生存曲线也无法复算；二是单细胞分析的中间对象与参数（Methods 提到 Seurat 3.1.1 与 4.2.1 两个版本、FindVariableGenes 与 FindClusters，但没有给出分辨率参数、批次校正方法与细胞数），GSE176078 虽公开，从原始数据走到 Fig. S2G–I 的路径不可还原；三是 IHC 与免疫荧光的全片扫描图（正文只给代表性视野，而评分是全片半定量）。

还有一处细节：TCGA 数据经 LinkOmics 二次获取，未写数据版本或下载日期。公共数据库会更新注释，同一 accession 在不同时间点重跑可以得到不同的差异基因列表；本文用 TCGA 做了 GSVA、相关性排序与生存分析三类分析，都无法在不注明版本的情况下被复核。

### 摘要、结论与讨论三段高度同构

文章结构是 Background、Methods、Results、Discussion、Conclusions 五节，其中 `## Conclusions` 一节的内容与摘要几乎逐句对应：摘要写 "CD36 facilitates the uptake of fatty acids and induces bile acid synthesis by up-regulating PPARα-CYP7A1 signaling, thereby triggering YAP-TEADs pathway"，结论写 "CD36 facilitates the uptake of fatty acids and induces bile acid synthesis by up-regulating PPARα-CYP7A1 signaling, thereby triggering YAP-TEADs pathway"；摘要末句与结论末句都落在 "may provide therapeutic windows for preventing or reducing metastasis in BC"。

Communication 类文章设独立 Conclusions 一节本就是可选项，本文的写法等于把摘要复制一遍。更实质的问题是：这一段是全文中唯一给出"完整通路"的地方，而它没有附带任何限定词——没有说这是在小鼠足垫模型与两株细胞系里得到的，没有说人体标本只验证了 CD36 与 YAP 两个节点。对只读摘要与结论的读者（这是绝大多数），文章呈现的是一条在人体中已被完整验证的通路。

### 无法核实（需补充材料）

Fig. 1F、1G 与总数 157 之间缺失病例的去向；SI 评分原始表与高/低表达的判定阈值；157 例的分子亚型、分级与治疗分布；Fig. 5C、D 图注编号与正文的对应关系；CCK-8 时间点究竟是 34 还是 36 h；两套动物许可证与两批供体对应的实验分期；第二家医院的本地伦理批件；ARRIVE 条目的执行记录（随机化、盲法、人道终点）；单细胞分析的分辨率与批次校正参数；TCGA 数据版本；全片 IHC 扫描图。以上在正文与可见补充材料说明中均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，所据文本是 PMC 正文 HTML，非出版方 PDF 排版版，因此无页码、无期刊页眉页脚，无法从版式判断所见是出版方定稿还是接收稿。`## Peer review` 一节写 "Communications Biology thanks the anonymous reviewers for their contribution to the peer review of this work. Primary Handling Editors: Marina Holz and Mengtan Xing."，可以确认本文经过外部同行评审并有两名处理编辑，审稿人全部匿名；与同批另一篇 *Communications Biology* 论文（具名致谢一位审稿人）相比，本文的匿名程度更高，但评审报告本身是否公开、公开到什么程度，正文没有交代，无法核实。正文、致谢与作者贡献中未见预印本、勘误、更正或版本更新的文字，`## Competing interests` 只写 "The authors declare no competing interests"。资助信息在可见文本中没有独立小节，带基金号的致谢段落也未出现，因此资助方在研究设计、分析与投稿决定中的角色无法核实。

DeepSeek
