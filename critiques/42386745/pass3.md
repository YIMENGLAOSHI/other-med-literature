# 甲病毒 M1 经非结构蛋白 NSP2 破坏骨肉瘤中超级增强子驱动的致癌转录（*Nature Communications*，2026）
证据基础：全文（*Nature Communications*，2026；DOI: 10.1038/s41467-026-75013-9，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 图注里"These data"指代不明，且覆盖不到全部子图

Fig. 1 的图注在列完 a 到 g 七条子图说明后，用一句 "These data were analyzed by two-way ANOVA (b), one-way ANOVA (c), and two-tailed unpaired Student's t test (d,f)" 收尾。问题在于 "These data" 字面上指整张图，但括号里只列了 b、c、d、f 四个子图；a（感染与复制的荧光图）、e（11 株细胞系的 MTT）、g（跨瘤种抑制效应）都没有对应的检验说明。

Fig. 1g 尤其需要交代："Comparative analysis of the inhibitory effect of M1 virus on cell viability across various tumor types. The center line indicates the median, and boxes indicate the minimum-to-maximum range"——它比较的是 13 个瘤种，箱线图画到最小到最大，但没有说用什么检验、也没有说每个瘤种里有多少株细胞系。

同一篇里还有几处同类问题。Fig. 3 的图注把检验写成 "one-way ANOVA (a), two-tailed unpaired Student's t test (b,d) and two-tailed Pearson correlation test (e)"，但 Fig. 3e 的相关系数 r 与 P 值都没有在正文给出，正文只说 "the degree of ER stress response did not strongly correlate with the extent of M1-induced cell death"。"did not strongly correlate" 是一个需要数字支撑的判断；n = 11 时，r = 0.3 与 r = 0.6 对结论的含义完全不同。

### 图题的写法与上标丢失

全文每个 Results 小节都是"一行小标题 + 一行几乎相同的图题"的结构，例如小节标题 "M1 virus infection inhibits osteosarcoma cell malignancies" 与图题 "Infection, replication, and anti-tumor effects of M1 virus in osteosarcoma cells."；小节标题 "M1 virus triggers RPB1 protein degradation via ubiquitination" 与图题 "M1 virus induces the ubiquitination and degradation of RPB1 protein via the CUL2-RBX1-ELOC E3 ligase."。六节里五节如此。

这是结构化出版流程里标题字段与图题字段被同时渲染的结果，读起来是重复，但它对检索的实际影响更大：同一个判断在图题与正文里出现两次，任何按句检索的工具都会重复计数。

上标丢失的问题在方法部分尤其明显。肿瘤体积公式被写成 "V = W1 × W22/2"，按字面是 W1 乘以 W22 再除以 2，正确写法应为 W1 × W2²/2；病毒剂量写成 "4 × 10⁷ CCID50" 一处在另一处被展平为 "4 × 107"，细胞浓度写成 "5 × 104 cells/mL"。同一节里 "virus titer was calculated using Spearman-Karber method and converted to PFU" 与体内实验的 "CCID50" 是两种不同的滴度单位，全文没有给出换算关系，读者无法把体外的 MOI 10 与体内的 3.72 × 10⁷ CCID50 放到同一标尺上。

### 句子在关键处残缺，且残缺的正是伦理声明

Methods 的 "Patients and clinical database" 一节写 "The requirement for informed consent was waived because this retrospective study used archived and did not involve additional intervention, risk, cost, or impact on patient treatment."

这句在 "used archived" 之后断了：archived 什么？按语义应是 archived tissue samples and clinical records。这句话是全文唯一交代知情同意豁免理由的地方，而它恰恰缺了宾语。对一个使用 2003 至 2010 年间存档病理标本、且不做额外干预的回顾性研究，豁免知情同意在多数伦理框架下是可以成立的，但前提是把"用了什么存档材料"写清楚。

同一段还有一处术语错位："Sex and gender were not considered as biological variables in the analysis"——生物学变量是 sex，gender 是社会性别，两者在方法学里的含义不同。这句话把两个概念并列成 "sex and gender"，后面又说 "not considered as biological variables"，逻辑上是混乱的。

另有一处小但明确的问题："All cell lines were authenticated prior to use and cultured according to the ATCC's guidelines"——没有给鉴定方法（STR 位点数）、没有给支原体检测、也没有给传代次数上限。对一个做了大量细胞系药物敏感性比较（11 株骨肉瘤 + 70 株跨瘤种）的研究，细胞身份的可核查性是基础。

### 报告规范：缺了该刊最常规的一节，也缺了它该交代的内容

Nature Communications 的研究论文通常有一节 "Statistics and reproducibility"，交代每类实验的重复次数、随机化、盲法与统计软件。本文没有这一节，Methods 以实验方法逐条排列，最后直接进入 "Reporting summary" 的一句 "Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article."。

因此下面这些信息在正文中完全缺席：统计软件与版本；动物实验的随机化方式（图注只说 "mice were randomly divided into two groups"，没有说随机化的执行方式与分配隐藏）；盲法（肿瘤体积测量、肺转移结节计数、H&E 病理判读、免疫组化评分是否盲法）；样本量依据（每组 6 只、生物分布每组 3 只）。作者在讨论里写了三条 limitations，但都是关于模型与外推的，没有一条涉及报告的规范性。

值得肯定的是动物实验的其他环节：动物来源、周龄、性别、麻醉方式（isoflurane）、注射部位（"proximal tibia through the cortex of the anterior tuberosity using a 30-gauge needle"）、肿瘤体积公式、肺组织固定与切片厚度都写了，规范程度高于同类论文的平均水平。缺的恰好是"如何避免偏倚"这一组。

### 数据可得性做得扎实，缺分析参数与代码

`## Data availability` 的原句是 "The ChIP-seq data of osteosarcoma cells pre- and post-M1 virus infection, using anti-H3K27ac and anti-RPB1 antibodies, have been deposited at GEO (GSE293855) … RNA-seq data … have been deposited at GEO (GSE293856) … The proteomics data, including TMT-based quantitative proteomics and IP-MS data, have been deposited to the ProteomeXchange Consortium under accession code PXD065368. Source data are provided with this paper."

两个 GEO 编号加一个 ProteomeXchange 编号，加上逐图源数据，这一套在本批里属于最完整的一档。三样东西仍缺：其一，分析参数——ROSE 的 stitching 距离与背景、ChIP-seq 的 peak calling 工具与阈值、GSEA 的基因集库与置换次数，这些都不在正文（见第一遍）；其二，代码；其三，Fig. 5f 的 116 例患者生存数据与 RPB1 评分，这部分受伦理限制不能公开，但至少应当说明可否申请获取。

还有一处技术细节：ChIP-seq 用的是 "anti-H3K27ac and anti-RPB1 antibodies"，而 RPB1 是 RNAPII 的最大亚基，其 ChIP 信号在超级增强子区的富集依赖交联与超声条件；GEO 里若能提供超声后片段分布与重复间相关性，才能判断 RPB1 ChIP 的信号是否可以与 H3K27ac 直接比较。

### 署名、资助与利益冲突

首页标注 "These authors contributed equally: Jiajun Zhang, Lifeng Yin, Qianqian Han, Yuanyuan Li"，四位共同第一作者；`## Author contributions` 按姓名首字母缩写逐一列出分工，其中 "J.-J.Z., Q.-Q.H. and Y.X. performed bioinformatic analyses" 明确了生信分析的责任人。

`## Funding` 列出六项基金（国家自然科学基金 82203026、82203798、82473421、82372833；广东省自然科学基金四项；中山大学附属第一医院新人才计划 R07009），每项都标注了 recipient，这一块写得清楚。

`## Competing interests` 的开头是 "G.-M.Y. and W.-B.Z. hold equity in"，本批文本在此处被截断，公司名称与股权性质不可见。结合 Methods 中 "The M1 virus was provided by Guangzhou Virotech Pharmaceutical Co., Ltd"，这层关系与本文的结论方向直接相关（见第二遍），因此披露的完整内容值得核到原文。

### 无法核实（需补充材料）

"These data" 覆盖的子图范围与 a、e、g 三个子图的检验方法；Fig. 3e 的 r 与 P 值；Fig. 1f 中 70 株细胞系的来源与检测批次；CCID50 与 PFU 的换算；细胞系的 STR 与支原体检测记录；统计软件与版本；随机化与盲法的执行；样本量依据；ROSE、ChIP-seq、GSEA、蛋白组的分析参数；分析代码；`## Competing interests` 被截断的完整内容。以上在正文与可见方法中均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法从版式判断所见是出版方定稿还是接收稿。同行评审信息是明确的：`## Peer review` 一节写 "Nature Communications thanks Taha Azad and the other anonymous reviewers for their contribution to the peer review of this work. A peer review file is available."——可以确认经过外部同行评审，一位审稿人具名、其余匿名，且评审文件随文公开，属于可核查的透明评审；评审报告原文不在本批文本中，因此审稿意见与作者答复的细节无法核实。正文与作者贡献中未见预印本、勘误、更正或版本更新的说明；`## Competing interests` 一段在本批文本中被截断，只保留到持股声明的主语，完整内容无法核实。资助信息有独立的 `## Funding` 小节，六项基金均标注了受资助人，但未声明资助方在研究设计、分析与投稿决定中的角色。

DeepSeek
