# 加工假基因 RNA 上 N6-甲基腺嘌呤的正向自然选择（*Genome Biology*，2021）
证据基础：全文（*Genome Biology*，2021；22:180；DOI: 10.1186/s13059-021-02402-2）

## 第三遍：写作、报告规范与可复现性

### m6A-LAIC-seq 的技术细节描述不足以复现

Methods 节提到作者"previously developed m6A-LAIC-seq technology"（引用他们 2018 年的论文，附加文件 31），但正文只写了"we took advantage of our previously published m6A-LAIC-seq data of GM12878"，没有重现任何关键步骤：抗体来源与浓度、免疫沉淀条件、洗脱条件、对照实验（如 ALKBH5 处理后的 m6A 信号消失验证）、以及输入/洗脱组分的归一化方法。

图 1 图注说"Read coverage (y-axis) of m6A negative and m6A positive are normalized as previously described [28] to reflects the calculated m6A levels (i.e., equal signals in m6A positive (eluate) versus m6A negative (supernatant) indicate m6A levels of 50%)"——这个 50% 的 m6A level 计算是 LAIC-seq 的核心逻辑，但正文没有用公式写出来，读者要去查参考文献 28 才能理解。对 Genome Biology 这种要求方法可复现的期刊来说，关键技术方法不能只靠引用之前的论文。

### 比对策略的参数细节缺失

Methods 节写"we improved the mapping procedure to minimize the occurrence of cross-mapping by only allowing perfect matches or mismatches at known SNPs when we aligned the reads to hg19 human genome using HISAT2"。读者想知道：

（1）HISAT2 的版本号？不同版本的比对算法差异很大；
（2）known SNPs 的来源是什么？是 1000 Genomes 还是 dbSNP？版本号？
（3）比对参数的完整列表（-k、--max-hits、--no-spliced-alignment 等）；
（4）严格比对 vs 常规比对分别有多少读数被丢弃/重新分配？正文只在 Fig. S1 中提到了部分例子，没有给出全局统计。

比对参数直接影响假基因 m6A 水平的计算结果——如果严格比对策略丢弃了某些假基因的读数，那这些假基因的 m6A level 就无法计算；如果读数被重新分配，那假基因上的 m6A 可能来自编码基因。这些细节必须明确报告。

### INSIGHT 分析的参数完全不可见

INSIGHT (Inference of Natural Selection from Interspersed Genomically coHerent elemenTs) 是作者用来估计 ρ 值（负选择比例）的核心方法，但正文只在 Results 中写"we took advantage of INSIGHT to estimate ρ"，然后直接给出 ρ = 0.2-0.3 的结果。没有任何参数说明：背景模型（neutral model 的参数）、窗口大小、保守性阈值、输入的多重比对数据来源（UCSC MultiZ alignments？哪些物种？）、以及 ρ 值的 bootstrap 置信区间。

读者无法判断 INSIGHT 分析的可靠性——如果输入的多重比对只包含人-黑猩猩-大猩猩三物种，那 ρ 值的估计可能比包含更多哺乳动物物种时更不可靠。

### 实验验证的试剂和抗体信息

Methods 关于实验验证部分的描述相对完整（siRNA 序列、qPCR 引物、METTL3 敲低的检测方法），但仍有缺失：METTL3 敲低用的 siRNA 是哪个（靶向哪个外显子，序列是什么）？敲低效率如何测定——是 mRNA 水平还是蛋白水平？效率多少（正文 Fig. S6 显示敲低后 METTL3 蛋白下降到约 20%，但这是在哪个细胞系、哪个时间点测的）？

双荧光素酶报告实验没有做——如果作者声称"部分依赖 miR-362-5p"，应该补充这个实验的设计和结果。

### 代码和数据的公开

论文没有公开任何计算代码（HISAT2 比对脚本、假基因-编码基因配对代码、INSIGHT 运行脚本、统计分析代码）。m6A-LAIC-seq 的原始数据提到"from our previously published data"，但 Genome Biology 的 Data Availability 要求如果用到他人的数据，必须给出 accession number——正文没有给出 GM12878 m6A-LAIC-seq 数据的 GEO 或 SRA 编号。

### 术语和概念的使用

"Positive natural selection"在标题和正文中多次出现，但文中始终没有给出这个术语的严格定义——在种群遗传学中，"正选择"通常指等位基因频率因为其适应性优势而增加，常用的检测方法是 dN/dS > 1 或 Fay-Wu H 检验。本文使用的证据（"sense strand 获得更多 m6A motif"、"年龄分布更年轻"）更像是"方向性选择"或"新特征的快速出现"，但不严格等同于种群遗传学意义上的正选择。

### 版本与同行评审状态

本文元数据中无 peer_reviewed 字段记录。所据文本来自 Genome Biology 出版方 PDF，页眉标注"Tan et al. Genome Biology (2021) 22:180"与 DOI 10.1186/s13059-021-02402-2，可确认是最终出版版本而非接收稿。Genome Biology 的同行评审通常是单盲（作者不知道审稿人身份），但本文正文中有 "Reviewed by" 声明吗？从当前 PDF 无法核实评审模式。接收日期 2021 年 3 月 15 日、接受日期 2021 年 6 月 9 日，从接收到接受约 3 个月；当前 PDF 中未见勘误、更正或版本更新的痕迹。

DeepSeek
