# 复杂遗传位点中功能调控元件的内源性精细定位与优先级排序（*Cell Genomics*，2025）
证据基础：全文（*Cell Genomics*，2025；DOI: 10.1016/j.xgen.2025.100982，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 致谢里的基金名称与编号是空的

`Acknowledgments` 一节写"The work was supported by grants from the following institutions: the ( and to M.J.L. and to D.H.), the National Key Research and Development Program of China (2024YFC2707700 to M.J.L.), the ( to M.J.L.), and the (grant number to J.Z.)."。四段括注里，三段只剩括号与"to M.J.L."，基金名称与编号全部缺失；只有国家重点研发计划的"2024YFC2707700"是完整的。这不是排版小疵：资助声明是期刊的强制项，也是读者判断利益关系与机构支持的依据。三个空缺位置原本应当是基金委项目号、省级项目号之类的信息，在 PMC 的 HTML 里被清空了，读者无从得知这几项资助是什么。对一项使用大规模单细胞多组学测序、耗资可观的实验研究，资助信息的缺失尤其刺眼。

### 术语拼写错误出现在核心概念上

`perturbGene` 是本文自造的词，用来指"被扰动后表达发生变化的基因"。正文中它有两种拼法并存："perturbable gene (perturbGene)"与"pertubGenes"（`Fig. 2A`、`Fig. 3K` 的图注都写"pertubGene"），少了一个 r。核心概念在自造阶段就出现两种拼写，会让检索与引用产生歧义。同类问题还有：`pubic HAP1 cells`（应为 public，出现在"By profiling classical epigenetic marks in engineered or pubic HAP1 cells"）、`TMRT112` 与 `TRMT112` 并存（`Fig. 2D` 的图注写"promoter of PRDX5 and TMRT112"，正文写"both eCREs the decreased expression of the two genes"与"TRMT112"）、以及正文那句"RT-qPCR validated that both eCREs the decreased expression of the two genes"，中间缺了动词，读者只能猜是"decreased"还是"altered"。

### 百分比的分布没有统一交代

结果一节的百分比密集出现："Over 62% (51/81) of the investigated pLD signals contained at least one significant causal eCRE"、"41.1% contained multiple (2–6) causal eCREs"、"45.1% of pLD signals targeted multiple perturbGenes"、"In 17.6% of cases, the perturbGene was the nearest gene, 60.8% were distal, and 21.6% included both"、"33.3% of the total significant pLD signals incorporated ≥2 causal eCREs targeting the same gene(s)"、"7.8% of pLD signals had multiple causal eCREs regulating distinct target genes"、"Among single-causal patterns, some are only associated with the nearest gene (15.6% of the total significant pLD signals)"。这些数字的分母时而是 81（全部 pLD 信号），时而是 51（有显著命中的信号），时而未说明。17.6 加 60.8 加 21.6 等于 100.0，说明这一组分母一致；而 41.1% 与 33.3% 两个数字都在描述"多个因果元件"，前者说 41.1% 的信号含 2–6 个因果 eCRE，后者说 33.3% 含至少两个靶向同一基因的因果 eCRE，二者关系需要读者自行推导。

### 有 STAR Methods，也有独立的局限性一节

应当明确肯定两点。其一，方法部分按 Cell Press 的 STAR 结构组织（`STAR★Methods`、`Key resources table`、"see details in the STAR Methods"多处交叉引用），把 eQTL 数据集的样本量（"Geuvadis (445 lymphoblastoid cell samples)"、"BLUEPRINT (190 monocyte samples, 196 neutrophil samples, and 165 CD4+ T cell samples)"、"TwinsUK (523 lymphoblastoid cell samples and 246 whole-blood samples)"）逐一列出，并给了 `Table S1` 到 `Table S15` 共十五张补充表。其二，`Limitations of the study` 单列一节，写了三条：LD 结构与人群异质性导致 pLD LEV 选取可能不全；CRISPRi/a 无法在变异与等位基因层面判定效应，分辨率难以确定；对两种扰动都不敏感的 CRE 会被漏掉。这三条都是实打实的自我限定，比多数论文的"局限性"段落具体。

### 数据可得性只给了一个 GEO 编号

`Data and code availability` 写"All sequencing data are available without restrictions from the Gene Expression Omnibus (GEO) at the NCBI under accession GEO: GSE286226. Any additional information required to reanalyze the data reported in this paper is available from the lead contact upon request."。给了编号是好的，但有一个明显缺口：分析代码。本文的核心分析依赖 Normalisr（扰动-基因关联）、CaVEMaN（因果概率）、4C-seq 处理、Micro-C 与 Hi-C 整合、以及二十种预测方法的调用，这些都没有代码仓库或版本说明。`Resource availability` 只写"All unique/stable reagents generated in this study are available from the lead contact"。对一篇方法学上以"我们建立了一套筛选与优先级排序流程"为卖点的论文，代码不可得意味着别人无法把这套流程复用到自己的位点。

### 结论与图注之间的对应需要读者拼图

`Fig. 2B` 把显著信号分成"单因果"与"多因果"两类，图注只写"(B) Patterns of causal eCREs targeting their perturbGenes in corresponding pLD signals"，而正文用 15.6%、31.4%、11.8%、33.3%、7.8% 五个数字描述五个子类。五个数字分别对应图 B 的哪一部分，正文没有编号提示，图注也没有。读者要理解"多因果占 41.1%"这个总数是如何由 33.3% 与 7.8% 合成的，必须自己回到图上去数。类似的问题在 `Fig. 6A` 的四象限划分里也有：正文写"for the pairs whose gene expression was unexpectedly up-regulated via CRISPRi perturbations (groups I and IV)"，而组的编号与方向的对应关系只在图里。

### 引用与叙述的密度不均

引言部分信息量最大，把 MPRA、碱基编辑、tiling screen、单细胞 Perturb-seq 四条技术路线的局限逐条讲清，并明确自己的定位（"current studies rely heavily on prior knowledge ... and employ solely a single type of CRISPR perturbation"）。讨论部分则明显松散，出现了几处只有半句的段落：一处以"We expect that incorporating mu"结束，一处以"could further unravel the 'missin"结束，两处都被截断在单词中间。这说明这篇 HTML 文本在转换时发生了截断，也说明该文的某些段落本身就没有写完。对读者而言，这几处的缺失使讨论的后半部分无法完整阅读，而这些位置恰恰是作者谈"未来方向"与"missing heritability"的地方。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，没有页码、没有期刊页眉页脚，也没有出版方的图版位置信息，因此无法从版式判断这是出版方定稿还是接收稿；文本中还出现了两处被截断在单词中间的句子（"We expect that incorporating mu"与"could further unravel the 'missin"），以及致谢中三段被清空的基金信息，说明这份 HTML 在转换时丢失了部分内容。正文没有 `Peer review` 小节，末尾只有 `Resource availability`、`Acknowledgments`、`Author contributions`、`Declaration of interests` 与 `## References`，期刊采用开放评审、单盲还是双盲，文本中没有任何交代。正文未见预印本、勘误、更正或版本更新声明，`Declaration of interests` 写"The authors declare no competing interests."。元数据没有 peer_reviewed 记录，也没有随文附出的评审报告，故评审意见是否公开、审稿人是否要求过脱靶评估，均无法核实。

DeepSeek
