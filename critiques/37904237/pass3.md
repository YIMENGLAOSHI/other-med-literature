# 黑色素瘤细胞中增强子破坏景观与功能筛选（*Genome Biology*，2023）
证据基础：全文（*Genome Biology*，2023；24:248；DOI: 10.1186/s13059-023-03087-5）

## 第三遍：写作、报告规范与可复现性

### 动物实验报告与 ARRIVE 2.0

本文包含 CDX 小鼠实验（"n=7 mice" 皮下注射 A375-KRAB 细胞），但没有遵循 ARRIVE 2.0 指南的关键项：(1) 样本量估算依据——n=7 是惯例还是功效分析结果？(2) 随机化方法——小鼠如何分配到对照组 vs E_349 抑制组？(3) 盲法——测量肿瘤体积和重量时是否设盲？(4) humane endpoint——"euthanasia of the mice"的具体执行标准（肿瘤最大尺寸、体重下降比例等）；(5) 性别——只写"5-week-old female nude mice"，说明选用雌性的依据（性激素对黑色素瘤的影响？）；(6) 饲养条件——未提及饲养密度、光照周期、温度湿度控制。这些是 Genome Biology 要求的动物实验报告最低标准。

### CRISPRi 筛选的可复现性缺口

sgRNA 库设计中，"intersected tiling strategy"每 100 bp bin 选一个 best sgRNA——Methods 给出了 FlashFry 作为评分工具，但没有报告 FlashFry 的版本、具体评分阈值、以及 sgRNAs off-target 的过滤标准。CRISPRi screen 声称做了"two independent replicates"，但 Methods 只说"Two replicates of day 0 group and day 21 group were sequenced"——这是生物重复还是技术重复？每个重复的测序深度（reads per sample）、去重后可用 reads 数、以及两组重复间的相关系数（r > 0.9 是 Fig. S2b 的结果，但这个图在 PDF 抽取中无法查看）。MAGeCK-RRA 的 enhancer-level 分析脚本没有公开——GitHub 仓库（如果有的话）只提供原始 sgRNA counts 还是完整的 pipeline？

### HiChIP 方法的细节缺失

HiChIP 使用 H3K27ac 抗体（Abcam ab4729, 8 μl）和 FitHiChIP pipeline（"default settings"）。但 FitHiChIP 有多个关键参数会显著影响 loop 检测结果：(1) 是否使用 peak-based 模式（Bias 校正）；(2) 最小 loop 距离设为 20 kb、最大 2 Mb 的依据；(3) 显著性阈值（q-value）。Methods 写"detected a total of 121,775 loops, of which 68,998 loops contain valid Enhancer-Promoter pairs"——但 121,775 这个数字是用什么阈值得到的？如果阈值从 0.01 调到 0.001，loop 数量可能变化 10 倍以上。Target gene 注释用了"promoters defined as 20 kb upstream and 5 kb downstream"vs "enhancers co-defined by H3K27ac, H3K4me1, ATAC-seq signals"——这两个定义来源不同（前者是任意的 TSS flanking，后者是公开 ChIP-seq），且 enhancer core region 的最终边界如何确定？

### 图表中关键数值的隐藏

Fig. 5e（MEF2A 生存分析）写"p-value = 0.0013, Kaplan-Meier estimate"——但没有给出 MEF2A 高/低表达组的划分阈值（median? tercile? cut-off 来自什么方法？）、两组的患者数量、HR 值和 95% CI。Fig. 5m（CDX 肿瘤重量）显示 "p-value < 0.01"，但没有给出具体的两组均值±标准差、t 值、自由度。所有 Western blot 的"all p-value < 0.001"都没有显示具体统计方法和重复数。对于一篇发表在 Genome Biology 的文章，生存分析的统计细节和 Western blot 的定量数据应该被完整报告，而不是压缩为一个星号。

### 数据可得性声明的实质程度

作者在 Data availability 部分声称：(1) WGS mutation calls deposited 在 ICGC（但 PDF 文本中无法确认 accession numbers）；(2) CRISPRi screening data、HiChIP data、4C-seq data deposited 在 GEO（同样 accession numbers 未在抽取文本中显示）；(3) Code availability 写"Source data and R code for statistical analysis in this study are available in https://github.com/..."——但 URL 在 PDF 抽取中被截断。原始 sgRNA library 的 9981 条序列、HiChIP 的 raw reads、4C 的 raw data、所有统计分析的 R code——这些是否真的公开在上述位置？PDF 文本无法核实。

### 术语一致性

"enhancer E_349"的坐标在不同段落中写法不同："GRCh37/hg19 chr15: 99,982,353–99,983,277"是 core region（约 925 bp），但 HRR 的范围可能更大。作者在 Fig. 5b 中显示 E_349 overlaps a DEL-HRR，但没有给出这个 HRR 的具体坐标——读者无法判断 enhancer core 和 HRR 的实际重叠比例。类似地，E_156 的坐标在 "chr10: 89,986,509–89,987,396"（约 887 bp），但 HRR 范围不明。

### 无法核实（需补充材料）

Fig. S2b 的 scatter plot（两组重复间的 r > 0.9 相关）；所有 GEO/ICGC accession numbers 的具体值；FitHiChIP 使用的具体参数（peak-based mode、q-value threshold、min/max distance）；生存分析中 MEF2A 表达组的划分阈值和患者数量；Western blot 的定量数据（灰度分析值、每个实验 n=?）；CDX 实验中"5-week-old female nude mice"随机化分配方法；sgRNA library 的完整序列（9981 条）；GitHub 仓库的完整 URL 和 commit hash。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段。所据文本来自 Springer Nature 出版方 PDF（含期刊排版页眉、Springer Nature 版权声明、接稿日期"Received: 19 January 2023 Accepted: 31 May 2023"，确认是出版版本）。*Genome Biology* 采用双盲同行评审模式，通常有 2-3 位外审专家，但 PDF 文本中未记录具体评审流程或是否有修订历史。未发现勘误、更正或版本更新的痕迹。

DeepSeek
