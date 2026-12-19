# RNF115/BCA2 缺失通过促进自噬并抑制炎症反应减轻小鼠急性肝损伤（*Cell Death & Disease*，2023）
证据基础：全文（*Cell Death & Disease*，2023；DOI: 10.1038/s41419-023-06379-7）

## 第三遍：写作、报告规范与可复现性

### 作者贡献声明里有一项本文不存在的工作

文末写"LY performed the bioinformatic analysis and expertise"。通读全文，没有任何生物信息学分析：没有测序数据，没有组学，没有富集分析，没有序列比对（Fig. 4f 的 LIR 基序示意图是人工标注），唯一的序列信息是 sgRNA 与基因分型引物。这句话很可能是从其他稿件或模板中沿用的。贡献声明的作用是让读者判断谁对哪部分负责，出现一项不存在的工作时，其余条目（谁做了动物实验、谁做了统计）的可信度也会被连带削弱。

### 图注普遍不给样本量

Fig. 1 的图注只在 panel a 写"(n = 14)"，panel c 与 f 的血清 ALT/AST 没有 n。Fig. 2 的五个面板（血清细胞因子、肝组织 qPCR、MPO、流式、免疫组化）全部没有 n。Fig. 4 与 Fig. 5 是细胞实验，图注只描述转染与处理条件。Fig. 6 的九个面板（BMDM 的 qPCR、流式、四组免疫印迹及其定量）没有 n，只在末尾给星号档位。

Fig. 3 用"Data are representative of three independent experiments"一句收尾。这句话对 Western blot（Fig. 3d, e）与免疫组化（Fig. 3f, i）尚可理解，但 Fig. 3a 是小鼠肝组织的透射电镜、Fig. 3b 与 3c 是同一批肝组织的 TUNEL，两者都是体内材料，"三次独立实验"究竟指三次切片染色还是三只动物，读者无法判断。在缺乏 n 的情况下，Fig. 3c 的"per 1000 nuclei"无法换算成每组的动物数，也无法判断 TUNEL 差异是否超出动物间变异。

### 基因与蛋白的书写体系没有统一

全文在"LPS/D-GalN"与"LPS/D-GaIN"两种拼法之间来回切换：Fig. 1 的图注、§"Rnf115 knockout attenuates inﬂammatory response"一节、Fig. 2 的图注都写成"GaIN"（大写字母 I 而非小写 l）。这不是无意义的细节——D-galactosamine 的缩写是 GalN，写成 GaIN 会让检索与机器读取都失败。

同类问题贯穿全文：Lc3b、LC3B、LC3B-II 三种写法并存；SQSTM1 与 p62 交替出现；BECN1 与 Beclin-1 混用；"polyvinylirdenediﬂouride (PVDF)"拼写错误。首页出现的"1234567890();,:"是排版系统的占位标记残留，正式排版页上不应出现。这些都属于校样层面的疏漏，合在一起说明全文没有做过一次统一的符号表核对。

### 方法节有被截断的句子与错位的标题

"Antibodies and reagents"一节的正文只有一句"The antibodies and major reagents used in this study are listed in Supplementary Table 1."，紧接着出现"Bioengineering Institute, Nanjing, China, A044) following the manufacturer's instructions."——这是一句被切断的 MPO 试剂盒说明，前半句丢失，与后文"Quantitative real-time PCR (qRT-PCR) assays"之间没有过渡。

随后"Co-immunoprecipitation and Western blot analysis"与"Plasmid construction"两个标题紧挨着出现，正文内容在两者之间交错：标题之后先讲质粒来源，再讲裂解与免疫沉淀。读者无法判断某段属于哪一节。方法节是复现的唯一入口，结构错位在这里的代价高于在讨论部分。

### 统计报告不足以支持"显著"的判断

"Statistical analysis"写"Unpaired Student's t-tests (two-tailed) were performed using Prism software"，Prism 版本只在生存分析那一句里出现（version 8），t 检验部分未给版本；未说明是否检验正态性与方差齐性，未说明多组比较如何处理。图注只给星号档位，不给具体 p 值，也不给效应量。

对于以免疫印迹定量为主的图（Fig. 6d, f, h），图注写"Quantification of indicated proteins (ratio to TUBULIN)… The average value of Rnf115+/+mice without LPS was normalized to 1"，即所有比较都是相对于一个被设为 1 的归一化点。这种呈现方式使读者看不到原始灰度值的离散程度，也无法判断 1.2 倍与 1.5 倍的差别是否落在噪声内。

### 数据可得性只有一句口头承诺

Data availability 全文只有："The data can be made available upon reasonable request to the corresponding author at the following address…"。没有数据集编号，没有 Source Data，没有未裁剪的免疫印迹原始图。本文的核心图几乎全是印迹与流式，按该刊的政策应随文提供未裁剪扫描图；缺失时，第三方既不能核对条带归属，也不能重算定量。

相对而言，伦理一项是合格的：Methods 给出"approved by the Animal Ethics Committee of Peking University Health Sciences Center (LA2022406)"，有明确批号。缺的是动物实验的过程性信息——未说明随机分组方法，未说明取材与判读是否设盲，未说明人道终点与中途死亡动物的处理。资助（国家自然科学基金 91954116、32270801）与利益冲突（无）均有交代。

### 无法核实（需补充材料）

Fig. 2 至 Fig. 6 各面板的动物数与独立实验次数；TUNEL 定量的动物来源；未裁剪的免疫印迹原始图与流式原始文件；Prism 版本与正态性、方差齐性检验结果；随机化与盲法的执行方式；人道终点与中途死亡记录；补充表 S1、S2 的实际内容。以上均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 peer_reviewed 记录，无法据此确认评审类型。所据文本为出版方 PDF：页脚为"Cell Death and Disease (2023)14:855"与 DOI，首页给出 Received 17 April 2023、Revised 30 November 2023、Accepted 6 December 2023，并标注"Edited by Professor Boris Zhivotovsky"，文末有 Springer Nature 的"Publisher's note"段落，可确认为期刊排版版本而非接收稿。正文没有交代该刊的评审模式（单盲、双盲或透明评审）。文内未见预印本、勘误或更正说明；是否存在后续版本更新，仅凭此 PDF 无法核实。

DeepSeek
