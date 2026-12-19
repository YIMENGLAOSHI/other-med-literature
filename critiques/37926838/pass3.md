# 细菌群体感应编排纵向互作以塑造口腔生物膜菌群组装（*Microbiome*，2023）
证据基础：全文（*Microbiome*，2023；11:241；DOI: 10.1186/s40168-023-01699-4）

## 第三遍：写作、报告规范与可复现性

### 动物实验报告规范缺失

虽然本文没有动物实验（是体外模型研究），但 Microbiome 期刊要求 ARRIVE 2.0 风格的生物实验报告规范，这包括：样本量估算依据、随机化方法、盲法、排除标准、统计学方法的明确描述。本文在样本量方面——主实验"8 replicates"、干扰实验"3 replicates"——没有说明这两个数字是如何确定的（功效分析？惯例？还是受限于培养条件？）。方法学中没有提到随机化、盲法或排除标准；8 个重复的样本分配到测序 lane 的方式也没有说明。体外模型实验同样遵循"最小充分信息"原则，Microbiome 期刊的作者指南对此有明确要求。

### 宏基因组方法的可复现性缺口

Methods 列出了软件和版本：Trimmomatic v0.36、MEGAHIT v1.2.9、metaProdigal v2.6.3、CD-HIT v4.8.1（阈值 95% identity, 90% coverage）、DIAMOND（BLASTP 阈值 identity ≥30%, coverage ≥50%, e-value ≤1e-5）。这些是可接受的最低限度。但缺失的关键参数包括：MEGAHIT 的 k-mer 范围和最小 contig 长度阈值；metaProdigal 的基因长度下限写了 "minimum length of 100 nt"，但没有说明是否包含重叠基因、是否处理了终止密码子；CD-HIT 的序列长度差异阈值（通常用 -G 选项）；DIAMOND 是否启用了 sensitive 模式；MEGAN LCA 的最小 read 支持数。QS 参考数据库的构建也没有细节——415 个参考蛋白序列的来源是手动整理的还是来自 Bernard et al. 2020 文章的补充材料？如果是前者，这个数据库没有在 GitHub 中公开，他人无法复制。

### 统计报告的细节缺失

全文中几乎看不到具体的统计量和 p 值。Fig. 2E 用 Spearman 关联核心菌属与代谢通路，但图中没有显示 r 值，正文中只给了"Spearman's correlation test was used"一句话。AI-2 干扰实验的 ssANOVA 用 MetaDprof 实现，但 Methods 写"unpaired"——ssANOVA 本身是一种时间序列比较方法，作者没有说明具体的比较模型（比如是否假设组间轨迹平行）、是否做了平滑、平滑参数的选择、多重比较的 FDR 阈值是多少。Fig. 5B 图注提到"gray shaded area indicating the significant time interval"，但没有给出具体的统计阈值。这种"用灰度标记显著区间"的做法，在读者无法从图中读出具体数值的情况下，等于把最关键的证据隐藏起来了。

### 图表自明性不足

Fig. 1（OBMA 模型设计）是整个研究的关键图，但 PDF 抽取后看不到图的具体内容——从图注只能知道它展示了"in vitro modelling design"和"Fig. S2 reference"。Fig. 2C 和 2D 展示了菌属演替，但 Fig. 2C 是 PCA biplot（无法从文本还原坐标），Fig. 2D 是堆叠柱状图（无法从文本还原具体百分比）。Tables 1 和 Table 2 展示了 10 条完整 QS 通路的参考蛋白和所属菌属，但 PDF 抽取后表格格式严重混乱（Table 1 显示成散点式排列，signal、reference protein、mapped genus、role 四列混在一起无法对齐）。这意味着其他研究者如果只靠 PDF 抽取的文本，无法独立检查 Table 1 中 AHK、HAQ、Ethanolamine 等通路的参考蛋白是否真的来自已知的 QS 研究。

### 数据可得性声明的实质程度

作者在 Data availability 部分声称：(1) metagenome 测序数据存入 GenBank SRA（PRJNA983519）；(2) QS 蛋白检索的脚本放在 GitHub（github.com/TaoDing/QS_01）。但脚本仓库是否真的包含 QS 参考数据库（415 个参考蛋白序列）、DIAMOND 的具体命令、CDD 过滤的脚本、以及从 raw reads 到 QS 丰度矩阵的完整 pipeline——PDF 文本中无法核实。SRA 项目 PRJNA983519 是否包含全部 88 个样本（11 天 × 8 重复）也无法从文本确认。数据可得性声明需要的是"可执行性"，而不仅仅是 URL。

### 术语与结论措辞的准确性

"QS network shaped the direction of OBM assembly"这句话的核心动词是"shaped"——在观察性数据中，关联不能等于驱动。作者在 AI-2 干扰实验后，结论升级为"plays a crucial role in shaping OBM assembly"。这个措辞在药理学干预数据的支撑下是合理的，但摘要中"unprecedented longitudinal QS network during OBM assembly and experimentally verified its power in predicting and manipulating the assembling process"——"predicting"这个词需要更精确的限定：作者准确预测的是 Streptococcus 延长、Veillonella 延迟，但"predictable"意味着这一机制是可重复的、可推广的，这一点全文没有证据。

### 无法核实（需补充材料）

Fig. 1、2C、2D、3A/B、4A/B、5A/B 的原始图文件（PNG/SVG 格式），PDF 抽取无法还原其具体数值；Table 1 的完整原始表格格式；QS 参考数据库（415 个蛋白序列）的完整列表；DIAMOND BLASTP 后 CDD 筛选的具体脚本和参数；AI-2 干扰实验的原始 16S 数据是否存入 SRA；GitHub 仓库 TaoDing/QS_01 的具体 commit 和 pipeline 覆盖程度；MetaDprof ssANOVA 的平滑参数、FDR 阈值和具体 p 值；OBMA 模型中混合唾液的 12 个受试者的具体特征（年龄、性别、种族、是否有牙周病、是否有龋齿）。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段。所据文本来自 Springer Nature 出版方 PDF（含期刊排版页眉、Springer Nature 的版权声明和接受日期"Accepted: 16 October 2023"，确认是出版版本）。*Microbiome* 期刊的同行评审模式采用双盲评审，但具体到本文的评审过程（是否有开放评审、是否有审稿意见公开），PDF 文本中没有记录。未发现勘误、更正或版本更新的痕迹。关于"QS 网络驱动口腔生物膜组装"的后续独立验证研究，截至 PDF 中引用的参考文献列表，作者未在同一或后续研究中提供体内证据。

DeepSeek
