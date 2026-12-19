# circTmeff-1 在小鼠吗啡成瘾记忆形成中的作用（*Cells*，2023）
证据基础：全文（*Cells*，2023；12: 1985；DOI: 10.3390/cells12151985）

## 第三遍：写作、报告规范与可复现性

### Methods 章节的关键参数缺失

Methods 关于 RNA-seq 只写了"RNA sequencing methodology utilized in this study was analogous to that employed in our previous publication [23]"——这意味着 circRNA 识别软件、参数设置、比对工具、阈值等关键信息都需要读者去查另一篇论文才能看到。对一篇独立发表的论文来说，关键技术参数不能只靠引用之前的工作，应该给出完整的最小复现信息。

AAV knockdown 的细节同样缺失：血清型、包装的 shRNA 序列（特异性靶向 circRNA 还是线性 mRNA？）、滴度（TU/mL）、注射体积、N 侧和 R 侧分别注射了多少只小鼠、注射位置的坐标（Bregma 前后、左右、深度）。这些参数直接影响 NAc 中的转导效率和特异性。

### circRNA 识别与验证的透明度

Methods 写"circRNAs were identified as those with at least one unique backspliced site"——但没有说明：（1）用的是什么工具（find_circ, CIRI2, circularRNA_Explorer, DCC？）；（2）阈值是多少（每个 backsplice site 至少支持多少 reads？）；（3）是否用 divergent primer 做了 RT-PCR 验证 circTmeff-1 的环状结构；（4）circTmeff-1 的 accession number（mmu_circ_0011663 是 circBase 的编号，但正文没有引用 circBase 数据库）。

### 动物实验的伦理报告不完整

Methods 提到"ethics approval from the Committee on the Use and Care of Animals of Hebei Medical University"，但没有给出具体的批准号。224 只小鼠被用于 CPP、Light-Dark Box、Locomotion、Barnes Maze 和 RNA-seq，正文没有说明每只小鼠只做了一个测试还是多个测试，也没有报告动物终点（例如 CPP 测试后是继续用于 RNA-seq 还是 euthanized）。

### 统计方法报告不充分

Methods 写"Data were expressed as the mean ± standard deviation. All analyses were performed using GraphPad Prism software (GraphPad Software, San Diego, CA, USA)"，然后笼统地说用了独立样本 t 检验和单因素 ANOVA，但没有说明：（1）每个行为测试具体用了哪种统计方法（配对还是非配对？）；（2）多重比较校正方式；（3）正态性检验和方差齐性检验结果；（4）统计显著性阈值（P < 0.05？）。

### 图表的自明性

Results 部分只用文字描述了 RNA-seq 的差异表达结果（"circTmeff-1 was highly expressed in the NAc core"），没有给出：（1）差异分析的完整火山图或热图；（2）circTmeff-1 在 T0 vs T1 之间的精确 fold change 和 p 值；（3）qPCR 验证的原始数据（柱状图）。AAV knockdown 的 CPP 结果也只给了一张柱状图，没有报告每个组的精确样本量、标准差和 p 值。

### 引用与归属

References 里 [23] 是作者之前关于 circTmeff-1 的研究（Mol Brain, 2021），但正文只在 Introduction 中提了一句，没有详细讨论本文与之前研究的区别——例如之前研究用了什么模型、发现了什么、本文新增了什么数据。这对于判断研究的原创性很重要。

### 版本与同行评审状态

本文元数据中无 peer_reviewed 字段记录。所据文本来自 Cells (MDPI) 出版方 PDF，页眉标注"Cells 2023, 12, 1985"与 DOI 10.3390/cells12151985，可确认是最终出版版本而非接收稿。特别注意：本文的 citation 信息里注明"Corrected: 23 December 2024"——说明本文在出版后被修正过一次，但当前 PDF 中没有显示修正内容（可能是勘误后未在 PDF 中体现，或修正了在线版本但未重新生成 PDF）。MDPI 采用单盲同行评审，本文正文中未声明评审模式；接收日期 2023 年 6 月 6 日、接受日期 2023 年 7 月 25 日、出版日期 2023 年 8 月 1 日，修正日期 2024 年 12 月 23 日——修正的内容（勘误点）在当前 PDF 中不可见，无法核实。

DeepSeek
