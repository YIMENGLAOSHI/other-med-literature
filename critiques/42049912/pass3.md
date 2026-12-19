# RYBP 调控胚胎干细胞命运决定中 TrxG 与 PcG 组分的选择性基因组结合（*The EMBO Journal*，2026）
证据基础：全文（*The EMBO Journal*，2026；DOI: 10.1038/s44318-026-00788-y，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 文内引文只剩作者姓，年份全部缺失

本批判所据文本中，正文的引用一律呈现为 "(Porcu et al,; Prados et al,)"、"(Okae et al,; Wang et al,)"、"(Ding et al,; Endoh et al,; Rose et al,)" 这样的形式：只有第一作者姓氏加 et al，逗号之后直接是分号或右括号，没有年份，也没有卷期页码。

这可能是抽取环节造成的（EMBO Press 的引文通常以 "Author et al, 2020" 形式出现），也可能是成稿本身未完成文献校对。无论哪种，后果是一样的：读者无法在正文里定位任何一条引用，也无法判断某条论断所依据的是 2017 年的工作还是 2024 年的工作。对一篇引言几乎全部由文献论证构成的机制论文，这个缺失使引言的可核查性归零。

与之形成对照的是，同一份文本里保留了少数完整的出处，例如 Fig. 1G 的 "Data ref: GEO GSE136584, 2020; GSE96107, 2017" 与 "Appendix Table S1"、"Appendix Table S2"。这说明编号与部分标识是保留下来的，唯独作者-年份这一层丢失了。

### 基因名与蛋白名在全文没有区分

按惯例，小鼠基因名应写作首字母大写、其余小写的斜体（Rybp），蛋白名应全大写正体（RYBP）。本文的用法是混合的：Synopsis 写 "enriches PcG component RING1b in condensates"，正文一律写 RING1B；讨论写 "the necessity of RYBP for the aggregation of RING1B"，紧接着又用 Rybp 指基因（"the blastocyst survival … in Pirity et al" 所引的表型实际来自 Rybp 敲除小鼠）。

最典型的一处是讨论里的 "Our previous research also demonstrated that RYBP organizes long-range interactions…"，以及 Fig. 5 与 Fig. 6 的基因型标注 "Rybp+/+"、"Rybp−/−"、"MERVL-GFP_Rybp+/+"——基因型用 Rybp，蛋白与功能叙述用 RYBP，这个区分本身是对的，但 Fig. 1 的 "RYBP-EGFP (R1) mESCs" 与 "Piggybac-WT RYBP_del21 (R7.15) mESCs" 又把构建体名与蛋白名混在一起。

还有一个缩写从未定义：Fig. 1B 写 "IDR analysis for the overlapped partners of WDR5 and RING1B"，讨论写 "RYBP, which is abundant in IDRs"，但全文没有出现 "intrinsically disordered region" 的全称。对一个以相分离为核心论点的论文，IDR 是关键词，应在首次出现处定义。

另一处缩写冲突值得指出：本文用 "ES" 表示 APEX-DNA-seq 的 enrich score（Fig. 3A、3D、5D 的图注 "ES denotes enrich score"），而 ES 在基因集富集分析里是 enrichment score 的通用缩写。同一篇里没有 GSEA，因此不构成实际混淆，但 Fig. 6G 又用了 "Gene set enrichment analysis of the RNA-seq data after doxorubicin treatment"，两种 ES 出现在同一篇文章里，读者需要靠图注去分辨。

### 图注的计量单位有三处说不清

Fig. 1L 写 "Two-tailed Welch's t test; number of foci (from left to right) are 32, 41 and 25"。这里的 32、41、25 是细胞数还是斑点数？同一张图的 Fig. 1M 写的是 "cell numbers (from left to right) are: n = 171, n = 112"，明确是细胞数；而 1L 写 "number of foci"，字面是斑点数。两组比较若以斑点数为 n，则每个细胞内多个斑点之间不独立，问题比以细胞数为 n 更严重。

Fig. 2J 写 "one-tailed Wilcoxon. n values are 2331 for all groups"。2331 是位点数、基因数还是峰数？图注没有说；而下一句解释箱线图的须时又写了 "data points within 1.5 times the interquartile range from the box"，说明作者知道读者需要这些定义，唯独漏掉了 n 指什么。

Fig. 4B、4D 的 "cell numbers are (from left to right): n = 135 cells, n = 117 cells" 与 "n = 33 cells, n = 68 cells" 是清楚的；但同一张图的 Fig. 4F 写 "one-tailed Wilcoxon, n values are 4463 for the two groups"，又回到未定义的状态。同一篇里图注的严谨程度参差，读者需要逐图猜测分母的层级。

### 方法里的公式在排版中丢失了上标

"Criteria for setting the cutoff of APEX-DNA-seq" 一节写 "The cutoff value of 0.2924 was determined based on the inflection point of the fitted cubic polynomial curve (y = 2.42–17.1x + 45 × 2-38.8 × 3). Specifically, the inflection point corresponds to the location where the second derivative equals zero"。

若要存在拐点，这个多项式必须有三次项；按字面 "45 × 2-38.8 × 3" 读，是两个常数相乘相加，与 x 无关。合理的还原应为 45x²−38.8x³，但这是推断，不是原文。方法节里出现一个无法复原的公式，意味着 APEX-DNA-seq 的核心判定步骤不可重复——而这个阈值决定了后续基因组区域被分成 RYBP-WDR5 与 RYBP-WDR5-RING1B 两类的全部结果。

同类问题还有 Fig. 3D 的图注 "A mathematical formula reveals the relationship between the enrich score and the distance from DNA to RYBP puncta"：公式本体在图里，图注不重复，正文也不重复，方法节的版本又残缺，三处都没有一个可用的表达式。

### 报告规范的执行是片段式的

全文没有声明遵循任何报告清单（ARRIVE 不适用，因为不涉及动物；MIQE 适用于 RT-qPCR，未声明）。Methods 的 "Statistical analysis" 一节只有两句："All statistical analyses were conducted using R software (version 3.6.1). The figure legends provide detailed information on the replicates and testing methods used for each figure."

在一个有 20 位作者、包含 IP-MS、APEX 邻近标记、APEX-DNA-seq、ChIP-seq、RNA-seq、FRAP、SIM 成像、3D-FISH、体外液滴、干细胞分化与重编程的论文里，两句话的统计节显然不够。缺的是：样本量如何确定、独立实验的次数、成像定量是否盲法、多重比较如何校正、以及"n = 2"的读数用什么检验。

数据处理软件的版本交代倒是有，且分散在三处：ChIP-seq 用 FastQC v0.11.8、Cutadapt v2.4、Bowtie2 v2.3.5.1、Samtools v1.3.1、MACS2 v2.2.9.1、deepTools v3.3.0；RNA-seq 只写 "quality checking using trim_galore … alignment … using STAR … Htseq-count"，没有任何版本号；引物设计、motif 分析（HOMER v4.11）给了版本。同一篇里两套流程的交代详略不一，RNA-seq 一侧的版本缺失使差异表达分析不可复算。

### 数据可得性列了编号，但没有列出可复算的对象

`## Data availability` 的原句是 "All sequencing files including ChIP-seq and RNA-seq data newly generated in this study were deposited in NCBI's Gene Expression Omnibus (GEO) repository (GSE261485)." 另有 "The source data of this paper are collected in the following database record: biostudies:S-SCDT-10_1038-S44318-026-00788-y"。

有 GEO 编号、有逐图面板的源数据登记，这在本批里属于较规范的一档。缺的是三样：其一，处理后的中间文件（peak 文件、count 矩阵、差异分析结果表），只有原始 fastq 的话，任何人重跑都会因为 MACS2 参数与基因组版本不同而得到不同的 peak 集；其二，APEX-DNA-seq 的原始富集分数表与 FISH 距离表（正文说探针列在 Appendix Table S1，距离数据未见）；其三，分析代码。

还有一点：GSE261485 若包含 ChIP-seq 与 RNA-seq 的全部重复，那么"合并重复后 call peak"这一处理就无法从 GEO 层面复原——因为合并是在本地做的，GEO 里只有分开的原始数据。

### 作者署名与贡献的结构

首页标注 "These authors contributed equally: Chao Wei, Jun Sun, Zhuoyan Liu, Mulan Wang, Jin Tan"，五位共同第一作者；`## Author contributions` 用 CRediT 术语逐一列出 20 位作者的贡献，其中五位承担 "Supervision"（Xue Xiao、Xiaoting Shen、Juan Xia、Junjun Ding、Lili Fan），Junjun Ding 与 Lili Fan 另有 "Funding acquisition" 与 "Project administration"。

五位 Supervision 在 EMBO Press 的体例里通常对应多位通讯作者，但本文文本中没有标出通讯作者（该刊通常在首页以信封符号标注，此处未保留）。读者无法确认稿件责任归属。这一点不影响结论，但影响引用时的责任指认。

### 无法核实（需补充材料）

文内引文的年份与出处（本批文本中全部缺失）；各图 n 的层级与独立实验次数；ChIP-seq 重复间一致性与 IDR 结果；RNA-seq 处理流程的软件版本；APEX-DNA-seq 阈值的原始拟合数据与正确公式；FISH 距离原始表；成像定量的盲法；通讯作者；同行评审的具体形式。以上在正文与可见方法中均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法从版式判断所见是出版方定稿还是接收稿。本文文本中没有出现任何同行评审信息小节——既没有致谢审稿人的段落，也没有"peer review file available"之类的说明，因此该刊是否对本文启用了透明评审（EMBO Press 对部分论文公开评审过程文件）、评审人是具名还是匿名，均无法核实。`## Disclosure and competing interests statement` 只写 "The authors declare no competing interests"，未涉及评审历史。正文、致谢与作者贡献中未见预印本、勘误、更正或版本更新的文字；本文的资助信息在可见文本中以 CRediT 的 "Funding acquisition" 形式出现，未单列基金编号与资助方角色，因此资助来源无法核实。

DeepSeek
