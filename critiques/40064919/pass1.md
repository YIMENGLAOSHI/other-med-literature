# KAT7 巴豆酰化与乙酰化的竞争性拮抗影响前中心粒形成与结直肠肿瘤发生（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-57546-7）

## 第一遍：研究方法与统计

### 两组相互独立的荷瘤小鼠用了配对 t 检验

Fig. 8 的异种移植实验是把稳定转染 KAT7-WT 与 KAT7-K432R 的 HCT116 细胞分别注射到两组不同的 BALB/c 裸鼠，"n = 9 mice for each group"。图注对 j 面板写 "Two-tailed paired student's t-test was used"，对 m、n 面板同样写 "Two-tailed paired student's t-test was used"。两组来自不同动物、不同注射，个体之间没有任何配对关系，配对检验在这里没有配对结构可以消去个体差异，其结果等价于把组内变异当作组间变异来处理，通常会给出偏小的标准误与偏小的 P 值。这一处错误出现在三个面板、两处图注，不是笔误。同一张图里 a–i 的细胞实验用 "Two-tailed unpaired student's t-test" 或 "One-way ANOVA"，说明作者知道 unpaired 与 paired 的区分，只是在动物数据显示处用反了。

### 三处组学各只有一次生物学重复

Fig. 6a 图注写 "n = 1 biological replicate"，而该面板承载的是 632 个上调、1157 个下调基因的全部分类；RNA-sequencing 一节的阈值写作 "A fold change ≥ 1.5 was used to define differentially expressed genes (DEGs) and p < 0.05 corrected for false discovery rate (FDR)"——单次重复、每组一个样本，组内方差无从估计，FDR 校正所依赖的 P 值分布失去前提。同样的问题出现在 Fig. 3a（KAT7 乙酰化位点的质谱鉴定，"n = 1 biological replicate"）与 Fig. 5b（TAP 纯化后鉴定 HDAC2 的质谱，"n = 1 biological replicate"）。"Statistics and reproducibility" 一节也承认 "The results of all the experiments were repeated at least three times ... except for mass spectrometry and RNA sequencing"。K432 这个位点的整个论证起点，就是这一次质谱与一次突变体筛查。

### ChIP-seq 的三个百分比加起来不到百分之百

Results 写 "5851 KAT7-binding regions of genes were detected"，随后写 "23.68%, 33.28% and 35.13% of the KAT7-binding regions are located in gene promoters, intronic and intergenic regions, respectively"。三个数相加为 92.09%，余下 7.91%（约 463 个区域）没有归属；而 ChIP-seq 的基因组注释通常必须覆盖到 TTS、UTR、重复序列等类别，本文一处未提。此外，这 5851 个峰来自公共数据集 GSE33007（RKO 细胞），而 RNA-seq 来自 HCT116 细胞的 KAT7 敲低，"324 genes"的交集是两个不同细胞系、两种不同扰动方式的交集。细胞系不匹配在染色质领域是实质性问题：KAT7 的结合谱与组蛋白乙酰化景观在 RKO 与 HCT116 之间存在差异，交集基因的功能富集不能直接读作"HCT116 中 KAT7 直接调控的靶基因"。

### 比例型数据的统计单元不清

Fig. 7b 图注写 "The proportion of cells with the indicated numbers of foci were counted. Two-tailed unpaired student's t-test was used ... Each bar represents mean ± SD"；正文写 "approximately 42.1% of HCT116 cells treated with etoposide exhibited either none or only one centriole"。图注另写 "A total of 300 cells were captured ... n = 3 independent biological replicates"，但未说明 300 是每次重复 300 个细胞还是三次合计 300 个。若每次重复计数 300 个细胞，则统计单元应是"每次重复的比例"（n=3），此时以比例作 t 检验尚可但效能极低；若把 900 个细胞当作独立观测，则属典型的伪重复。Fig. 7d 更复杂：它比较的是同一批细胞在"0 个、1 个、2 个、>2 个中心粒"四类中的分布，四类互为补集，用 one-way ANOVA 逐类比较忽略了多项分布的结构。

### 位点归属依赖泛抗体加突变体，缺位点特异试剂

作者在鉴定 hMOF 一节的开头自陈 "Due to the poor antigenic epitope, we failed to generate a site-specific antibody against KAT7 acetylation and crotonylation at residue K432 ... we had to resort to using a pan-crotonylation antibody"。这意味着所有"K432 被巴豆酰化"的判断，都是"免疫沉淀拉下 KAT7 → 泛巴豆酰化抗体显色 → K432R 突变后信号不升"这一间接链条。泛抗体无法区分同一条蛋白上的多个修饰位点，因此"K432R 后信号不升高"只能说明该位点是主要贡献者，不能说明它是唯一或特异的位点；而 Fig. 3c 显示四个 K→R 突变都能降低总乙酰化信号，说明 K401、K415、K462 也贡献乙酰化，K432 的"竞争位点"地位并未被独立验证。

### 患者样本的定量方式与事件数

Results 写 "we collected colon tumor tissues and matched adjacent noncancerous colon tissues from 153 CRC patients"，Fig. 1e 图注写 "n = 1 biological replicate due to the precious and limited tissue sample"，Fig. 1f 的办法是 "KAT7 expression levels in normal adjacent tissues were set as 1, and KAT7 expression levels in CRC tissues were set as the gray value ratio of CRC tissue to normal tissue"。以配对癌旁作内参是一个可辩护的选择，但它同时消除了跨患者比较的可能：两名患者"比值相同"可以对应完全不同的绝对水平，而后续的 KM 分组恰恰要跨患者比较。PTM 分析从 153 对中取 74 对，条件是 "the difference in KAT7 expression between malignant CRC tissues and matched adjacent normal tissues was less than ±1.5-fold"，即先按表达差异筛掉一半样本，再在剩余样本中按修饰高低分组。全文没有报告随访时长、死亡事件数与删失比例，Fig. 1g、1i–k 的 KM 曲线因此无法评估效能，也没有多变量 Cox（分期、年龄、MSI、辅助治疗）与 HR/CI。

### 动物实验的设计要素缺失

"Mouse tumor models" 一节给出 4 周龄雄性 BALB/c 裸鼠、皮下注射 1 × 10⁶ 细胞、每 3 天测径、第 19 天处死、最大瘤径 2000 mm³ 的终止标准（这一条是加分项），但没有随机化方法、没有分组隐藏、没有测量者盲法、没有样本量依据，也没有说明 9 只/组是如何定出来的。18 只小鼠、两个组、单一细胞系、皮下而非原位，能支持的只有"K432R 细胞的成瘤能力低于 WT"，不能支持"降低 KAT7 HAT 活性抑制结直肠肿瘤发生"这一跨越到"肿瘤发生"的表述。

### 无法核实（需补充材料）

RNA-seq 的重复数与 632/1157 个基因的原始 P 值分布（Supplementary Data File 2 是否含完整统计列）；ChIP-seq 剩余的 7.91% 区域归属；324 个交集基因在 HCT116 中的结合验证；泛抗体批次与特异性验证；153 例患者的随访时长、事件数、分期与治疗；74 对样本的筛选是否引入选择偏倚的敏感性分析；异种移植的随机化与盲法记录；crotonyl-CoA ELISA 的方法学验证——正文与所据文本所列补充材料均未提供，本批判无法核实。

DeepSeek
