# PCGF6 作为转录激活因子经超级增强子依赖的染色质互作调控干细胞多能性（*Protein & cell*，2019）
证据基础：全文（*Protein & cell*，2019；DOI: 10.1007/s13238-019-0629-9，PMC 正文 HTML）

## 第三遍：引文、方法交代与报告规范

### 全文没有一条引文带年份

正文的夹注一律写成 "(Evans and Kaufman,; Martin,)"、"(Ivanova et al.,; Chen et al.,; Kim et al.,)"、"(Jaenisch and Young,; Schuettengruber and Cavalli,; Schuettengruber et al.,)" 这种形式：作者名之后直接是分号，年份位置空着。这不是个别遗漏，而是通篇如此，从 Introduction 到 Discussion 没有一条例外。作者—年份制一旦去掉年份，引文就退化成一组姓氏标签：读者无法判断"Yang et al."指的是哪一年的工作，而这篇文章至少三处关键论证都压在同一个 "Yang et al." 上（引言说 PCGF6 富集于多能性基因启动子、结果部分说 PCGF6 的 ChIP-seq 来自 Yang et al.、方法说数据按 Table S2 下载）。`## REFERENCES` 一节共 46 条，同样只有题目，没有作者、期刊、年份与卷页。也就是说，本文的文献支撑在成品文本里无法解析到任何一篇具体论文。

### 一篇 2019 年的实验论文，没有伦理、资助、利益与数据可得性声明

通篇检索不到 ethical approval、funding、conflict of interest、author contributions 任何一节。本文涉及小鼠胚胎干细胞、pre-iPS 细胞与 293T 细胞，按通行规范应给出动物伦理批件与细胞系来源说明；`## REFERENCES` 之前只有一句 "The online version of this article (10.1007/s13238-019-0629-9) contains supplementary material, which is available to authorized users."，此外再无声明。数据方面更具体：方法节写 "Datasets are available for download from NCBI's Gene Expression Omnibus (GEO, http://www.ncbi.nlm.nih.gov/geo). ChIP-Seq data and relative negative controls were download according to the GEO accession numbers that listed in Table S2."，指的是别人已公开的数据；本文自己产生的 RNA-seq（"Two replicates of RNA-Seq for empty vector control (shEV) and Pcgf6 depletion (shPcgf6) of mESCs"）在可核查范围内没有任何存放编号。一份以转录组为主要证据的论文，其自有数据无处可查，读者只能接受图上的火山图。

### 方法节缺了本文最关键实验的全部参数

"Chromatin immunoprecipitation (ChIP) coupled with quantitative real-time PCR (ChIPqPCR)" 一节的全文是："ChIP was performed as previously described (Lee et al.,). The primers were designed according to PCGF6 peaks or PCGF6/OCT4 shared peaks. Real-time PCR was performed with a LightCycler 480 (Roche) instrument using the SYBR qPCR Master Mix reagents (Vazyme, Q711-00). Differences between samples and controls were calculated based on the 2-∆CT method and normalized to Input. Measurements were performed in triplicate. Primers used are listed in Table S1."。没有细胞数、没有交联时间与浓度、没有抗体用量、没有阴性对照位点、没有阳性对照位点，也没有说明归一化到 Input 时如何扣除 IgG。Fig. 4I 与 4J 是"OCT4 撤离后 PCGF6 在 Ccnd3 与 Polr3gl 位点信号下降"这一因果推断的唯一直接证据，而支撑它的方法只有上面这几句。

### 抗体名称与细胞周期图的标注互相打架

"Total Protein extract preparation and Western blot analysis" 一节写 "samples identified by Western blot with a RING6A antibody (Abcam, ab200038), OCT4 antibody (Santa Cruz, sc5279), SOX2 antibody (Stemgent, 09-0024), NANOG antibody (Bethyl, A300-397A). TUBULIN antibody (Abcam, ab6046) and β-actin antibody (Sigma, A5441) were used as the loading control in this study."。"RING6A" 这个名称在全文其余部分从未出现过，文中一律称 PCGF6，也没有一句说明 RING6A 与 PCGF6 是否同一蛋白、该抗体识别的是哪一个表位。另一处矛盾在细胞周期："Cell cycle analysis" 方法写 "stained by the DAPI solution (3 μmol/L DAPI/0.1% Triton X-100 in PBS) for 15 min at room temperature. Cells were analyzed by flow cytometry (CytoFLEX, Beckman Coulter, US). DAPI signal was collected with the PB450 channel."，只采了一个通道；而 Fig. 6I–6J 的图注写 "Cells were stained by DAPI. Blue, green and red represent the cell stage of G1, S and G2, respectively."。单通道的 DAPI 直方图不可能给出蓝、绿、红三色，除非做了多参数拟合，而方法里没有这一步。这类图注与方法的错位会让读者怀疑整组图是否经过核对。

### 标题说"介导"，讨论说"不清楚"

标题写的是 "PCGF6 regulates stem cell pluripotency as a transcription activator via super-enhancer dependent chromatin interactions"，摘要把结论写成 "we found that PCGF6 activates cell cycle genes by regulating SE-promoter interactions via 3D chromatin"。而 Discussion 里有两句与之正面冲突的话。其一是 "Nevertheless, whether PCGF6 mediates 3D chromatin interaction or functions as a structural factor to maintain the 3D structure is unclear."——即本文自己承认无法区分"主动介导"与"被动维持"。其二是收尾的 "The mechanism how PCGF6 regulates stem cell pluripotency is still not clear, future studies will be required."，而这句话的前一句刚刚写完 "our study for the mechanism of PCGF6 activating transcriptome further consolidates the vital role of PCGF6 in pluripotency network"。同一段内先"巩固"再"仍不清楚"，不是谦辞，而是把两种不同强度的结论并置：实验做到的是"结合与相关性"，标题与摘要写的是"介导"。这种强度不匹配在讨论里留下了自我抵消的痕迹。

### 语言与体例的疏漏集中在结论段

可逐条指出的有："our study aim to elucidate"（主谓不一致）；"Based on the PCGF family member,,"（双逗号，且单数形式与后文"六组 PRC1.1–1.6"不符）；"the study of PCGF6 will shed new light on novel PcG function and provide additional methods to regulate the efficiency of programming"（programming 应为 reprogramming，全文其余处均用 reprogramming）；"These provide a research basis for therapeutic application of pluripotent stem cells"（These 指代不明）；"Pcgf6 showed the highest expression in the murine ESCs, ESC_V26 and ESC_Bruce4, compared to that in other tissues like liver, heart and MEF, etc."（三项之后接 etc.）。这些单看都是笔误，但结论段是全文被引用最多的部分，恰恰是它最不干净。另有一处引用方式值得记录："Pre-iPS cells were constructed in our previous work (Costa et al.,)"——把自己实验室先前的工作写成 "our previous work" 却挂上他人姓氏的引文，读者无法判断这个 pre-iPS 细胞系究竟来自本文作者还是 Costa 等人。

### 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，故无页码、无期刊页眉页脚，无法从版式判断所读是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，不能据此确认评审状态。正文没有任何关于审稿流程、审稿人或编辑决定的说明，期刊采用何种评审类型（开放评审、单盲或未声明）在本篇文本中无从判断。全文未提及预印本、勘误、更正或版本更新；可确认的只有 DOI 10.1007/s13238-019-0629-9 与 2019 年的出版信息。需要说明的是，引文年份全部缺失、参考文献只剩题目这两项可能来自抓取时的字段丢失，但伦理与数据可得性声明缺失、ChIP-qPCR 方法只有一句、Fig. 6I–6J 图注与方法通道数不符三项属于正文内容本身，不因抓取方式而改变。是否存在后续更正，无法核实。

DeepSeek
