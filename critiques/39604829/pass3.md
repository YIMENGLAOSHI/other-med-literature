# Polycomb 蛋白 RYBP 促进超级增强子活性（*Molecular medicine (Cambridge, Mass.)*，2024）
证据基础：全文（*Molecular medicine (Cambridge, Mass.)*，2024；DOI: 10.1186/s10020-024-01006-3，PMC 正文 HTML）

## 第三遍：方法可追溯性、报告规范与合规

### seRNA 的定量方法在方法节里根本不存在

全文核心结论之一是 "RYBP depletion reduces the expression of seRNAs"，相关数据在 Fig. 3C-F、Fig. 5E-G。但 "RNA-seq data analysis" 一节给出的流程是：Trim_galore 去接头、STAR 比对 mm9、然后 "Gene-specific read counts were obtained using Htseq-count (version 2.0.1) (Srinivasan et al.) (htseq-count.pl -o Counts -r ./Genes.gtf ./mapping/Bams/*.bam -l)"，差异表达用 "R package EdgeR (version 3.16.5) with default parameters"。htseq-count 按基因模型（Genes.gtf）计数，统计单位是基因；而 seRNA 是转录自超级增强子区的非编码 RNA，绝大多数落在基因间区，不在任何基因模型内。用基因级计数流程去产出"SE 区间的 RNA 表达水平"，在方法上不成立。文中没有链特异性建库说明，没有 nascent RNA（GRO-seq/PRO-seq）或染色质相关 RNA 的分离步骤，也没有说明如何把 reads 指派到 SE 区间、如何排除邻近基因的通读转录。Fig. 3D 的图注只写 "Quantification showing the RNA expression levels at SEs before and after RYBP deficiency, two-tailed K-S test, 2 replicates for the two groups"。也就是说，本文最独特的那部分数据——增强子 RNA——其量化路径不可追溯。这是三遍读下来最硬的一处方法缺口：结论依赖的测量本身没有交代。

### 结果小节的标题与图注被粘成一段，九节无一例外

九个结果小节的结构完全一致：先一段叙述，段末用一句话重复小节标题（例如 "In summary, RYBP localizes to SE regions."），紧接着是图注正文却丢掉了 "Figure 1." 之类的编号前缀（"RYBP occupies super-enhancers in embryonic stem cells. (A) Distribution of RYBP binding sites at genomic regions. (B) Heatmaps..."），再接着下一小节的标题。于是在成品文本里，图注与正文无法区分，读者看到的是同一句话连写两遍。这不只是排版问题：图注本应独立承载样本量、检验方法与 n 的定义（本文确实把 "one-tailed Wilcoxon test, 2 replicates for the two groups" 写在了图注里），图注一旦混入正文，这些关键信息就变成了行文的一部分，读者在引用时无法判断哪一句是描述、哪一句是方法声明。九个小节全部如此，说明成稿阶段没有做过一次"图注独立成段"的排版核对。

### Fig. 9M 的图注写错了细胞类型

正文写 "The knockdown of Rybp in lung adenocarcinoma cells (LA795) was performed via shRNA (Fig. 9K), which significantly impaired their proliferation ability (Fig. 9L-M)."，而 Fig. 9M 的图注是 "(M) The relative number of ESCs in shEV or shRybp group after 4 days, two-tailed Welch’s t-test, 5 replicates for each group."。这一幅图画的是 LA795 肺腺癌细胞，图注却写 ESCs。同样的混乱在 Fig. 9 的其他面板也能看到：Fig. 9C 的图注写 "The relative number of ESCs in shEV or shRybp group across 5 days"，而正文对应句是 "RYBP knockdown reduced the size of ESC colonies and their proliferation ability (Fig. 9A-C)"。三处图注用了同一个句式，读者无法判断哪一处是复制粘贴残留、哪一处是真实描述。对一篇把"RYBP 是肺癌细胞维持所必需"作为落点的文章，唯一支撑该落点的增殖曲线图注指向了错误的细胞类型。

### 伦理声明写"不适用"，但实验包含小鼠胚胎与人类胚胎干细胞

`## Ethics approval and consent to participate` 一节全文只有 "Not applicable."。然而方法节明确写了两类需要审批的材料。其一是小鼠胚胎来源细胞："Mouse embryonic fibroblasts (MEFs) within one passage were seeded in dishes at a density of 5000 cells/cm²"，MEF 的制备需要处死妊娠母鼠取胚胎；"Embryoid body (EB) formation" 一节还写 "WT and RYBP knockout (KO) mouse ESCs were obtained from the Li laboratory (Zhao et al.)"。其二是人类胚胎干细胞："Differentiation of stem cells to cardiomyocytes" 一节写 "70–80% confluent hESCs were transferred to differentiation medium"，并给出了完整的 CHIR99021/IWP2 分化方案与 "spontaneous contractile clusters of human cardiomyocytes (hCMs) emerged by Day 7"。人类胚胎干细胞的使用在多数辖区需要专门的伦理批准与材料来源说明，绝不是"不适用"。动物实验亦然。这一栏若照实填写，应给出 IACUC 批号与 hESC 使用许可；现在的写法既无法追溯，也会让后续引用者在合规审查时遇到障碍。

### 引文只有作者姓，同年同姓的文献无法区分

全文的夹注一律是 "(Author et al.)" 形式，不带年份、不带编号："(Lewis)"、"(McKeon et al.)"、"(Bachmann et al.)"、"(Tavares et al.)"、"(Whyte et al.)" 等等。其中 "(Li et al.)" 至少对应四处互不相同的引用：定义 SE 的 "According to a previous study (Li et al.), the identification of SEs was performed based on H3K27ac ChIP-seq data using the rank ordering of super-enhancers (ROSE) algorithm"；讨论 OCT4 互作的 "previous research has established a physical interaction between RYBP and OCT4 (Li et al.)"；讨论胰腺导管腺癌的 "CFL1 overexpression enhances m6A on seRNA... (Li et al.)"；以及 "WT and RYBP knockout (KO) mouse ESCs were obtained from the Li laboratory (Zhao et al.)" 中出现的第三种写法。只凭姓氏加 et al.，读者无法判断这四条是否同一篇，也无法在 `## References` 里定位——因为该节 80 余条同样只保留了题目，没有作者、期刊、年份与 DOI。作者—年份制在去掉年份之后，退化成了一套无法解析的标签。

### 参考基因组停留在 mm9

ChIP-seq 比对写 "align the trimmed reads to the mm9 or Rnor_6.0 reference"，HiChIP 写 "were mapped to the mm9 reference genome"，RNA-seq 亦写 "align the trimmed reads to the mm9 reference"。mm9 是 2007 年的装配版本，2024 年发表的工作仍用 mm9，会让所有 peak 坐标、SE 缝合结果与公共数据（多为 mm10 或 mm39）之间的直接比较变得困难。本文大量结论恰恰建立在与公共数据的比较上：Fig. 1B 用 "An independent set of RYBP ChIP-seq data" 验证结合位点，Fig. S1E-F 用 "four sets of RYBP ChIP-seq data, generated using three different commercial RYBP antibodies"，Fig. 8 的 EPC、脑、大鼠心肌数据全部来自他人。跨数据集比较时，装配版本不统一会系统性地改变重叠比例，而本文没有说明这些公共数据是否被 liftover 到 mm9、用何种工具、丢失了多少区间。

### 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，故无页码、无期刊页眉页脚，无法据版式判断所读是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，不能据此确认评审状态。正文没有任何关于审稿流程、审稿人或编辑决定的说明，期刊采用何种评审类型（开放评审、单盲或未声明）在本篇文本中无从判断。全文未提及预印本、勘误、更正或版本更新；可确认的只有 DOI 10.1186/s10020-024-01006-3 与 2024 年的出版信息，以及数据存放于 GSE261485 与 GSE281406 两个 GEO 编号。需要说明的是，图注与正文粘连、参考文献只剩题目两项可能部分来自 PMC 抓取时的结构化字段丢失；但伦理声明"不适用"、seRNA 定量方法缺失、Fig. 9M 图注细胞类型错误三项属于正文内容本身，不因抓取方式而改变。是否存在后续更正，无法核实。

DeepSeek
