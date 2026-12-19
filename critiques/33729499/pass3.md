# 用重复测量评估全基因组 DNA 甲基化在吸烟与肺癌风险之间的作用（*International journal of epidemiology*，2021）
证据基础：全文（*International Journal of epidemiology*，2021；DOI: 10.1093/ije/dyab044，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### Table 3 的表注与表内数字彼此不自洽

Table 3 的脚注 a 写"Coefficient when DNA methylation beta-value changes from 0 to 1"，而表内系数从 cg23576855 的 −6.805 到 cg19859270 的 −68.254。beta 值被限定在 0 与 1 之间，任何线性模型里"beta 变化 1 个单位"对应的系数都不可能达到 −68；这个量级只可能出现在 logit（M 值）或其它变换后的尺度上。

同一张表的脚注 b 写"Odds ratio of lung cancer per 1% increase of DNA methylation at the site"，OR 从 0.51 到 0.93。若真按 1% 计，一个 beta 值从 0.05 升到 0.06 就对应 7% 到 49% 的风险下降，这个强度在 140 例的病例对照研究里不合常理。

两处合起来说明：表注与表格用了两套互不兼容的尺度，而正文从未交代结果变量究竟是 beta 还是 M 值。读者如果按表注复算，得不到表里的数；如果按表里的数去理解，就得到一组被夸大的效应量。这是本文最容易被下游引用者误读的一处。

### Table 4 里五个位点的相对间接效应置信区间跨过零，正文仍称"14 个位点被识别为中介"

`Mediation effects` 一节写"among which 14 sites were identified"，Table 4 列出这 14 个位点与一个加权评分。逐行看相对间接效应及其区间：cg25845814 是 0.21（−0.01 至 0.47），cg26768182 是 0.22（0.00 至 0.43），cg24797066 是 0.18（−0.05 至 0.37），cg14391737 是 0.18（−0.06 至 0.36），cg03329539 是 0.20（0.00 至 0.41）。

五个位点的区间包含 0，其中三个的下界为负。中介比例本应在 0 与 1 之间，出现负下界说明估计方法没有约束参数空间，也说明这些位点的间接效应与零不可区分。把它们与另外九个并列成"14 个中介"，再汇总成一个 61%（95% CI 0.17–0.97）的加权评分，读者会得到远高于表内证据的确定感。加权评分的区间宽度（0.17 到 0.97）本身也说明这个 61% 几乎没有信息量：它既不能排除两成的中介，也不能排除几乎全部由中介解释。

### 部分"mQTL"是在 1×10⁻⁵ 的门槛下临时认定的

Table 5 的脚注 c 写"P < 1 × 10⁻⁵ for association with the mQTLs as no mQTLs found if smaller P-value was set"，正文在 `Evaluation of putative causal association` 里写"Both cis and trans mQTLs (range 1 to 9 per DNA methylation site) were used as instrumental variables"。

把工具变量的入选门槛放宽到 1×10⁻⁵，等于承认在这 5101 人的 Generation Scotland 子集里，部分位点找不到通过常规阈值的 mQTL，于是降格凑数。被标注的位点包括 cg19859270、cg25845814、cg26768182、cg24797066、cg21911711、cg00475490、cg00045592、cg14391737——恰好是 Table 4 里中介效应最强的那几个。工具越弱，第二步 MR 的零结果越不可信（这一点前文已从功效角度讨论），而在报告层面，把降格认定的工具与通过严格阈值的工具混在同一列"mQTL"里，读者无法分辨哪几个位点的估计建立在脆弱的工具上。

文中确实做了一项值得肯定的敏感性分析：改用 cis-only mQTL 复算（`Supplementary Table S4`），结论不变。但这项分析同样只落在补充材料里，正文只用一句话转述。

### 统计方法整体外包给补充材料，正文无法自评

`Statistical analysis` 的第一句是"All statistical analyses were performed with R (version 3.6.1) or Stata/SE 15.1"，第二句是"A detailed description of the statistical analyses is given in the online Supplementary Material"，第三句把每一套分析用到的数据子集指向 `Supplementary Table S1`。

于是正文缺了一批本该在主文里的要素：LMRSE 的具体形式（聚类单位是个体还是采血批次）、SVA 生成的 12 个代理变量的方差解释比例、细胞构成估计所用的参考面板与方法、中介分析的估计框架（反事实框架的具体实现、是否允许暴露-中介交互）、加权中介评分的权重如何由肺癌效应量导出、以及第一步 MR 用的是哪一批人。这些不是可选的细节：中介分析与 MR 的结论完全依赖它们。

软件版本写了 R 3.6.1 与 Stata/SE 15.1，但没有写任何 R 包的版本；文中提到的 meffil 给了版本（1.1.0），这是全文唯一一处包版本。对一篇以方法学为核心卖点的论文，这样的可复现性偏低。

### 摘要与主文的结果呈现不对称

摘要把结果压缩成两句："The EWAS for smoking in HUNT2 identified associations at 76 DNA methylation sites (P < 5 × 10–8), including 16 novel sites"与"Two-step MR analyses showed evidence for a causal effect of smoking on DNA methylation but no evidence for a causal link between DNA methylation and the risk of lung cancer"。

主文里有三组数字在摘要中消失：肺癌 EWAS 的 50（HUNT2）与 18（HUNT3）、两批之间的 17 个重叠、以及第一步 MR 的 11 个名义显著位点（76 个位点里 11 个 P < 0.05）。前两组决定了肺癌那部分证据的稳定性，后一个数字是"因果效应"这句摘要的唯一依据。摘要的另一处省略是中介分析的 61%，这个数在正文里被当作主要结果之一，摘要一字未提。

`Key Messages` 里的四条信息更值得注意，因为它们常被数据库单独索引："This is the first study to apply repeated measurements of DNA methylation in blood analysed by MethylationEPIC BeadChip (850K)"。这条以"首次"开头的句子进入索引后，会脱离正文里"41 个位点复现 450K 结果、16 个新位点中 13 个无基因注释"的语境。

### 术语、缩写与图表的自明性

`DNAm` 与 `DNA methylation` 在表格与正文里交替出现，Table 2、3、4 的表头用 `DNAm sites`，正文用全称。`LMRSE` 首次出现时写作"a less computationally intensive strategy with cluster-robust standard errors (LMRSE)"，把一个缩写的展开与一个方法名混在一句里，读者无法判断 LMRSE 是哪几个词的缩写。`pyrs` 在吸烟表型定义处首次出现为"pack-years (pyrs)"，此后一直用缩写。

Figure 1 是研究设计的流程图，图注只有一句"Study design of the nested case-control study from the Trøndelag Health Study (HUNT)"。从 280 人、560 份样本到 QC 后的 542 份，中间剔除了 18 份，剔除原因写在补充材料里；流程图没有给出任何一格的数字，也没有给出病例与对照在各阶段的留存。以"巢式病例对照"为设计核心的论文，这张图本应承担全部筛选数字。

Figure 5 的图注写"The 11 sites with P < 0.05 in MR analysis are labelled"，把"未校正的 P < 0.05"直接写进图注，等于把多重比较问题印在图上。

值得肯定的是资助与利益冲突两节：`Funding` 逐项列出项目号并明确写"The funders had no role in study design, data collection and analysis, decision to publish or preparation of the manuscript"，`Conflict of Interest` 写"None declared"，`Author Contributions` 用缩写交代了检索、设计、实验、统计与写作的分工。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法据版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段；正文未附审稿历史、评审报告或编辑姓名，*International journal of epidemiology* 采用何种评审模式在本文中没有交代。是否存在预印本、勘误、更正或版本更新，正文一字未提。可确认的是 DOI 10.1093/ije/dyab044、HUNT 的伦理批号 REK 2015/78、以及 `Supplementary Data`（Table S1–S4、Figure S1–S6）的存在；其余版本信息无法核实。

DeepSeek
