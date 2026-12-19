# 海马组织转录组全关联研究与阿尔茨海默病神经生物学通路分析（*PLoS Genetics*，2021）
证据基础：全文（*PLoS Genetics*，2021；DOI: 10.1371/journal.pgen.1009363）

## 第三遍：写作、报告规范与可复现性

### 结果呈现严重依赖补充材料，关键数字散落在多处

正文只给出了 discovery TWAS 找到 54 个基因、replication 复现 36 个、FOCUS 优先 24 个——但这三个关键集合的具体 gene list、每个基因的 TWAS z-scores、FDR q-values、cis-window 内的 lead SNP、以及 replication 和 discovery 的具体 z-score 对比全部只在 Supporting Information 的 S1 Table 中。读者若要评估结果是否可靠，必须下载 Supporting Information 的 Excel 文件。正文中的 Figure 2B（Manhattan plot）和 Figure 3（Venn diagram）给出了可视化，但没有在正文里列出任何具体 gene 的 z-scores 或 p-values——这是 TWAS 论文中的信息密度缺失。

### 方法学透明度不足

全文 Methods 部分没有给出以下关键参数：① elastic-net 的 alpha 和 lambda 取值范围和网格大小（PredictDB_Pipeline 中这些是用户可指定的参数）；② nested cross validation 的 outer fold 数和 inner fold 数；③ 每个基因 cis-window 的具体定义和大小；④ FOCUS fine-mapping 的 LD reference 来源（1000 Genomes？GTEx 自身？还是 GWAS 队列？）；⑤ S-PrediXcan 使用的 summary statistics 的具体 download 日期和版本（PGC-ALZ 和 IGAP 都在持续更新）。这些参数直接影响结果的可复现性，缺失任何一个都无法让他人独立重跑 TWAS。

### 训练样本来源的透明度

GTEx V7 的 hippocampal 样本共 111 个。这些样本来自什么人群（种族？性别分布？年龄范围？）、是否包含神经疾病患者（GTEx 的供体大多是意外死亡的正常人，但不是全部）、是否经过质量控制（RNA integrity number？）、排除了哪些样本——这些在 Methods 的"Prediction models for hippocampal gene expression"段落里只字未提，只写"using the WGS and RNA-seq data of 111 hippocampal samples from GTEx"。对于依赖 eQTL 训练预测模型的 TWAS，供体样本的种族和性别分布直接影响 SNP-expression 关联的普适性。

### "novel genes"的定义不够严谨

摘要和 Discussion 中多次出现"two novel genes (PTPN9 and PCDHA4)"的表述，但从未在任何地方明确定义"novel"的标准——是指"未被 AD 已知基因数据库收录"？还是"未出现在任何已发表的 AD-TWAS 中"？还是"功能从未被 AD 相关文献提及"？作者只写了"PTPN9 and PCDHA4 were not reported in previous AD-GWAS studies"，但 GWAS 不包括 TWAS，而 2021 年之前已有多个 AD-TWAS 发表，且 metaXcan 算法本身在其他数据集上已被应用过。如果 PTPN9 和 PCDHA4 是被其他 AD-TWAS 同样发现过的，本文的"novel"宣称就不准确。

### 图注信息不完整

Figure 2B 的 Manhattan plot 只写了"qc < 0.05"但没说明这个 q 值是 FDR 校正、基于什么维度（基因数量 15,017？还是 discovery set 的 15,831？）。Figure 3 的 Venn diagram 三个圆（discovery TWAS、replication TWAS、FOCUS）的重叠部分只给了数字，没有 gene list。Figure 4 是四个亚皮层组织的 Manhattan plot，但只给了图，没有在图注里说"哪个组织是哪个"（四个小图只标注 caudate、putamen 等但没有图例说明）。所有关键图的图注都没有给出足够的独立阅读信息——读者必须在正文里来回找才能理解图的含义。

### 伦理声明与数据可得性

全文 Data Availability Statement 写得相对规范：GTEx WGS 从 dbGaP（phs000424.v7.p2）获取、GWAS summary 从 PGC-ALZ/IGAP/ADSP/UKBB 链接获取、ADNI 数据从 adni.loni.usc.edu 申请、预测模型和 TWAS summary 放在 Supporting Information 里。但伦理声明缺失——GTEx 有自己的伦理框架（NIH 的 HHS 45 CFR Part 46 对人类受试者研究的保护），ADNI 也有独立的 IRB 批准，但本文 Methods 里只字未提伦理批准或知情同意。

### 无法核实（需补充材料）

elastic-net 的 alpha 和 lambda 参数；nested CV 的 fold 数和 split 比例；每个基因 cis-window 大小；FOCUS fine-mapping 的 LD reference 来源；GTEx 111 样本的种族、性别、年龄、疾病状态分布；S-PrediXcan 使用的 GWAS summary statistics 的具体版本和 download 日期；QPCTL 和 ERCC2 的 mediation analysis 模型参数和 ADNI 样本量；24 个海马 TWAS 基因在 4 个亚皮层组织中的交叉显著性量化；novel gene 定义的系统性文献回顾方法和结果——这些决定独立复现能否实现的信息，正文均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中未记录 peer_reviewed 字段。所据文本为出版方 PDF 抽取（含期刊排版页眉 "PLOS Genetics | https://doi.org/10.1371/journal.pgen.1009363" 与 Received 7 July 2020 / Accepted 12 January 2021 的时间戳），可确认是最终出版版本（Published 25 February 2021）。PLOS Genetics 期刊的同行评审类型为开放评审（Open Peer Review），但正文中未明确声明。全文未提及预印本、勘误、更正或后续版本更新信息。

DeepSeek
