# 固有淋巴细胞与辅助性 T 细胞由不同的调控机器支撑各自染色质景观（*Frontiers in Immunology*，2023）
证据基础：全文（*Frontiers in Immunology*，2023；DOI: 10.3389/fimmu.2023.1271879）

## 第三遍：可复现性与报告完整性

### 52 项研究怎么选的，文中没有交代

这是一项以公共数据为唯一输入的研究，数据集的选取过程却完全缺席：没有检索式、没有数据库与检索日期、没有纳入与排除标准（物种、分选纯度、测序类型、是否体外极化）、没有流程图、没有说明重复样本如何处理。Supplementary Table 1 列出了 52 项研究的登录号，这解决了"用了哪些"，没有解决"为什么是这些、漏掉了哪些"。对读者而言，最担心的是选择偏倚：若某些实验室的数据被系统性排除，ILC 与 Th 的基因集就会带上实验室特征。方法学上，这类研究应当按系统综述的透明标准报告检索与筛选，本文没有。

### 自定义分析没有代码

流程包含若干非标准步骤：把 bulk 样本投进 Seurat 并用 FindConservedMarkers、"removeBatchEffect" 的 batch 变量构造、以 50 kb 窗口把 OCR 指派给基因、用 min/max 不等式定义 concordant OCR、以及基序富集的背景选择。每一步都可以有多种实现，结果对实现敏感。文中给了工具版本（HISAT2 2.2.1、featureCounts 2.0.3、limma 3.50.3、Seurat 4.3.0、clusterProfiler 4.2.2、Bowtie2 2.4.4、MACS2 2.2.7.1、HOMER 4.10），这是好习惯；但没有一行脚本、没有一个中间结果文件。第三方要复现，必须从头猜实现细节。数据本身是公开的（SRA 登录号齐备），缺的是"怎么算"。

### 数据可得性声明与实际内容不匹配

Data availability statement 写 "The original contributions presented in the study are included in the article/Supplementary Material. Further inquiries can be directed to the corresponding author." 但本文没有"原始贡献"——所有数据都来自公共库，真正的原创产出是基因集列表、OCR 分类与富集结果。这些产出没有以可下载表格形式提供（部分在图与补充表中），也没有版本号。声明的措辞沿用了实验型论文的模板，与本研究的性质不符。

### 统计描述的措辞问题

"Data visualization and statistics" 一节末句写 "P values above 0.05 were considered not significant"，把方向说反了（应为 below）。同一节只给星号体系（*P < 0.05、**P < 0.01、***P < 0.001），没有给精确 P 值、效应量或置信区间。对基序富集与 GO 富集，文中说用双侧超几何检验，但没有说明背景基因集如何取（全基因组？表达基因？OCR 邻近基因？），而背景选择会直接改变富集倍数。

### 术语与排版

全文把 "gene set" 连写为 "geneset"（genesets），这不是标准写法，但在本文内部一致，属风格选择。另一处需谨慎对待的是 "P. value" 这种带句点的写法在全文反复出现，很可能是 HTML 抽取时把斜体 P 与空格转换成了句点，不宜据此判断原稿排版。图注信息量总体充分：每张小图说明比较对象、阈值（如 log2FC > 0.25、P < 0.01、fold change > 1.5）与检验类型，这在纯计算论文中属于较好的一档。

### 资助与利益冲突

利益冲突声明完整："The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest."。资助方面，全文没有独立的 Funding 段落，也没有基金编号；Author Contributions 中 CZ 的贡献包含 "Funding acquisition"，说明存在资助来源但未在正文披露。

## 版本与同行评审状态

所据文本为 PMC 全文 HTML 形态，对应 Frontiers in Immunology 的期刊版本，含 Abstract、Introduction、Results、Discussion、Materials and methods、Data availability statement、Author contributions、Conflict of interest、Supplementary material 各节。文本不含投稿与接收日期，也不含随文公开的评审意见、作者回复或交互式评审记录，外审轮次与审稿人身份无法核实。Frontiers 部分文章会公开 review history，本文本是否对应公开版本、是否存在预印本、发表后有无更正或撤稿，均无法从本文本判断。可以确认的只有：数据来源全部为公共库并给出登录号，分析工具版本齐备，代码未公开。

DeepSeek
