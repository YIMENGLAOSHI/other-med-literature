# H3K27ac 作为多柔比星诱导心脏毒性基因激活的分子开关（*Clinical epigenetics*，2024）
证据基础：全文（*Clinical epigenetics*，2024；DOI: 10.1186/s13148-024-01709-8，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 每一节都把自己重复了一遍

全文六个结果小节的标题与紧随其后的第一句几乎逐字相同："Dox treatment led to H3K27ac accumulation in cardiomyocytes" 之后接 "Dox treatment led to H3K27ac accumulation in cardiomyocytes."；"Reducing H3K27ac accumulation via C646 ameliorated Dox-induced DNA damage in cardiomyocytes" 之后同样重复；"Decreased H3K27ac accumulation attenuated Dox-induced apoptosis in cardiomyocytes"、"H3K27ac suppression protected against Dox-induced dysfunction of heart"、"Dox increased broad H3K27ac deposition at the promoters of cardiotoxic genes"、"Dox up-regulated the expression of cardiotoxicity-related genes" 五处完全同构。这使每一节开头都出现一次语义空转，而图注又以 "A, B Representative western blot (A) and statistical data (B)" 起头并入正文，读者在纯文本层面很难分辨哪一句是标题、哪一句是图注、哪一句是正文。

### 图注承担的统计信息不完整且不统一

同一篇文章里，图注的详略差别很大。信息较全的如 "n = 6 per group"、"two-tailed Wilcoxon test"；信息缺失的如 Fig. 1C/D 只写 "CTNT denotes cardiac troponin T (red); Nuclei were stained with DAPI (blue)"，既无 n 也无检验方法；Fig. 4 整组六个指标全部没有 n。误差棒的定义只在 `Statistical analysis` 一处写 "means ± SD"，图注不再重复，读者要看图时必须来回翻。对组蛋白印迹这类图，图注还应当注明上样量与归一化方式，本文两者都缺。

### 图注与正文在"广/narrow"峰上的用词

正文写 "we observed majority of loci with increased broad H3K27ac signal upon Dox treatment"，随即给出 "72 genes associated with apoptotic process were occupied by increased broad H3K27ac peaks, while only 8 apoptotic genes were occupied by increased narrow H3K27ac peaks"。这两个数字来自基因集富集，不是"位点数"；而前一句说的是 "loci"。把"凋亡相关基因的个数"与"H3K27ac 位点的个数"混用同一套叙述，会让读者以为 72 与 8 是 peak 数。同一段还把 "broad H3K27ac" 与"超级增强子"关联（"super-enhancers are characterized by a high deposition of H3K27ac"），但全篇没有做超级增强子的标准分析（stitching、ranked ordering、SE 数目），Broad 与 SE 在本文中始终是两个未打通的概念。

### 基因与蛋白命名不统一

同一基因在文中有多种写法："Bcl2l11"（"Dox increased the deposition of H3K27ac around the transcription start site (TSS) of Bcl2ll1 for nearly 15 kb"，其中 "Bcl2ll1" 把数字 1 写成了字母 l）、"BCL2L11"、"Bnip3" 与 "BNIP3"、"Egr-1" 与 "EGR-1"、"Fosl1" 与 "FOSL1"、"Ppif"、"Camk2d"。人类基因应全大写斜体、啮齿类首字母大写，本文没有遵循任何一套约定；"Bcl2ll1" 这种字母数字混淆会让检索完全失效。同样，"conservative" 被用来表达"保守"，正确用词是 "conserved"——这个错误不仅出现在正文（"exhibited a conservative pattern of upregulation"），还出现在小节标题（"were conservatively up-regulated ... across species"），属标题级别的用词错误。单位写法也不统一："1 µM Dox" 与 "0 to 10 μM" 混用 µ 与 μ。

### 报告规范、伦理与数据可得性

伦理写 "approved by the Animal Care and Use Committee of Sun Yat-sen University (Approval Number: SYSU-IACUC-2024-000911)"，批号完整，值得肯定；但全文未声明遵循 ARRIVE，也未交代随机化与分组隐藏（仅超声测量写 "blind to the allocation"）、样本量依据、动物排除标准。数据可得性写 "Sequence data generated in this study have been uploaded to the NCBI (Accession Numbers: PRJNA1065128 and PRJNA1117743)"，CUT&Tag 与 RNA-seq 原始数据有去处，这是实质承诺；但分析代码（MACS2 参数、差异分析阈值、生信整合脚本）未提供，读者无法从原始数据复现"9922 个位点"与"81.6%"这两个数字。资助写 "Natural Science Foundation of Guangdong Province, China, Grant Number 2021A1515111175, 2023A1515030091"，未说明资助方在设计、分析与投稿中的角色。

### 摘要与正文之间的动词落差

摘要写 "C646 ... reversed Dox-induced H3K27ac accumulation"、"alleviated cardiac dysfunction in Dox-treated mice by restoring ejection fraction and reversing fractional shortening percentages"，正文对应处写 "prevented Dox-induced decrease of EF and FS"、"restored to near normal"。三个动词（reversed / prevented / restored）在同一组数据上交替使用，含义差别很大：预防性给药与逆转已发生的损伤在临床上是两种完全不同的策略，而本文的给药方案是 "administered 30 min prior to and 3 days following each Dox injection"，即在每次 Dox 之前 30 分钟给药——这是预防，不是治疗。摘要用 "reversed" 描述一个预防性方案的结果，会让读者以为是治疗性干预。

### 代表图的挑选规则写在方法里，等于承认了选择偏倚

`Cell immunofluorescence staining` 一节最后一句写 "Representative images were selected based on their quality and most accurately represent the group mean across all the available data."。这句话的意图是说明代表性，但实际效果是把"按质量挑选"写进了方法：图像质量与荧光强度强相关（曝光、对焦、抗淬灭），"挑选质量好的"会在同一方向上抬高亮组、压低暗组。本文有三处关键读数来自这类图像：Fig. 1C/D 的 H3K27ac 平均荧光强度、Fig. 2E/F 的核内 H3K27ac、Fig. 2I/J 的 γH2AX 阳性细胞比例。若没有"随机视野 + 盲法分析 + 全部视野入统计"的规则，这三处的定量就不能与 western blot 的结果互相印证。文中只交代了 "imaris software (version 10.0.0, Bitplane) was used for image analysis"，没有说分析者是否知道分组。

### 无法核实（需补充材料）

Fig. 1C/D 与 Fig. 4 的 n 与检验方法；上样量与 H3K27ac 的归一化内参；CUT&Tag 的 spike-in 与测序深度；RNA-seq 的差异阈值；C646 的给药时点是否为预防性（"30 min prior to" 的原文已给，但"治疗性给药是否同样有效"未做）；ARRIVE 清单；生信分析代码；资助方角色——正文与图注均未提供，本批判无法核实。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，故无页码、无期刊页眉页脚，无法据版式判断所读是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，不能据此确认评审状态。正文没有任何关于审稿流程、审稿人或编辑的说明，期刊采用的评审类型（开放评审、单盲或未声明）在本篇文本中无从判断。全文未提及预印本、勘误、更正或版本更新；可确认的只有 DOI 10.1186/s13148-024-01709-8 与 2024 年的出版信息，是否存在后续更正无法核实。

DeepSeek
