# 单细胞 m6A 的异构体表征揭示其在 RNA 监控中的作用（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-60869-0，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 这篇论文有评审信息，这是本批少见的一处

`## Peer review` 写"Nature Communications thanks the anonymous reviewers for their contribution to the peer review of this work. A peer review file is available."。三句话，把该说的都说了：审稿人是匿名的，评审文件随文公开。相比之下，本批其他多数篇目连"是否经过评审"都要靠推测。可确认的是评审类型为匿名（未说明单盲还是双盲），评审文件确实存在但不在本文 HTML 正文里。这一节的存在不改变论文的科学结论，但它让读者至少知道这篇文章经过了外部评审，而不是仅有编辑决定。

### 讨论标题拼错，两个核心缩写在同一篇里两种写法

讨论部分的标题是"Disscussion"，多了一个 s。这不是排版细节：它是全篇唯一一处小节标题出错，而这一节的标题本应是读者最先扫到的位置。更实质的问题是 CMD 与 CDM 混用：正文一律写"CDS-m6A decay (CMD)"、"the CMD mechanism can supervise and degrade the RNAs"，而 `Fig. 7b`、`Fig. 7k` 的图注写"CDM targeted genes"、"CMD non-targeted genes"（同一句里两种拼法并存）。CMD 是本文新引入的自造缩写，读者第一次遇到它正是在 `Fig. 7` 的图注上，拼错会直接影响理解。类似的还有"APROBEC1"（应为 APOBEC1）、"PERN1 spike-in"（同段前文写的是 FEN1）、"The YTHDF1-3, DCP2, UPF1, SMG1, SMG7 knockdown RNA-seq were download form GEO database"里的"download form"（出现了两次）。

### 数据与代码的开放程度高于同类论文

`## Data availability` 把自产数据与全部公共数据集分开列：自产测序存于"GEO dataset under the accession number GSE239765"；用于比对的 m6A 图谱逐一给了编号（GLORI 的 GSE210563、m6A-REF-seq 的 GSE125240、eTAM-seq 的 GSE211303、m6A-SAC-seq 的 GSE162356、m6ACE-seq 的 GSE124509、MAZTER-seq 的 GSE122961、miCLIP 的 GSE63753、m6A-seq 的 GSE29714）；敲低数据给了 GSE134380、GSE143662、GSE86148；CLIP 数据给了 GSE248574、GSE47976；核质分离数据给了 GSE190303；两套 DRS 给了 PRJNA1044456 与 PRJEB40872。`## Code availability` 给了 GitHub 仓库与 Zenodo 的 DOI（"https://github.com/ZJRen9/m6A-isoSC-seq, 10.5281/zenodo.15100885"）。此外"Source data are provided with this paper"与"The original un-cropped images of western blots in this study are provided in the Supplementary Fig. 15"这两句，把源数据与未裁剪的原始印迹都交代了。这一套做法值得作为正面样本记录。

### 统计没有独立小节，检验散落在图注里

全文没有 Statistics 一节。检验方法只在图注里出现："Pearson correlation coefficient and P value based on a two-tailed t test"（`Fig. 1b`）、"P values of two-tailed Wilcoxon tests are indicated"（`Fig. 1h`）、"P value of two-tailed Chi-squared test"（`Fig. 5e`）、"P values of one-tailed Fisher's exact tests"（`Fig. 5g`）。三个问题随之而来。其一，相关系数的显著性用 t 检验是常规做法，但没有说明是否对多重比较校正——`Fig. 4a` 在数千个异构体上逐个算相关，然后报告"516 个显著负相关、25 个显著正相关"，这个 516 与 25 的比例在未校正的情况下无法解释。其二，单尾 Fisher 检验的使用没有说明方向预设（`Fig. 5g`、`Fig. 6f`、`Fig. 6h` 都用单尾）。其三，`Fig. 1b` 的图注写"n = 9380"，但这是突变位点数还是别的单位，没有定义；同样 `Fig. 3b` 的"n = 51,184"也没有说明统计单位是位点、峰还是读段。

### 方法写得足够细，但缺三处关键参数

方法部分给出了可以照做的细节：10x Genomics 3′ 建库用 v3、"310,040,913 150 bp paired-end reads"、ONT 建库用"LSK-110 kit (PCR free)"、"339,434,069 long reads derived from 6917 cells"、直接 RNA 测序用"SQK-RNA002"与"R9.4.1 flow cells"、NMD 抑制用"300 nM of the small molecule NMD inhibitor SMG1i (compound 11j, MedChemExpress, #HY-124719) for 4 h"。缺的是三处：其一，ONT 数据处理的软件与版本（basecalling、比对、UMI 去重各用什么）在正文没有集中交代，只提到用 Illumina 的 barcode 与 UMI 做白名单；其二，C-to-U 突变的判定阈值（最小突变比例、最小覆盖度、如何排除单核苷酸多态）没有给；其三，"After filtering out all the C-to-U mutations that could also be induced by transfecting YTHlacking APOBEC1"这一步里的 YTH-lacking 对照做了几次、用什么方式扣除，也没有说清。这三处决定了 199,227 与 122,110 这两个位点数的可重复性。

### 图注承担了过多信息，正文与图注有重复也有缺口

`Fig. 1`、`Fig. 2`、`Fig. 3` 的图注都写得很长，把每个面板的处理条件、统计方法与 n 值都塞了进去，这是好习惯；但正文对这些面板的描述常常只重复图注的第一句。例如 `Fig. 2h` 的图注定义了"甲基化细胞"，而正文在用到这个定义时没有再次提示，读者若跳过图注就会误以为"甲基化"是直接测量的。`Fig. 6a` 的图注写"River plot comparing the compositions of transcripts between HMIs (n = 507) and LMIs (n = 354) in HeLa"，而正文对应的句子只说"the HMIs had significantly higher proportions of the isoforms that are targets of nonsense-mediated mRNA decay (NMD), non-coding isoforms of protein-coding genes (non-coding RNAs), and the isoforms with retained introns"，没有给这三类的具体比例，读者必须回到图注与图中去找。

### 共同一作五人，贡献描述用了缩写

文首写"These authors contributed equally: Zhijun Ren, Jialiang He, Xiang Huang, Yan Gao, Chuanchuan Wei"，五位共同第一作者。`## Author contributions` 写"Y.C., J.W. and L.L designed and supervised the project; X.H. performed the experiments with the help from C.W., J.Z., F.W., Q.Z., N.C. and X.S.; Z.R., J.H. and Y.G. performed the data analyses with the help from W.G. and Z.W.; J.W., Z.R., Y.C. and L.L. wrote the manuscript with input from all authors."。这段分工是清楚的（谁做实验、谁做分析、谁写作），比多数论文的模板式描述要好；但它与五位共同一作的对应关系需要读者自己拼：X.H. 做实验，Z.R.、J.H.、Y.G. 做分析，C.W. 辅助实验。文首只给英文全名，贡献段只给缩写，两处之间没有映射表。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，没有页码、没有期刊页眉页脚，也没有出版方的分栏与图版位置信息，因此无法从版式判断这是出版方定稿还是接收稿。正文有 `## Peer review` 小节，写"Nature Communications thanks the anonymous reviewers for their contribution to the peer review of this work. A peer review file is available."，可确认采用了匿名评审且评审文件随文提供，但是单盲还是双盲文本中没有说明。正文另有 `Reporting summary` 一句"Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article"，说明存在结构化的报告清单，清单本身不在 HTML 正文中。正文未见预印本、勘误、更正或版本更新声明；`## Competing interests` 写"The authors declare no competing interests."。元数据没有 peer_reviewed 字段，但正文的评审小节已足以确认其经过同行评审；评审意见的具体内容因评审文件不在正文内，无法核实。

DeepSeek
