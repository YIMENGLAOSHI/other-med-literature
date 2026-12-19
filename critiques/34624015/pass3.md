# 葡萄糖胺引发的独特细胞壁合成反应决定致病相关真菌细胞分化（*PLoS Genetics*，2021）
证据基础：全文（*PLoS Genetics*，2021;17(10):e1009817；DOI: 10.1371/journal.pgen.1009817）

## 第三遍：写作、报告规范与可复现性

### 统计节列出的检验覆盖不了正文用到的检验

"Statistical analyses" 一节只写了两件事：用 "two-tailed Student's t-test" 比较壁厚与转录水平，用 "Fisher's exact test" 比较两个基因集；软件写 "R version 3.4.2"，显著性定义为 "A two-sided P < 0.05 ... and P < 0.001 was considered very significant"。但正文与图注还用了 Wilcoxon signed-rank（Fig. 1B）、Spearman（Fig. 2E、S5C）、以及 Pearson（正文 "r = 0.90, P = 5.69 × 10−12, Pearson correlation analysis"）。统计节没有提这三种，读者只能自己从图注里翻。更不一致的是 S5C：图注写 "Spearman's rank correlation analysis"，正文同一处写 "Pearson correlation analysis"，方法与结果的对应关系在此断开。DEseq2、DPGP、MeCAT 之类工具的版本（DESeq2 在方法节给了 v1.16.1，其余未给）也没有逐项列出。Motif 分析的软件写作 "Soft MeMe (version 5.1.1)"，其中的 "MeMe" 应为 MEME，这类笔误出现在方法节会让读者怀疑参数转录的准确性。

### 重复次数散落在图注里，正文一次都不提

Fig. 2J、3C、5A、5B、6B 的图注写 "six independent experiments"；Fig. 4G 写 "three independent experiments"；S3C 写 "four independent experiments"；磷酸化蛋白质组写 "three biological repeats"。Results 全文没有任何一处交代这些数字，读者必须逐图注拼出每张图的证据量。对形态学图更明显：Fig. 2I、3I、4I、6C 只给"每条件 100 个细胞"，不给独立制样次数；Fig. 6D 写 "At least ﬁve independent transformants were evaluated ... with two of them shown"，图里只有两个转化子，读者看到的是五分之一。这类"方法节给原则、图注给数字、正文不给"的三层结构，使全文的可核查性高度依赖图注排版是否完整。

### 交叉引用有两处指向错误的面板

在论证"细胞壁过程是 GIF 的核心"时，正文先写 "GO enrichment analysis explored multiple GO terms ... (Fig 2C)"，随后又写 "This idea was supported by the aforementioned GO analysis (Fig 2D)"。查 Fig. 2 的图注，C 面板是 "Expression patterns of genes belonging to group 1"，D 面板才是 GO 富集。第一次引用指错了面板。同一段还有 "Figs 2G and S3A" 之后接 Fig. 2G 图注 "The induction of Cryptococcus published cell wall biosynthetic genes upon stimulation by mating cue or GlcN"——"published"在此疑为 "predicted" 或 "annotated" 之误，因为图注并未说明这些基因来自哪篇文献的清单。对一篇以"整合两套系统筛选"为方法卖点的文章，面板指代的准确性直接关系到读者能否复核筛选逻辑。

### 关键评分指标的定义只在补充图注里

全文的核心表型指标是 "GIF robustness"，Fig. 2E 的相关分析、Fig. 5D 的 24 个转录因子筛选、S2B 的 129 个激酶突变体评分都以它为因变量。但这个指标怎么打分，正文明文没有任何定义；唯一的说明在 S2 的图注："The mini-colonies exhibited heterogeneity in filamentation and the strength of GIF was reflected by the filamentous incidence in mini-colonies"。这是一个"半定量"评分（图注写 "semiquantitative phenotypic evaluation"），既无分级标准，也无两人独立评分与一致性检验。一个支撑两处大规模筛选的因变量，其操作定义只出现在补充材料的一行图注里，这是报告规范上的实质缺陷，而不是排版瑕疵。

### 措辞：'unique' 与 'conserved' 在同一段里互相拉扯

摘要写 "a unique cellular response"、"an unprecedented and conserved cell wall biosynthesis-dependent fungal differentiation commitment mechanism"；讨论又承认 "In C. neoformans, Mpk1 MAPK signaling is the core pathway for cell wall adaptation to chemical and physical challenges from hosts and the environment"。也就是说，Mpk1/CWI 通路本身是已知且保守的，本文的新意在于"细胞壁反应决定 GIF 这一环节"。把 "unique" 放在"细胞壁合成反应"上可以，放在整条通路上则与所引文献相抵。同样，"unprecedented" 与讨论中"我们与既往研究一致"（对 Crz1 作用的描述："Crz1 was shown to activate GIF but to be not engaged in mating filamentation"）并列时，读者会怀疑作者对自己贡献边界的估计是否过宽。

### 可复现性：材料清单是本文最强的一环

S7 Table 列全部菌株，S8 Table 列全部引物（含 qRT-PCR 与定点突变引物），RNA-seq 存于 GEO（GSE146435），磷酸化蛋白质组存于 ProteomeXchange/PRIDE（PXD018015），作者贡献按 CRediT 分类齐全（Conceptualization 至 Writing – original draft 共 14 项），资助方列了六项并声明 "The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript"，无利益冲突。构建方法（TRACE）、突变体确认（诊断 PCR 加 qRT-PCR）、TEM 的固定与包埋流程、FACS 的分选门限（各取 10%）都写到了可复做的程度。这一节应当被明确记为优点：本文的可复现性明显高于同期刊同类论文的中位水平，缺的不是材料，而是"材料与主张之间的对应说明"。

### 无法核实（需补充材料）

GIF robustness 的分级标准与评分者一致性；Fig. 6D 中另外三个转化子的表型；MeCAT/DPGP 等工具的版本与参数；S5C 图注与正文的相关系数方法究竟哪一个正确；Fig. 2G 中"published"所指的基因清单来源；TEM 每条件的独立制样次数；两处 GO 面板引用的正确指代——正文与可见图注均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 peer_reviewed 记录。所据文本为出版方 PDF：页脚为 "PLOS Genetics | https://doi.org/10.1371/journal.pgen.1009817 October 8, 2021"，每页标页码 "1 / 27" 至 "27 / 27"，首页有 "RESEARCH ARTICLE"、"OPEN ACCESS"、Citation 与 Copyright 栏，并列出 Editor 为 "Joseph Heitman, Duke University Medical Center, UNITED STATES"，可确认为出版版本（version of record）。日期线完整：Received June 4, 2021；Accepted September 9, 2021；Published October 8, 2021。期刊的同行评审类型、以及是否随文公开评审历史，在正文中都没有交代，随文亦未见审稿历史文件；全文未见预印本编号、勘误或版本更新说明。接收与出版相隔不足一个月，是否经历多轮实质修改无法从文本判断。

DeepSeek
