# 中枢神经系统孤立性纤维性肿瘤的分子图谱、亚型与治疗脆弱性（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-63039-4）

## 第三遍：写作、报告规范与可复现性

### 观察性研究缺一张样本流程图

按 STROBE 的要求，队列研究应给出从筛到纳入再到各分析集的流程图与排除理由。本文的实际路径是：197 份标本 → 189 例入组 → 94 例 WGS / 92 例 RNA-seq（96 例送检、剔 4 例低质量）→ 88 例进入去卷积 → 7 例 snRNA-seq → 3（或 4、或 6）例空间。这条路径在正文中被拆成四段叙述，每段的数字口径不同（见第一遍），而 Figure 1A 只给了一张"样本数量总览"的示意图，没有排除原因、没有各数据集的重叠关系（94 例 WGS 中有多少同时做了 RNA-seq，文中始终没有一处说明）。读者因此无法判断"189 例"是并集、交集还是某种加权。

### 术语在正文与图注之间漂移

融合亚型的写法不统一：Results 首段与 RNA-seq 一节写 RD-CCD1、RD-SH2，讨论第一段却写成 "RC-CCD1"；NAB2 的结构域被定义为 EBD、NCD2、RD，STAT6 为 CCD1、DBD、SH2、TAD，缩写体系本身清楚，但 RC 这一写法在全文找不到定义。细胞标志物同样如此：正文写 SFT_Classical 表达 "CD34, CD44, ALDH1L1, and ENG"，Figure 3C 的图注写 "CD34, CD44, ALDH1A1 and ENG"——ALDH1L1 与 ALDH1A1 是两个不同的基因。Figure 5F 的图注出现 "E26,0" 这一明显笔误（应为 E260）。这类不一致对一篇以分子分型为核心的文章不是小事：读者按图注去核对标志物会得到不同结论。

### 统计报告以星号为主，缺区间与效应量

全篇的比较几乎都以 * 至 **** 呈现，没有一处给出精确 P 值、效应量或置信区间。对 IC50（Figure 5E，n = 13，tucatinib n = 6）这种连续估计，不给 95% CI 就无法判断药物间排序是否稳定；对 H-score（Figure 1E）这种半定量评分，不给个体点与分布就无法判断 t 检验的前提是否成立。DEG 的阈值写"p < 0.05 且 |log2FoldChange| > 0.58"，这是未做 FDR 的原始 P 值，与同文其他位置使用的 FDR 校正（DESeq2 火山图、GSVA 的 Bonferroni）口径不一。Methods 明确写"Unless otherwise stated, Student's t-tests were performed"，而实际图注里 Wilcoxon、卡方、ANOVA 交替出现，"otherwise stated"的边界因此非常模糊。

### 单细胞与空间部分缺可复现的最小参数集

snRNA-seq 给了平台（Singleron）、核数（58,847）、整合工具（scVI）与聚类软件（scanpy/Seurat），但没有给每个样本的核数、doublet 去除方法、环境 RNA（ambient RNA）处理、线粒体基因比例阈值、以及五个细胞状态的命名依据（marker 列表只在补充图）。空间部分给了 Visium HD 的捕获区尺寸（6.5 × 6.5 mm）、探针覆盖基因数（约 18,000）与成像倍率，但 Figure 4B 写"Staining was performed in three independent replicates"——这里的"三次独立重复"是同一张切片的三次染色，还是三张连续切片，直接决定区域对应关系是否可复现，文中没有说明。

### 数据可得性做到了本领域的高标准，但代码缺席

Data availability 一节写得相当完整：自产测序数据存入 GSA-Human（HRA008581），说明了受控访问的理由（人类遗传资源管理规定与知情同意条款）、申请流程、伦理文件与数据转让协议要求、审批时限（十个工作日）与凭证有效期（一年）；外部数据给了 GTEx 的 dbGaP 号（phs000424.v8.p2）与两套脑膜瘤数据的 GEO 号（GSE136661、GSE189672）；并声明 Source Data 随文提供。这在同类文章中属于上乘。缺的是分析代码：NMF 分型、BayesPrism 去卷积、scVelo 速度、Visium HD 处理流程均只有软件名与版本，没有脚本或容器，第三方难以逐图复算。

### 伦理与利益冲突披露清楚，有一处措辞需要解释

三家医院的 IRB 批号齐全（天坛 KY 2024-278-01、皖南医专一附院 2024 年第 15 号、三博 SBNK-YJ-2024-019-01），并写明所有参与者签署书面知情同意、未获报酬；Competing interests 声明无利益冲突；Author contributions 分工具体到实验类型，符合 Nature 系列要求。唯一需要解释的是"Sex and gender were not considered in this study"这一句：作为声明它可以接受，但既然 Figure 2I–K、Figure 4C 都在做亚组比较，读者会想知道性别是否已在多变量模型中作为协变量处理，还是完全未采集。

## 版本与同行评审状态

本文本取自 PMC 全文 HTML，对应 *Nature Communications* 的在线版本（DOI: 10.1038/s41467-025-63039-4），含 Nature 系列标准的 Reporting summary、Source data、Supplementary information、Author contributions、Data availability、Competing interests 与 Peer review information 各栏。与多数期刊不同，本文的评审信息是可核实的：Peer review information 明确写出审稿人姓名（Ryohei Katayama、Tony Wang，后者与 Connor Kinslow 共同审稿），并声明"A peer review file is available"，说明该刊已公开评审文件。但评审文件的正文、轮次与作者回复不在本文本内，具体意见内容无法核实。是否为预印本、有无更正（Correction）或编辑关注声明，文本中没有任何记录，无法核实。期刊分区与影响因子不在文本内，无法核实。

DeepSeek
