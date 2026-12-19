# 乳腺癌原发灶与配对转移淋巴结肿瘤的单细胞图谱（*Nature Communications*，2022）
证据基础：全文（*Nature Communications*，2022；DOI: 10.1038/s41467-022-34581-2）

## 第三遍：写作、报告规范与可复现性

### 三处 T 细胞计数互不衔接

正文与图注给出三个互不对应的分母：全文总细胞数 118,845（Fig. 1 图注"all 118845 cells"）；Fig. 2a 图注写"58,316 T and NK cells grouped into 15 clusters"；TCR 一节写"59,327 immune T cells were captured and 47,803 of them were performed TCR analysis"。

若 58,316 是 T 与 NK 之和，而 59,327 是"免疫 T 细胞"，后者大于前者，逻辑上不成立；若两者统计的是不同层级（一个聚类后、一个捕获时），文本没有交代。47,803 与 59,327 之间的差额 11,524 个细胞去了哪里，也没有说明。这四个数字出现在三处，读者无法据此重建任何一个分析的样本构成。每份样本的细胞数被放进 Supplementary data 2，正文一处未引，等于把唯一能解开这组数字的材料留在了图外。

### 差异表达的阈值在同一篇文章里改过一次

多数火山图使用"P value < 0.05, log2 (fold change) ≥ 0.5"，包括 Fig. 2f（CD4-C6-CXCL13）、Fig. 2l（cluster 2 vs 3）、Fig. 5e（DC-C3-LAMP3）、Fig. 5j（巨噬细胞）、Fig. 7c（患者 8 恶性细胞）。但"matched T cells"两组（Fig. 4c、Fig. 4e）改用"log2 (fold change) ≥ 0.25"。

阈值放宽一倍的方向值得注意：正是这两张图给出了全文最大的基因计数——matched CD8 T 中 128 个下调、63 个上调，matched Tconv 中 460 个下调、21 个上调。作者没有解释为何在这两处放松阈值，也没有给出按 0.5 阈值重算的结果作对照。阈值决定了通路富集分析的输入基因集，因此"T 细胞活化通路在转移灶下调"这一通路结论对阈值的敏感性是可检验却未被检验的。

### 图注里的检验方法与方法节互相打架

三处可以直接对照。其一，相关性分析：方法节写"For correlation analysis, gene or signature scores were calculated by applying Spearman's correlation coefficient using the cor function in R"，而 Fig. 6g 图注写"The correlation coefficient and P-value were calculated with two-sided Pearson rank correlation"。"Pearson rank correlation"本身是一个不存在的混合名称（秩相关即 Spearman），两处对同一分析给出了不同答案。

其二，配对性：Fig. 5f 用"unpaired 2-sided t-test"比较同一病人的 PT 与 LNMT。其三，样本层面的比例比较（Fig. 1d、Fig. 5c）只写"two-sided Wilcoxon test"，未说明是配对秩和还是 Mann-Whitney；对 8 对配对样本，这两种检验给出的 P 值不同，而 Fig. 1d 中已有一个 p = 0.076 处在临界位置。

### 图号、缩写与拼写层面的松动

可以逐条指出的有：Fig. 2a 在正文中被引作"Supplementary Fig. a & b"，缺了图序号；"DC-C3-LMAP3"（应为 LAMP3，图注与正文各出现一次）；"PVL-C1-MGS5"（应为 RGS5）；"PLA2GA+ CAF"（漏掉数字 2，与同一段的 PLA2G2A+ 并存）；"exhausted makers"（应为 markers）；"these both clusters"（应为 these two clusters）；γδ T 细胞在图中被标为"CD−GD"，正文却从不使用该标签；样本缩写 LNMT 与图中的 LNM 交替出现，Fig. 1d 图注用 LNM、正文用 LNMT。

这些不是文风问题，而是检索与复现问题：一个读者若按正文去图里找"Supplementary Fig. a & b"，或按"CD−GD"去正文核对亚群定义，都会失败。对一篇以图谱为核心产出的论文，图号与标签就是数据索引本身。

### 空间转录组只覆盖了淋巴结，没有覆盖原发灶

用来证明"取到的细胞确实来自瘤内"的空间转录组，取自 8 位病人中随机 4 位的淋巴结组织，FFPE 样本，Visium，Space Ranger 1.2.0 默认参数。结果写"the ratio of tumor cells was over 50% in all 4 patients and over 75% in 3 of them"，据此得出"suggesting that the samples were from LN metastases"。

这里有两个层级问题。第一，验证对象只是淋巴结一侧；原发灶样本是否含足够瘤细胞，未被同样验证，而"上皮细胞在 PT 富集"这一结论同样依赖取样代表性。第二，空间转录组的结论是组织层面的肿瘤含量，而单细胞分析的组成比例是细胞层面的回收结果，两者不是同一个量；组织里瘤细胞占 50% 以上，并不能排除解离时上皮细胞被系统性低回收。

### 伦理、数据与代码：本文最扎实的一段

伦理信息完整可查：审批号 IRB:KY2019-08，机构为哈尔滨医科大学肿瘤医院伦理委员会，注明"Written informed consent was obtained from all participants"，并写明未提供补偿。数据可得性给出了三个 GEO 编号（单细胞与 VDJ 为 GSE167036，空间转录组为 GSE190811，外部参照为 GSE114727），并附 Source Data；代码同时给出 GitHub 仓库（bio-liucheng/brcasinglecell）与 Zenodo DOI（10.5281/zenodo.7212881）。审稿人复查流程所需的三件套——原始数据、处理数据、分析代码——都已落地，这在同类单细胞论文中属完成度较高的一档。

一处措辞需要更正：方法节写"The study was conducted in accordance with the Declaration of Harbin Medical University complying with all relevant ethical regulations"，"Declaration of"后面接的应是赫尔辛基宣言一类国际文件，大学本身没有同名宣言，此处显系笔误或模板替换残留。对一篇涉及人体组织的研究，这句话的位置恰好是最需要准确的地方。

## 版本与同行评审状态

元数据中没有 peer_reviewed 记录，无法据元数据判定评审类型。所据文本为出版方 PDF：每页带"Nature Communications | (2022)13:6823"页眉与 DOI 页脚"https://doi.org/10.1038/s41467-022-34581-2"，首页含 Received 21 April 2021 与 Accepted 31 October 2022 两项日期，并印有"Check for updates"标识，可确认为排版后的出版版本，而非接收稿。由此可知从投稿到接收约 18 个月。正文含"Reporting summary"一段，指向 Nature Portfolio Reporting Summary，但该文件本身不在本文本内，其内容无法核实。期刊的评审形式在正文中未交代，评审意见与作者答复未见随文发布；正文亦未提及预印本、勘误或版本更新，是否另有更正无法从该 PDF 内确认。

### 无法核实（需补充材料）

58,316、59,327、47,803 三个 T 细胞数各自的统计时点；每份样本的细胞数与质控指标（Supplementary data 2 未在正文引用）；matched T 差异表达改用 0.25 阈值的原因与按 0.5 重算的结果；Fig. 1d 的配对或非配对检验选择；相关性分析究竟用 Spearman 还是 Pearson；TCGA 分析的纯度校正与 HR／CI；IHC 评分方案与盲法；Reporting Summary 的具体条目；是否存在预印本或勘误；同行评审形式与评审报告——正文与可见材料均未提供，本批判无法核实。

DeepSeek
