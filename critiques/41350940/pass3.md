# IGF2BP3 识别 m6A 调控小鼠精子发生中的组蛋白—鱼精蛋白替换（The EMBO Journal，2025）
证据基础：全文（The EMBO Journal，2025；DOI: 10.1038/s44318-025-00659-y）

## 第三遍：记录方式、材料公开与文字一致性

### 数据可得性是本文最实在的部分

三点可以逐条核对：一，eCLIP-seq、RNA-seq 与 RNC-seq 已存入 GEO，登录号 GSE256055 明确写出；二，eCLIP 原始数据同时存入国家基因组科学数据中心的 GSA，并给出评审专用链接；三，源数据以 biostudies:S-SCDT-10_1038-S44318-025-00659-y 记录归档。补充数据集 EV1 收录了引物、siRNA 与 shRNA 序列、CRISPR 脱靶位点预测，EV2–EV5 分列靶基因、差异表达、GO 条目与质谱互作蛋白。就公开程度而言，本文明显高于同领域多数论文。

### 试剂与软件清单的格式优势

EMBO Press 要求提交"Reagents and tools table"，本文照此列出了细胞系来源（HEK293T 与 GC-2 均购自 Procell，货号 CL-0005 与 CL-0593）、全部质粒（含 Addgene 编号与本研究新建载体）、四十余项条目中包括三十余种抗体（均带货号）、引物与化学试剂，以及分析软件及其版本与 DOI（cutadapt v4.5、STAR v2.7.10b、HOMER v4.10.0、DESeq2 v1.22.1、R v4.0.3 等）。这张表使第三方能在不联系作者的前提下重建大部分流程，是值得效仿的做法。

### 两套补充材料编号并存

正文同时使用"Expanded View"（Fig. EV1–EV5）与"Appendix Fig. S1–S5"两套体系，引用时混排，例如"（Fig. EV5C,E）""（Appendix Fig. S3G）""（Dataset EV4）"。读者需要在两类文件间反复切换才能把证据拼起来。这类并行编号并不违反规范，但对阅读负担的影响是实在的，尤其在关键论证（如 m6A 位点预测与突变体功能）分散于 Appendix 与 EV 两处时。

### 方法段与正文的不一致

统计节写"GraphPad Prism 5"，试剂与软件表写"GraphPad Prism 9.0"；统计节的方法清单里出现"EMSA"，全文并无电泳迁移率变动实验。另有一处表述需要澄清：细胞系一节写"No cell lines used in this work were listed in the International Cell Line Authentication Committee database"，该数据库收录的是已被确认错认的细胞系，不在其中并不等于完成身份鉴定；文中对 HEK293T 与 GC-2 均未报告 STR 结果。

### 图像定量的记录方式

免疫印迹以"values below each band represent the relative expression levels"标注，量化软件为 ImageJ，但未说明曝光是否处于线性范围、每个面板如何归一化到内参（ACTB、H3、H4、α-Tubulin 在不同面板间交替使用，图注分别注明，这一点写得清楚）。组织学荧光强度以平均强度比较（如 Fig. 7F），未说明是否扣除背景与是否在同一曝光参数下采集。

### 伦理与机构归属

动物程序经南方医科大学动物伦理委员会批准，批号 L2021162 明确给出；饲养条件（SPF、12 小时明暗、20–25 ℃、40–70% 湿度）也写了。但作者单位标注为北京大学药学院，全部小鼠实验在南医大完成，文中未说明两家机构的分工、动物转移或协议关系。研究不涉及人体样本，故无知情同意问题；CRISPR 脱靶位点已通过 Off-Spotter 预测并测序排除（Dataset EV1），这一步做得规范。

## 版本与同行评审状态

所据为 PMC 提供的期刊排版全文，对应 The EMBO Journal 2025 年发表的该文（DOI 10.1038/s44318-025-00659-y），含 Synopsis（要点列表）、Introduction、Results、Discussion、Methods、Ethics approval、Data availability、Author contributions 与 References，属完整研究论文。EMBO Press 自 2023 年起对多数论文公开评审过程文件（Review Process File），但本批判可及的文本中未见该文件，故评审轮次、审稿人身份与各轮修改要点无法核实。文本中没有预印本声明，也未见更正、表达关注或撤稿记录；文末的 source data 归档记录说明源数据已随文提交。可以确认的只有版本形态、章节结构与时间线信息。

DeepSeek
