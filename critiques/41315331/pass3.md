# 宿主 DNA 富集样本的高分辨微生物组分析：不经宿主去除的 2bRAD-M（*npj Biofilms and Microbiomes*，2025）
证据基础：全文（*npj Biofilms and Microbiomes*，2025；DOI: 10.1038/s41522-025-00851-2，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 两个关键公式在排版里丢了内容

`Computational workflow of 2bRAD-M` 一段写"a G-score threshold (, where S= coverage and t = marker specificity) is applied, discarding taxa below a certain threshold (Default )"，另一处写"calculating and subtracting a normalized proportion of contaminating reads (, where T and N are the total reads in the sample and negative control, respectively)"。两个括号内本该是公式，正文只剩一个逗号；G-score 的默认阈值也只剩"Default"加一个空格。这两个参数决定了哪一种标签会被判为真、标本背景扣除多少，属于方法可复现性的核心。读者既无法从正文抄出参数，也无法判断 `Fig. 1` 中 16S 的假阳性与 2bRAD-M 的低假阳性是否部分来自阈值设定的松紧。代码库虽给出 GitHub 地址，但参数默认值的缺失会让"按默认设置运行"这句话失去参照。

### 章节层级混乱，正文与图注的编号大小写不一致

全文的结果部分用的是无编号小标题（"The practicality of using 2bRAD-M to detect the HoC microbiome through in vitro simulation"、"Benchmarking the taxonomic profiling performance of 2bRAD-M with diurnal saliva samples"），5 个图却对应 8 个小节，`Fig. 1` 与 `Fig. 2` 的内容在"in vitro simulation"与"diurnal saliva"两节之间交叉出现。图注与正文的面板编号大小写也不统一：`Fig. 7` 的图注用"f The four most discriminant species"，正文写"Fig. 7F"；`Fig. 1` 图注用"a HoC mock communities were created"，正文引用"Fig. 1a, b"，而图注 b 描述的是"diurnal saliva and oral cancer samples"的整体工作流而不是 mock 结果。`Fig. 4c` 图注末句引号内还留着多余的句号与引号（"no more than 1% similarity gain.”."），说明图注未经过统一校对。

### 摘要里的名词换了所指

摘要写"In both saliva and oral cancer samples, 2bRAD-M closely matched WMS profiles; in the former, it captured diurnal and host-specific patterns with only 5–10% of the sequencing effort"。正文里被比较的其实是牙龈炎与健康两组（"the gingivitis group (n = 16) and the healthy group (n = 16)"），不是"host-specific"；host-specific 通常指宿主个体间的差异，而本文从未做过个体层面的菌群指纹分析。同一句把"diurnal"与"host-specific"并列，会让读者以为做了受试者内与受试者间两个层次的分解，而 `Fig. 6b` 的 PCoA 只做了时间点之间的位移。摘要另一处写"2bRAD-M identified key bacterial indicators and distinguished ECC from healthy subjects (AUC = 0.92)"，没有提这是十折交叉验证的内部结果。

### 同一批样本的人数在三处给出三个数

`Diurnal saliva sample characteristics` 写"16 participants were randomly recruited"，同段写"eight participants ... were selected"，结果一节写"a cohort of eight participants was enlisted"，`Fig. 4a` 的样本量写 n = 32。四个数字（16、8、8、32）在逻辑上可以自洽（16 人招募、8 人入选、4 个时点），但正文从未把它们串成一句话；读者看到 `Fig. 4a` 的组间比较 n = 16 时，很自然会以为是 16 个人。ECC 部分同样：方法写"63 children participated in the study, comprising 34 males and 29 females"，结果写"selecting 19 high-quality saliva samples from each of the ECC and healthy control groups"，中间少了 63 → 38 的筛选说明。论文对样本流的交代停留在"选了哪些"，没有交代"为什么少掉的那些不算"。

### 文库构建写得细，定量与混样写得虚

`2bRAD-M sequencing` 一节给了相当具体的参数："4 U BcgI (NEB) in a 15-μl reaction at 37 °C for three hours"、"ligation reaction, conducted at 16 °C overnight"、"16–28 cycles at 98 °C for 5 s, 60 °C for 20 s, and 72 °C for 10 s"、"The desired band (~100 bp) was excised from an 8% polyacrylamide gel"，这些是可以照着做的。缺的是三处：DNA 起始量写成"1 pg to 200 ng"，跨越八个数量级，等于没有限定；每个样本的 PCR 循环数在 16 到 28 之间如何取值（按起始量？按预实验？）没有说明；二次 PCR 只写"for seven cycles"与"50 ng of extracted DNA"，却没有文库定量、混样比例与上机浓度。对一种以"低至皮克级起始量"为卖点的方法，起始量与循环数的对应关系恰恰是最需要给出的那张表。

### 伦理对五岁儿童仍写成"informed consent"

`ECC saliva sample characteristics` 写"Between March and June 2019, an oral epidemiological survey was conducted among 5-year-old children across 13 randomly selected kindergartens in Qingdao, China"，随后写"informed consent was obtained from all participants or their guardians ... Informed consent was obtained from the participants. All participants gave written consent for their clinical details to be published"。这几句对五岁儿童在伦理上不成立：学龄前儿童只能由监护人给出知情同意，本人给出赞同（assent），而文中把两者混成一句"participants or their guardians"，又用第二句把"participants"单独再说一遍。两个伦理批号（2022KQYX030 与 2022KQYX031）分别对应唾液与 ECC 两部分，但调查在 2019 年 3 月到 6 月完成，批号年份是 2022——这个时间差没有解释，读者无法判断是回顾性备案还是笔误。口腔癌部分的"UW 15-239"给了同意书日期（"dated 21 March 2015"），是全文伦理交代得最完整的一处。

### 数据与代码开放做得比多数同类论文好，但版本没锁

`## Data availability` 给了 SRA 项目号"PRJNA1131785"，覆盖 mock、WMS、二代与三代 16S、昼夜唾液、口腔癌与 ECC 六类数据；`## Code availability` 给了流程与建库代码两个 GitHub 地址，并声明 MIT 许可。这一点应当明确肯定。不足在于版本：正文没有写仓库的 commit 或 release，也没有给数据库文件的校验值；GTDB 写"release r202"、MetaPhlAn4 写"v4.0.6"、Kraken2 写"v2.1.2"、Bracken 写"v2.5.0"、QIIME2 写"2023.2"，这些版本给得齐，但 2bRAD-M 自身流程的版本没有编号。另一个细节是命令行里出现了内部路径（"/lustre1/g/aos_shihuang/databases/metaphlan4_db" 与 "/lustre1/g/aos_shihuang/tools/kraken2-standard-db/kraken_database/"），读者需要把这些路径替换成自己的才能复现，而文中未说明数据库的下载来源与构建方式。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，没有页码、没有期刊页眉页脚，也没有出版方的图版位置信息，因此无法从版式判断这是出版方定稿还是接收稿。正文没有 `Peer review` 小节，末尾只有 `## Author contributions`、`## Data availability`、`## Code availability`、`## Competing interests` 与 `## References`，期刊采用开放评审、单盲还是双盲，文本中没有任何交代；值得注意的是全文没有资助小节，而这类方法学研究通常会有基金支持。正文未见预印本、勘误、更正或版本更新声明。元数据没有 peer_reviewed 记录，也没有随文附出的评审报告，故评审意见是否公开、审稿人是否要求过补充验证（例如更多肿瘤样本或真菌的独立验证）均无法核实。

DeepSeek
