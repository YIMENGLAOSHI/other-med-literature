# Hippo-YAP 信号经调控超级增强子形成控制小鼠胚胎干细胞的谱系分化（*Nucleic Acids Research*，2020）
证据基础：全文（*Nucleic Acids Research*，2020；DOI: 10.1093/nar/gkaa482，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 繁育方案写不出 Mst1/Mst2 双敲除

`## Isolation and characterization of mouse embryonic stem cells` 一节写"Mst1 and Mst2 double knockout (Mst KO) mouse embryos were obtained by crossing Mst1+/– Mst2–/– female and male C57BL/6 mice"。按字面，母鼠是 Mst1 单敲杂合、Mst2 双敲，公鼠是 C57BL/6 野生型；这样的交配只能产生 Mst1+/+ 或 Mst1+/– 且 Mst2+/– 的子代，不可能得到 Mst1 与 Mst2 同时缺失的胚胎。要得到双敲，父本也必须提供两个无效等位基因。这句是整个研究的起点：所有 Mst KO 细胞、所有 ChIP-seq 与 RNA-seq 比较、所有表型结论都建立在这批胚胎上。若繁育描述只是省略了父本的基因型，应当补全；若写错了，则 Mst KO 细胞的来源无法核对。与之配套的问题是全文没有任何基因型鉴定（PCR 或测序）证据来说明这些 ESCs 确实是 Mst1–/–Mst2–/–。

### ChIP-seq 与 RNA-seq 的重复数从未出现，差异结合用倍率定义

`## ChIP-seq data analysis` 一节给出了工具与阈值：Bowtie2 v2.3.5、SAMtools v1.9、MACS2 v2.2.4、log10 P>9 且 fold-enrichment>3，然后用"The peaks with RPKMs of Mst KO ESCs >2-fold higher or 1.5-fold lower than WT ESCs were identified as Mst KO ESCs upregulated and downregulated peaks respectively"来定义差异结合。整段没有说明每种 ChIP-seq 做了几个生物学重复，也没有任何统计检验：差异与否完全由两个任意倍率阈值决定。`## RNA-seq library construction and data processing` 一节同样只给阈值（FPKM>1、fold change>2、q<0.01），没有给重复数，也没有用 count 型模型（Cufflinks 的 FPKM 加倍数筛选）。以倍率阈值代替统计检验，在 n=1 或 n=2 的情形下无法区分真实的结合变化与抗体效率、染色质制备、测序深度的批次差异；而这些数据支撑的正是全文最核心的判断——"Mst KO does not change the binding specificity but the efficiency of YAP"。

### 上调判 2 倍、下调判 1.5 倍，这个不对称直接决定了 3442 与 194

差异结合的两个阈值不相等：升高要求 >2 倍，降低只要求 1.5 倍。也就是说，一个结合信号变化了 1.8 倍的位点，在"升高"方向被判为无变化，在"降低"方向却会被判为显著下调。这在数学上系统性地偏向"升高"一侧。结果部分报出的数字正是 3442 个位点升高、194 个位点降低（Figure 3B），比值接近 18:1。这个悬殊的比例随后被用来论证"YAP 的结合效率整体提高"，而它至少有相当一部分可以由阈值的不对称解释。要排除这一解释，只需在对称阈值（例如两侧都用 2 倍或都用 1.5 倍）下重算一次，但文中没有做。同一段还用了"union of the peaks in WT and Mst KO ESCs"作为比较基础，而两组的峰数相差很大（WT 独有 491，Mst KO 独有 4216，共享 2282），union 策略会让峰数多的一组在比例统计中占优。还有一处需要交代的是抗体与测序深度的可比性：YAP、H3K27ac、Nanog、Oct4、Sox2 五种 ChIP 分别来自 WT 与 Mst KO 两套细胞，方法只给了统一的 5 μg 抗体与 200–500 bp 片段化条件，没有给出每个文库的测序深度、唯一比对率与 FRiP，因此在比较"信号增强"之前无法排除技术差异。

### ROSE 的"unique SE"只按 2 倍差定义

`## Super-enhancer analysis` 一节写"The ROSE identified SEs with H3K27ac signal fold changes between WT and Mst KO ESC greater than 2 fold, these SEs were determined as unique SEs"。SE 的"独有"因此是一个信号强度阈值，而不是一个集合运算：一个在两组都被 ROSE 调用、但强度相差两倍以上的 SE，会被同时计入"WT unique"与"Mst KO unique"两边的候选池，这与结果部分"WT and Mst KO ESCs had 514 common SEs as well as 92 and 99 unique SEs respectively"的集合式表述并不一致——后者暗示 unique 是互斥的，前者显示它只是"差异大于 2 倍"。此外 ROSE 在多样本比较中通常要求重复以使用 stitched 模式，本文没有说明用了哪种模式、重复数是多少，也没有说明 H3K27ac 文库的测序深度是否可比，而 SE 调用对深度极其敏感。

### 影像定量只有 5 个核，阈值标准没有数值

`## 3D-Structured Illumination microscopy (3D-SIM) for super-enhancers` 一节对 Med1 凝聚体的定量写了两句关键的话："ROI (region of interest) is chosen in five different nuclei of WT or Mst KO ESCs"，以及凝聚体"were calibrated with spherical beads with mean short diameter > 0.7 μm"。前者意味着共定位的 Pearson's R 只基于 5 个核，且没有给出这 5 个核来自几个独立实验、是否有统计学比较；后者给出的 0.7 μm 只是一个下界，正文又说用"unified cut-off criteria such as mean short diameter and mean intensity of puncta"，但强度的具体阈值从未写出。结果部分"about ten Med1 calibrated spheres in Mst KO ESCs and only one sphere in WT ESCs"因此无法复算：读者不知道一个核里数到多少个球才算符合标准，也不知道这十比一是每个核的平均还是某一张图的计数。

### 无法核实（需补充材料）

Mst1/Mst2 双敲胚胎的完整繁育方案与基因型鉴定；各 ChIP-seq 与 RNA-seq 文库的生物学重复数与相关性；差异结合的统计检验（是否做过 IDR、DiffBind 或 edgeR 类分析）；对称阈值下的差异峰数；ROSE 的运行模式与 H3K27ac 文库深度；3D-SIM 的核数、独立实验数与凝聚体判定阈值的数值；p-YAP 或 p-Lats 的检测。以上均为决定结论能否成立的信息，正文与可见补充材料未提供，本批判无法核实。尤其是重复数一项：没有它，后面所有关于"结合增强"的讨论都只能算描述。

DeepSeek
