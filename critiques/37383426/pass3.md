# 急性与持续性疼痛相关焦虑样行为的神经基础与转录组差异（*Frontiers in Molecular Neuroscience*，2023）
证据基础：全文（*Frontiers in Molecular Neuroscience*，2023；DOI: 10.3389/fnmol.2023.1185243，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要的"only"抹掉了共享激活的脑区

摘要 Results 写"The c-Fos expression indicates that the bed nucleus of the stria terminalis (BNST) is activated only in acute pain, whereas the medial prefrontal cortex (mPFC) is activated only in persistent pain"。正文 `3.2` 一节的描述却是：急性组"higher c-Fos expression was observed in the BNST, ventrolateral geniculate nucleus (VLG), and lateral hypothalamus (LH)"，持续组"c-Fos expression was higher in the paraventricular thalamus (PVT), mPFC, and LH"。下丘脑外侧区（LH）在两个模型里都升高，这一个共享节点既没有被摘要提及，也没有在讨论中解释。对一个主张"两类疼痛招募不同脑区"的论文，共用节点恰恰是最需要处理的反例：它可能意味着 LH 承担了两类疼痛共同的情绪—觉醒成分，而 BNST 与 mPFC 只是各自叠加的修饰。摘要用一个"only"把三个脑区压成一个，读者拿到的是被简化过的结论。

### EPM 的器械描述有实质性缺失

`2.5. Elevated plus maze test` 一节写"The elevated plus maze contained four arms, including two opposing closed arms (30 cm × 5 cm) and two opposing closed arms (30 cm × 5 cm)"——同一条描述里出现了两次"closed arms"，开放臂的尺寸、是否有围栏、光照强度全部缺失。读者无法判断这个 EPM 是否符合常规构型（通常为两条开放臂与两条封闭臂各 30 × 5 cm，封闭臂带 15–16 cm 壁）。同一节后文才提到"The two closed arms were surrounded by opaque walls (height 16 cm)"，说明前半句是把"open"误写成了"closed"。这类错误不影响结论方向，但它出现在方法学的器械描述里，会让审稿人怀疑其余参数是否也经过逐字核对。

### 图注与正文指向不同的处理组

`Figure 2C` 的图注写"Quantification of c-Fos expression in the VLG, PAG, PVT, NAC, mPFC, LH, DG, CA3, BNST, and BLA after saline and CFA injection (N = 3, n = 9 slices each group)"，而 `Figure 2C` 对应的是福尔马林急性痛实验，`Figure 2F` 才是 CFA。两张图的图注被写成了同一句，读者按图注核对会得到"急性痛组比较的是 saline 与 CFA"的错误印象。`3.2` 正文还有一处拼写错误："the mPFC showed the most significant increase in c-Foc expression"。`2.3` 一节把 modified 写成"motified"。三处都属校对层面，但集中在核心结果段，会削弱读者对数字准确性的信任。

### 样本量的写法在正文与图注之间不统一

正文几乎不给 n，全部依赖图注；图注又用"N = 3, n = 9 slices each group"这种双写，却没有说明 N 与 n 分别指动物与切片。`Figure 5A` 写"n = 3 mice each group"，`Figure 6A, B` 写"n = 3 mice each group"，都与行为实验的 7–12 只不在同一量级。读者若要判断"每个结论背后有多少只动物"，必须逐图拼装，而拼装结果并不自洽：`Figure 3` 的 OF 面板是 11 与 9，EPM 面板是 12 与 12，PWT 面板也是 12 与 12。ARRIVE 2.0 要求给出每组进入分析的动物数、排除数与排除理由，本文一项都没有。

### 报告规范与伦理信息

全文没有声明遵循 ARRIVE 或其他动物实验报告规范，也没有流程图说明小鼠如何分配到各实验。随机化只在 `2.12` 一节缺席——该节只写"Data collection and analyses were performed blinded to the conditions of the experiments"，盲法有交代，随机分组没有任何说明。`Ethics statement` 写"The animal study was reviewed and approved by the Institutional Animal Care and Use Committee of Sun Yat-sen University"，没有批准编号，也没有说明麻醉与安乐死是否符合 AVMA 指南；`2.2` 一节详细到写了 Avertin 的批号（Sigma T48402, Lot#MKBZ3419V），却没有对应的伦理批号，详略失衡。资助信息反而完整：国家自然科学基金 82071241、81871048、32071040，国家重点研发 2021YFF1200700，广东省项目 2018B030335001、2018B030332001、2023B1515040019、2017GC010590，均给出编号。

### 可复现性的加分项与缺口

`Data availability statement` 指向 GEO（GSE227946），`2.10` 一节说明原始数据与比对细节均可经该编号获取，并附"All_samples_featureCounts_counts.txt"的计数矩阵；`2.11` 把分析链条写到工具版本（Trimmomatic v0.39、HISAT2 v2.2.1、Samtools v1.9、featureCounts v2.0.1、DESeq2 v1.34、clusterProfiler v4.2.2、org.Mm.eg.db v3.14.0、StringApp v2.0.1、Cytoscape v3.9.1）与参考基因组（GRCm38），这在同类论文中属于上乘。缺口有三处：行为学原始轨迹与 TopScan 输出未公开；c-Fos 计数的逐片数据未提供；病毒注射位点的判定标准（偏离多少微米算排除）只在 `2.9` 写"For injection site verification, the brain slices were imaged on AxioScan.Z1"，没有给出接受阈值。沒有这三项，第三方无法复算任何一张行为图。

### 抑制只逆转了旷场指标，EPM 并未被救回

`3.3` 一节的结果描述是："hM4Di-mediated inhibition of BNSTEXT neurons did not change pain sensitivity in the PWT test (Figure 3K), but significantly increased center exploration and center duration in the OF test (Figures 3C,E–G), without affecting the total distance in the OF test or the performance in the EPM test (Figures 3D,H–J)"。也就是说，急性痛组在 EPM 上的开臂时间与进入次数（`Figure 1I, J`）没有被抑制救回，被逆转的只有旷场里的中心区指标。讨论却写"suppressing the neuronal activity of BNSTEXT neurons significantly reduced anxiety behaviors induced by acute pain"，用"anxiety behaviors"概括了一个只在一半测试里成立的结果。EPM 与 OF 测的是焦虑的不同维度（前者含探索冲突与新环境回避），两者不一致时应当讨论，而不是在结论句里合并。相比之下，`3.4` 的 mPFC 抑制在 CFA 组同时改变了 OF（`Figure 4C–G`）与 EPM（`Figure 4H–J`）两项，这一对照反而凸显了 BNST 侧的不完整。

### 数字精度与图面信息不匹配

`Figure 5F, G` 的上下调比例报到小数点后两位（81.75%、46.21%、44.79%、22.14%），在每组 3 只小鼠、基因总数固定的前提下，这种精度只反映除法结果，不代表估计精度；同一张图没有给出任何置信区间或基因总数。`Figure 7C, D` 以 TPM 呈现枢纽基因，纵轴有数值但图注未说明检验方法、重复数与误差棒含义，读者无法判断 Oxt 与 Drd2 的差别是否经过统计检验。`Figure 5C, E` 的火山图没有标出 log2FC 与 FDR 的阈值线，而正文的关键阈值恰是 0.5 与 0.05，读者无法从图上核对哪些点进入了下游分析。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，无页码与期刊页眉页脚，无法据版式判断是出版方定稿还是接收稿。正文没有 `Peer review` 一类小节，只有标准的 `Publisher's note`，因此期刊是否采用公开评审、单盲或双盲，文本中没有任何交代；Frontiers 系列通常在网站上另附评审历史，但那不属于本文正文，无法据此核实。正文未见预印本、勘误或更正声明，`Conflict of interest` 声明"no commercial or financial relationships"。元数据没有 peer_reviewed 记录，故只能确认它已作为正式文章出版，评审的具体形式与评审报告是否公开均无法核实。

DeepSeek
