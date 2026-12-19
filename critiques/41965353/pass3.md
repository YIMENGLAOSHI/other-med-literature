# PDK4 通过促血管平滑肌细胞代谢重编程与 NLRP3 介导的焦亡驱动腹主动脉瘤（*Nature Communications*，2026）
证据基础：全文（*Nature Communications*，2026；DOI: 10.1038/s41467-026-71610-w，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### "biological replicates"这一个词被用来指三种不同的单位

全文的图注几乎都用同一个措辞交代分母：Fig. 4A–F 全部写 "(n = 6 biological replicates)"，Fig. 5I–M 写 "(n = 6 biological replicates)" 与 "(n = 5 biological replicates)"，Fig. 5P、5Q、5R、5S、5T 也写 "(n = 6 biological replicates)"，Fig. 6K、6O、Fig. 7A–C、7G、7I、7J、Fig. 8F、8H 同样如此。

但这些子图测的不是同一种东西。Fig. 4A 是 RT-qPCR（每只小鼠的 MASMC 提取 RNA，或每皿细胞），Fig. 4C 是主动脉匀浆的 western，Fig. 4E 是免疫荧光（每只小鼠取了几个视野？），Fig. 5T 是透射电镜（每只小鼠切了几块？拍了几张？），Fig. 5P、5Q、5R 是组织切片染色。对这些不同的测量，"n = 6" 到底指 6 只小鼠、6 皿细胞、6 张切片还是 6 个视野，图注没有区分。

免疫荧光与电镜尤其需要区分：这两类读数的"n"若指视野，则同一只动物的多个视野不独立；若指动物，则每只动物的视野选取规则（随机还是代表性）必须说明。全文没有一处给出视野选取规则，也没有说明免疫荧光的定量是否用盲法。这一点的实际影响是：Fig. 7D、7E 的 GSDMD/NLRP3/ACTA2 共染是"PDK4 促焦亡发生在 VSMC 内"这一定位的核心图，而它的定量基础完全不清楚。

### 基因名、蛋白名与缩写在正文里三套并存

同一批分子在全文有三种写法。平滑肌肌动蛋白：图注一律写 ACTA2，讨论写 "contractile proteins, such as ACTA2, myosin heavy chain 11 (MYH11), and SM22α"，紧接着又写 "PDK4 overexpression in VSMCs suppressed the expression of contractile proteins, such as CNN1, SM22α, and α-SMA"——同一段里 ACTA2 变成了 α-SMA。代谢基因：Fig. 5J 写 "Tfam, Tfb1m, Ogdh, and Pgc1α"，Fig. 5K 写 "Hif1α, Slc2a1, Myc, and Pgk1"，全部用小写-首字母大写的鼠基因格式，却没有斜体，也没有给出蛋白名；而正文叙述这些基因的产物时又用 "PGC-1α" 这类蛋白格式。

细胞名同样：Methods 定义 "mouse aortic smooth muscle cells (MASMCs)"，Fig. 4 与 Fig. 5 一律用 MASMC，但正文叙述时反复出现 "VSMC-PDK4 deficiency"、"VSMCs from Pdk4SMKO mice"、"MASMCs isolated from the abdominal aortas"。这两者本文指的是同一群细胞，混用会让读者以为是两种来源。

还有一处缩写冲突：DCA 的剂量写作 "1 mg/ml DCA (~220 mg/kg/day)"，同一个量的两种单位并列；Ang II 在体内是 "(1500 ng/kg/min)"，在细胞是 "(1 μM, 48 h)"，两种量纲交替出现而从不互相换算，读者无从判断离体实验的浓度是否接近在体暴露。

### 图注以字母清单呈现，信息密度高但自明性不足

本文的图注格式是 "A ... B ... C ..." 连排的长段落，每一条子图说明夹着 n、统计检验与 scale bar。这种格式在 Nature 系列里是标准的，本文的执行也在平均水准之上——多数图注给了误差棒定义（"Data are presented as mean ± SD"）、检验名称与源数据指向（"Source data are provided as a Source Data file"）。

不足有三处。其一，多个子图共用一个检验说明时，读者无法知道哪条说明对应哪个子图，例如 Fig. 8 的 "C, F, H Two-sided Unpaired Student's t-test. E Two-sided Mann–Whitney U-test (exact method); G, I Two-way ANOVA with Tukey's correction" —— G 是 JC-1 染色的"定量"，I 是 GSDMD/ACTA2 免疫荧光，把这两者放进 two-way ANOVA 的分组里，说明它们各有基因型与处理两个因子，但图注没有写清因子是什么。其二，Fig. 10 的图注只写 "F, H Two-sided Mann–Whitney U-test (exact method)"，D（生存曲线）与 E（发病率）没有检验说明。其三，正文引用图号时存在遗漏：讨论里那句关于巨噬细胞的论断没有任何图号（见第二遍）。

### 报告规范的执行是本文的强项，但声明缺席

Methods 在这一块的执行明显高于同类论文：随机化写到了 "mice of each genotype were randomized into control or treatment groups, ensuring that littermates were allocated to different groups whenever possible"；盲法写了两处——"abdominal aortic diameters were measured using DP2-BSW software … in a double-blinded manner" 与 "all measurements were performed by a blinded operator to minimize bias"；结局定义也有明确阈值——"An aneurysm was characterized by an aortic dilation exceeding 50% of the normal size"；中途死亡的动物如何处理写得比多数论文清楚——"Mice that died from aortic rupture were included in the analysis of AAA incidence but excluded from subsequent analyses of aortic diameter, serum parameters, and elastin degradation"。

缺的是声明与一项关键说明。全文没有出现 ARRIVE 的字样，也没有样本量估算（22 只、21 只、16 只是怎么定的，没有交代）。这两项在 Nature Communications 的动物实验里通常被视为应报项。此外，"Detailed information on the animal experiments is provided in Supplementary Table 4" 这一句把大量细节外置到补充表，正文读者无法判断表里到底有没有给药途径、麻醉方案与镇痛措施。

### 数据可得性较实，但组学分析参数与人体数据仍缺

`## Data availability` 的原句是 "The RNA sequencing data generated in this study have been deposited in the Gene Expression Omnibus (GEO) database under accession codes GSE269546 and GSE305105. Previously published datasets analyzed in this study are available in GEO under accession number GSE239620. All data supporting the findings of this study are included in the main text, the Supplementary Information, or the Source Data file. Source data are provided with this paper."

三件事做到了：新产生的测序数据有两个 GEO 编号、复用的公共数据给了编号、逐图源数据随文提供。这在动物实验类论文里属于较规范的一档。

缺的是三样：其一，GSE239620 的再分析参数（Seurat 版本、质控阈值、聚类分辨率、如何定义六个 VSMC 亚群、细胞数如何得到 4971/3302/5606/5074/2466/1634 这些分母），正文只写了结果；其二，本研究的 RNA-seq（Ad-PDK4 对 Ad-Con、Pdk4SMKO 对 Pdk4fl/fl）差异分析的阈值与统计方法，Fig. 6B 只写 "n = 3 biological replicates"；其三，人体标本的表达数据因伦理无法公开可以理解，但至少应给出 8 例的临床特征表（Supplementary Table 2）是否可获取的说明。

还有一处：Methods 的测序分析部分若存在软件版本与比对基因组版本，本文正文中没有出现（本节文本里只有 qPCR、western、Seahorse 等实验方法）。这使 GSE269546 与 GSE305105 的可复算性取决于 GEO 页面自身的元数据。

### 作者署名与贡献的结构

首页标注 "These authors contributed equally: Li Zhao, Xuefeng Lin, Zhengqiang Zhu, Ranxin Liu"，四位共同第一作者；`## Author contributions` 逐一列出分工，其中有 "performed the statistical analyses" 的专门条目（F.L.、Z.Q.Z.、J.G.Z.、X.K.W.、R.H.H.），这在生物医学论文里不算常见，说明统计工作有明确责任人。通讯作者未在本批文本的正文中标出（该刊通常在首页以符号标注，此处未保留）。

四位共同一作加多位通讯的署名结构，通常对应一个由多个实验室协作完成的大体量工作；本文的实验体量（十个主图、九个补充图、四套在体干预）与这个结构是匹配的。

### 无法核实（需补充材料）

每个 "n = 6 biological replicates" 所指的单位（动物、切片、视野、皿）；免疫荧光与电镜的视野选取规则与定量盲法；样本量估算依据；ARRIVE 条目的执行清单（Supplementary Table 4 的内容）；GSE239620 的再分析参数与本研究的差异分析阈值；测序数据的比对版本与软件版本；人体 8 例的临床特征；MCC950 与 DCA 在正文中的给药途径与剂量对应；通讯作者。以上在正文与可见方法中均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法从版式判断所见是出版方定稿还是接收稿。同行评审信息是明确的：`## Peer review` 一节写 "Nature Communications thanks the anonymous reviewer(s) for their contribution to the peer review of this work. A peer review file is available."——可以确认经过外部同行评审，审稿人全部匿名（未具名），且评审文件随文公开，属于可核查的透明评审；但评审报告的具体内容不在本批文本中，因此审稿意见与作者答复的细节无法核实。正文与作者贡献中未见预印本、勘误、更正或版本更新的说明，`## Competing interests` 只写 "The authors declare no competing interests"。资助信息在本批文本中以作者贡献与致谢片段的形式出现，未见独立的基金编号清单与资助方角色声明，因此资助来源无法核实。

DeepSeek
