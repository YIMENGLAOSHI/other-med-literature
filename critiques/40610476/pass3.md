# 通过重编程 IL-18 配体-受体互作抑制多种难治性恶性肿瘤小鼠模型（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-61439-0，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### Fig. 4 的图注把自己当成了自己的参照

Fig. 4 的图注在列完 (a) 到 (j) 之后写 "a−g The figure legends are same as in Fig. 4a"。这句话出现在 Fig. 4 自己的图注里，读者按字面理解会认为 (a) 到 (g) 的说明要参照同一条图注的第一句，也就是循环参照。

同一条图注的前半段本来已经写完了每条子图的内容（"a Absolute cell numbers of tumor-infiltrating CD45+ cells. b Absolute cell numbers … c Proportion of CD8+ T cells …"），所以这句 "same as in Fig. 4a" 应当是修订过程中从别的图复制过来、没有删掉的残留。它的实际后果是让读者怀疑 (a) 到 (g) 的分组说明是否完整——而这一张图的其余统计信息只有 "The number of mice is the same as the individual data points in bar charts"，即分母要靠读者数散点。

### 每个 Results 小节都是"标题写一遍、图注再写一遍"

六节的标题与紧随其后的图注首句几乎逐字相同："Oncolytic virus upregulates IL-18 receptor expression in the TME" 对小节标题与图注首句；"Combination of OVs and IL-18 ligand synergistically enhances the antitumor efficacy"、"The potent antitumor effect of M1-mutIL-18 in multiple solid tumors"、"M1-mutIL-18 promotes rapid and intense activation of anti-tumor immunity"、"M1-mutIL-18 promotes the differentiation of T cells and directed clonal expansion of CD8+ T cells" 同样如此；第五节的小节标题是 "M1-mutIL-18 promotes the differentiation of T cells and directed clonal expansion of CD8+ T cells"，图注首句则缩写成 "M1-mutIL-18 promotes T cells differentiation."（顺带丢掉了 "directed clonal expansion"，且 "T cells differentiation" 应为 "T cell differentiation"）。

这是出版系统把标题字段与图题字段同时渲染的结果，六节里出现五次。它不影响科学内容，但影响检索与阅读：同一句话在同一页出现两次，按句检索时会重复计数；而图注首句被缩短之后，图里最重要的那半句结论（克隆扩增）反而不在图题上。

### 上标丢失与符号混用

方法部分的浓度与滴度几乎全部丢了上标：病毒剂量写作 "4×106 PFU/mouse or 1.5 × 107 PFU/mouse"，细胞数写作 "1 × 106 B16F10 cells"、"2 × 106 GL261 cells"，接种量写作 "1 × 106"。读者读到 "1.5 × 107" 时无法判断是 1.5 × 10⁷ 还是别的；而从上下文（同一段的 4×106 与"每日一次连续 5 天"）可以推断是 10⁷ 与 10⁶，但这是推断，不是原文。

符号混用方面，引言写 "only 20−40% of patients respond"，用的是连接号而非范围号；正文中 IL-18 的受体在不同段落里写成 "IL-18Rα"、"Il18r1"、"Il18rap"、"IL-18 receptor"，前者是蛋白，后两者是鼠基因，混排在同一段里（"the expression of IL-18 receptor in different cluster of CD8+ T cells" 与 "Il18r1 and Il18rap were predominantly expressed"）。基因与蛋白的区分在免疫学论文里是基本要求，本文在摘要里统一用 "IL-18R"，正文里则随段落变化。

还有一处缩写从未定义：Fig. 1e 的图注写 "Upregulated cytokine ligands and receptors in Teff compared to Tn"，Teff（效应 T 细胞）与 Tn（初始 T 细胞）在正文与图注里一直使用，全文没有给出全称。

### 随机化写了，盲法、样本量与终点都缺

Methods 在动物实验部分写了 "Unless otherwise noted, when tumors about 150 mm3, the mice were randomized and the oncolytic virus were intravenously injected daily for a total of five doses"。随机化这一句是本文报告规范的亮点。

缺的是其余几项：肿瘤体积测量的判读是否盲法（卡尺测量由谁完成、是否知晓分组）；样本量的估算依据；人道终点的阈值（肿瘤长到多大时处死，本文多处写 "when tumors reached the appropriate volume as shown in the figure"，把关键参数留给图）；以及全文没有出现 ARRIVE 的字样。

"as shown in the figure" 这个写法出现了不止一次。肿瘤接种时的起始体积是疗效比较的基线，若不同实验的起始体积不同（Fig. 1a 是"about 200 mm3"，Methods 是"about 150 mm3"，Fig. 3 是"the appropriate volume as shown in the figure"），跨图的疗效就无法横向比较。三处口径并存，至少应有一处统一说明。

### 数据可得性合格，缺分析参数与代码

`## Data availability` 的原句是 "The raw data of scRNA-seq and scTCR-seq have been deposited in GEO database under the accession codes GSE295936. All data are included in the Supplementary Information or available from the authors, as are unique reagents used in this Article. The raw numbers for charts and graphs are available in the Source Data file whenever possible."。

有 GEO 编号、有逐图源数据，这两点合格。缺的是单细胞分析的参数与代码：Methods 里只有 "the reads were aligned to the mouse genome (mm10) using 10x Genomics Cell Ranger" 一句，没有细胞质控阈值（每个细胞的基因数、线粒体比例上限）、没有双细胞去除、没有聚类分辨率与主成分数、没有批次校正方法、没有 scTCR-seq 的克隆型判定规则（CDR3 核苷酸还是氨基酸、是否允许一个错配）。

对一篇把"定向克隆扩增"与"伪时间轨迹"写进摘要的论文，这些参数是结论的基础。伪时间分析的起点设定尤其关键：若把 naive 设为起点、exhausted 设为终点，那么"M1 组停滞在效应态、M1-mutIL-18 组走向耗竭与记忆"这一结论就依赖于这条预设轨迹，而轨迹本身是否被独立数据支持（例如 RNA 速率或谱系条码），正文没有交代。

### 作者贡献、利益冲突与伦理

`## Author contributions` 用 CRediT 术语逐一列出十余位作者的分工，从 "Conceptualization: Z.F., J.L., Y.Lin., Ying.L., and G.Y." 到 "Writing–Review & Editing: J.L, J.C and S.Y."，写得完整；把 Investigation 与 Formal analysis 分开列出，说明统计工作有明确责任人。

`## Competing interests` 一节在本批文本中被截断，只保留到小节标题，完整内容不可见。这一点需要回到原文核对——本文涉及一个已进入一期临床试验的病毒平台（NCT06368921、NCT06046742），作者与该平台的关系属于必须披露的信息。

动物伦理在可见文本中没有独立的 Ethics 段落（可能位于 Methods 的动物小节内或被截断），因此伦理委员会名称、批号与动物福利声明无法核实。

### 无法核实（需补充材料）

Fig. 4 图注 "same as in Fig. 4a" 的实际所指；各实验的起始肿瘤体积口径（150、200 或其他）；盲法与样本量依据；人道终点阈值；ARRIVE 条目；单细胞与 scTCR-seq 的质控阈值、聚类参数、克隆型判定规则与伪时间轨迹的依据；Teff 与 Tn 的定义；动物伦理委员会与批号；`## Competing interests` 的完整内容（与 M1 临床试验平台的关系）；两种病毒剂量（4 × 10⁶ 与 1.5 × 10⁷ PFU）的分配规则。以上在正文与可见图注中均未给出，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法从版式判断所见是出版方定稿还是接收稿。同行评审信息是明确的，也是本批中披露最详细的一例：`## Peer review` 一节写 "Nature Communications thanks Howard Kaufman, Jonathan Pol and Raymond J. Winquist for their contribution to the peer review of this work. A peer review file is available."——三位审稿人全部具名，评审文件随文公开，属于可核查的透明评审；评审报告的具体内容不在本批文本中，因此审稿意见与作者答复的细节无法核实。正文与作者贡献中未见预印本、勘误、更正或版本更新的说明；`## Competing interests` 在本批文本中被截断，利益冲突声明无法核实。资助信息在本批可见文本中未以独立小节呈现，基金编号与资助方角色无法核实。

DeepSeek
