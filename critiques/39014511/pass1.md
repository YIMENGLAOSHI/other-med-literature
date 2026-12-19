# H3K27ac 作为多柔比星诱导心脏毒性基因激活的分子开关（*Clinical epigenetics*，2024）
证据基础：全文（*Clinical epigenetics*，2024；DOI: 10.1186/s13148-024-01709-8，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 四组设计全部用两组 t 检验收口

`Statistical analysis` 一节写 "Quantitative data were demonstrated as means ± SD. A two-tailed Student's t-test was used to analyze the difference between two groups unless specifically stated in the legends."。但体内实验是明确的四组："Group I (Control group) ... Group II (C646 group) ... Group III (Dox group) ... Group IV (Dox + C646 group)"，体外同样是 DMSO、C646、Dox、Dox + C646 四组并行。四组设计里最关键的两个比较——"Dox 与 Control 的差异"和"Dox + C646 与 Dox 的差异"——在统计上都是同一批数据的多重比较，用逐对 t 检验而不做校正，I 类错误随比较次数累积。图注中偶见 "one-way ANOVA" 之外的处理并未出现在方法节，CUT&Tag 的 "two-tailed Wilcoxon test" 也只写在各图图注里，方法节的统计描述与图注不一致。对一个以"某药逆转某表型"为主张的研究，正确做法是双因素方差分析并检验交互项（Dox × C646），交互显著才说明 C646 的作用依赖于 Dox。

### 在体实验的动物数从未出现

Fig. 4 的图注逐条列出 "Ejection fraction (C) and fractional shortening (D) data"、"Left ventricular internal diameter at end systole (E) and left ventricular volume at end systole"、"CKMB ... (G) and LDH ... (H)"，全篇没有一处写每组几只小鼠。相比之下，体外实验的 n 写得相当齐："n = 6 per group"、"n = 3 per group"、"n values are 8, 9, 9, 8, respectively"。这种反差说明作者并非不会报 n，而是漏掉了最重要的那组。在体部分的统计量（EF、FS、LVIDs、LVVs、CKMB、LDH 六个指标、四个组）如果每组只有 3–5 只，多个指标的"显著"很可能经不起重复；读者连判断这件事的机会都没有。超声测量虽写 "measured by an investigator blind to the allocation of treatment"，是全文少见的盲法声明，但没有 n 与效应量，盲法的价值也无法兑现。

### 组蛋白修饰的归一化方式没有交代

`Western blot` 一节列出抗体："γH2AX (1:1000, cst), H3K27ac (1:1000, Abclonal), cleaved caspase3 (1:1000, cst), BCL-2 (1:1000, Abclonal), GAPDH (1:1000, Proteintech), ACTIN (1:1000, Proteintech), Acetyl-Histone H3 (1:1000, Abclonal)"。问题在于 H3K27ac 是以什么为内参加以归一化的：组蛋白修饰的丰度变化必须以总组蛋白 H3（或总蛋白染色）为分母，用 GAPDH/ACTIN 这类胞质管家蛋白归一化会引入系统偏差，因为 Dox 本身改变细胞总蛋白合成与降解。文中没有一句话说明归一化策略，也没有报告总 H3 的灰度。同样，Ac-H3 与 H3K27ac 是两个不同抗体、不同膜，两者之间"Ac-H3 下降所以 H3K27ac 下降"的推论（"C646 ... has been shown to effectively reduce the acetylation of histone H3 (Ac-H3), which conclusion was validated in Dox-induced cardiomyocytes"）跨了两张膜。

### 体内"全局 H3K27ac 升高"缺 spike-in 校正

CUT&Tag 一节写 "Dox treatment increased the total number of H3K27ac peaks (Fig. 5B), as well as the global H3K27ac signal (Fig. 5C)"。CUT&Tag 与 ChIP-seq 一样，全基因组的信号强度受细胞投入量、转座酶效率、抗体效价与测序深度共同影响；要主张"全局升高"，必须加入外源染色质 spike-in（如 Drosophila 或 E. coli 基因组）做跨样本归一化，否则"全局升高"与"某样本投入的细胞更多"在数据上无法区分。方法节的 CUT&Tag 流程（"49 μL BF3-Tag buffer and 1 μL pA/G-Transposome"、"2 μL 15× Terminate Solution"）写得很细，却没有一句提到 spike-in。同样，"9922 loci showed increased H3K27ac signal"这一数字的分母是全部 peak，而 peak 数是随测序深度变化的，Dox 组 peak 更多（Fig. 5B）本身就可能来自文库复杂度差异。

### 体外浓度与体内剂量之间没有桥接

体外用 "1 µM Dox for 24 h" 处理新生大鼠心肌细胞，C646 的体外筛选浓度是 "0 to 10 μM"、"At a dose of 10 μM, C646 significantly reduced H3K27ac levels"，体内则是 "C646 injections (5 mg/kg) twice a week" 与 "doxorubicin (Dox) injections (5 mg/kg) once a week for 4 weeks (total cumulative dose: 20 mg/kg)"。三组数字之间没有任何药代动力学桥接：没有 Dox 的血浆或心肌组织浓度，没有 C646 的血浆浓度或心肌内暴露量，也没有剂量—反应关系（体内只用了一个 C646 剂量）。因此"体外 10 µM 有效"与"体内 5 mg/kg 有效"是两个独立观察，"C646 通过抑制 H3K27ac 保护心脏"这一因果句缺少"体内确实抑制了心肌 H3K27ac"的直接证据——Fig. 4 只测了 EF/FS/LVIDs/LVVs/CKMB/LDH，没有测在体心肌的 H3K27ac 水平。

### 差异表达分析没有给出最终阈值

RNA-seq 部分写 "When using a fold change cutoff ranging from 1.5 to 8, the total number of upregulated genes was higher than that of downregulated genes, particularly for genes with a fold change of 8 (Fig. 6B)"。这是一段分布扫描描述，不是阈值声明：正文没有说明最终用哪一个倍数变化阈值定义"Dox_H3K27ac-upregulated genes"，也没有给出校正后的显著性标准（padj 或 FDR）。`RNA-seq data analysis` 一节只写 "Htseq-count (version 2.0.1) was used to calculate gene-specific read counts, then the differentially expressed genes were calculated"，连检验方法（DESeq2、edgeR 还是其他）都没有点名。后面所有"整合 H3K27ac 与 RNA-seq"的结论——包括 72 个凋亡基因、Egr-1/Adam17/Dusp6/Ddit4/Angptl4 的候选名单——都建立在这套未声明的阈值上。阈值若收紧到 2 倍，候选基因列表会明显缩短；若只看 padj < 0.05 而不设倍数，列表又会膨胀。读者无法判断作者选了哪一版。

### 细胞实验的"批次"概念缺失

体外实验的 n 写得很勤（"n = 6 per group"、"n = 3 per group"、"n values are 8, 9, 9, 8"），但没有一处说明这 6 或 3 是"同一次原代分离内的复孔"还是"独立原代分离的批次"。新生大鼠心肌细胞每次分离来自不同窝、不同日龄的动物，批次间差异往往大于处理效应；若 n 指复孔，则统计单元是孔而不是动物，结论的可重复性没有经过任何检验。方法节写 "Neonatal rat cardiomyocytes (NRCMs) were isolated from the ventricles of rats (1–3 days old)"，未提批次数。这一点与图注中"n = 3"与"n = 6"在不同面板之间跳动的现象结合起来看，更像是按需选择复孔数，而非预先规定。

### 无法核实（需补充材料）

在体各组小鼠只数；EF、FS、LVIDs、LVVs、CKMB、LDH 的具体数值与效应量；H3K27ac 的归一化内参；CUT&Tag 是否有 spike-in 与文库复杂度指标；C646 在心肌内的暴露量与靶点占据；Dox 的心肌组织浓度；C646 单用在体外的细胞活力（CCK-8 图注只写 "after Dox treatment with or without C646"，无 C646 单独组）；RNA-seq 的差异基因阈值与统计模型——正文与图注均未提供，本批判无法核实。

DeepSeek
