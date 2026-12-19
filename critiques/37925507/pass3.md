# IL-21R-STAT3 信号启动子宫组织驻留 NK 细胞的分化程序以支持妊娠（*Nature Communications*，2023）
证据基础：全文（*Nature Communications*，2023；DOI: 10.1038/s41467-023-42990-0）

## 第三遍：写作、报告规范与可复现性

### 一个小节标题把基因名写错了

正文"Results"的第三个二级标题印作"Caspase 3 inhibition restores spiral artery remodeling in Il21-/- dams"。全文其余各处一律使用 Il21r-/-（受体敲除），Il21 指配体，两者是完全不同的分子。标题里的这个错误不是排版噪声，它把"抑制 caspase 3"与"敲除配体"并置，读者若只读标题会得到错误的实验描述。同一节的图注（Fig. 7）用的是"Il21r-/-+iCasp3"，与标题不一致，而正文段落又与图注一致，三处并存。

### 两组小节的标题与正文互相错位

"Results"里"Il21r deficiency leads to increased incidence of miscarriage and impaired spiral artery remodeling"这一标题出现在其所属正文段落之后，而"Caspase 3 inhibition restores spiral artery remodeling in Il21-/- dams"的标题夹在两段之间，导致两节的正文在 PDF 中交错排列：讲交配组合与吸收率的一段，接的却是讲 Casp3 转录本与活性的另一段。这不是内容错误，但它使读者按线性顺序阅读时无法判断哪一段属于哪一节。全文没有小节编号，唯一的层级线索就是标题位置，位置一乱，逻辑顺序就无从恢复。

### 图注用一串数字代替比较矩阵

Fig. 1c 的图注写"(n = 5 per group; ***P = 0.0002, **P = 0.0013, **P = 0.0074, **P = 0.0059; ***P = 0.0001, *P = 0.0155, ***P = 0.0003, **P = 0.0047, ***P = 0.0007)"——九个 p 值连续排列，没有一处标明对应哪两个时点。Fig. 7d 同理连列四个（**P = 0.0063, *P = 0.0260, ***P = 0.0004, *P = 0.0379）。Fig. 1d 的样本量写作"(n = 3, 5, 5, and 4 per group)"，顺序靠读者自己对应到 virgin、gd6.5、gd8.5、gd11.5。

图注还出现跨图引用错位：Fig. 7 的 b 面板写作"caspase 3 activities in WT and Il21r-/- uterine trNK subgroups (5a)"，a 面板写作"in WT and Il21r-/- uterine trNK subgroups (5d)"——括号里的编号指向 Fig. 5 的面板，而本图自身的面板编号是 a 至 j。正文另有一处"a consistent reduction in ribosome-associated features across all subgroups of uterine trNK cells in Il21r-/- dams (Fig. k, and Supplementary Fig. 5f, g)"，其中"Fig. k"缺了图号。

### 动物实验报告规范的关键项缺席

本文按 Nature 系列格式提供了 Reporting summary 入口，正文也写了随机化与盲法："The mice were randomly divided into different experimental groups or divided by their genotyping and gestational days. Experimental analyses of mice samples were obtained by automated method (flow cytometry, qRT-PCR, et al.) and the investigators were blinded to allocation during experiments and outcome assessment."这是加分项，但一句话同时交代了随机、盲法与分组依据，没有说明随机化的具体方法（抽签、随机数表、按窝别区组），也没有说明哪几位操作者对哪些读数设盲。

ARRIVE 2.0 要求的其余项基本空白：没有纳入与排除标准（只写"no data were excluded"，即无剔除，但没有说明剔除规则是否存在）；没有动物中途死亡或人道终点的记录；没有样本量估算依据（明确写了未做）；没有说明每张图所用动物是否来自同一批。伦理声明只有一句"The animal study protocols used were approved by the Ethics Committee of Peking University Health Science Center"，没有批准编号。

### 数据与代码的开放程度不对称

Data availability 写得具体："The scRNA-seq, bulk RNA-seq and ATAC-seq data generated in this study are available in the Gene Expression Omnibus (GEO) database … under the accession number GSE195982"，并给出人类数据的 E-MTAB-6701 与 Source Data 承诺。这一层是合格的。

缺的是分析层：RNA velocity、Monocle2 伪时间、FindTransferAnchors 反卷积、AddModuleScore 模块评分、ATAC 的 peak calling 与 HOMER motif 分析，全部只有软件名，没有版本号、参数文件与脚本。Methods 里 BD Rhapsody 流程给了版本（1.9.1），Seurat、Monocle2、HOMER、Bowtie2、MACS、Trimmomatic 均未给版本。对一篇结论高度依赖聚类与轨迹的研究，读者无法判断换一个分辨率或换一套高变基因会得到几个亚群。

### 方法节与图注之间的口径不一致

Fig. 2a 图注写"Pooled uteri from five virgin mice or two gd8.5 mice are used"，即每个单细胞样本是一个混合样本；相应图注末尾却写"Data are representative of two independent experiments (b–j)"。把两次混合样本的测序称为"两次独立实验"，与"每样本来自五只或两只小鼠的混合"这一事实并列时，读者会误以为存在生物学重复。同类问题在 bulk RNA-seq：Methods 写"RPKM > 10 in both repeats of any group"，Fig. 1e、1f 图注写"(n = 2 per group)"，即每个时点只有两次重复，而 limma 差异分析在这类样本量下的稳定性没有讨论。

各图注末尾统一附上"Data are shown as the mean ± SEM. P-values are calculated by two-sided unpaired t-test"，包括 Fig. 2j、Fig. 5k 这类以模块评分或热图呈现、并非均值比较的面板。统一的图注模板套在不同类型的数据上，会让读者以为所有面板都做了同一类检验。

### 无法核实（需补充材料）

伦理批准编号；随机化的具体方法与区组；各图所用动物批次的对应关系；动物中途死亡与人道终点记录；Seurat、Monocle2、HOMER 等软件的版本与关键参数；聚类分辨率与亚群数的稳健性；RNA velocity 的 spliced/unspliced 定量方式；Reporting Summary 的实际内容；是否存在公开的同行评审档案。以上均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 peer_reviewed 记录，无法据此确认评审类型。所据文本为出版方 PDF：页脚为"Nature Communications | (2023)14:7109"与文章 DOI，首页有 Received 4 May 2022、Accepted 26 October 2023 的收稿与接收日期，可确认为期刊排版版本（出版方版本 PDF，非接收稿）。正文提及"Nature Portfolio Reporting Summary linked to this article"，但该文件本身不在本文本内，其内容无法核实。Nature Communications 通常公开同行评审文件，本文是否附有评审档案、评审类型为单盲还是透明评审，正文未交代。文内未见预印本、勘误或更正声明；是否存在版本更新无法核实。

DeepSeek
