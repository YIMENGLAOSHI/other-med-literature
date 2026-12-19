# Hspb1 在帕金森病铁死亡中的双相作用（*Theranostics*，2024）
证据基础：全文（*Theranostics*，2024；DOI: 10.7150/thno.98457）

## 第一遍：研究方法与统计

### 同一个实验出现了两个 MPTP 剂量

Methods 的 “Agent treatments” 写 “received 4 intraperitoneal injections of MPTP-HCl (23.4mg/kg) at 2-h intervals over a single day”；Fig 2A 的图注写 “Eight-week-old C57BL/6 mice were administered intraperitoneally with MPTP (20 mg/kg) or saline (as a vehicle) four times at 2 h intervals on the first day”。同一批体内实验的剂量不可能既 23.4 又 20 mg/kg。这不是小数点级别的差异——MPTP 的剂量-效应曲线很陡，3.4 mg/kg 的差距足以改变多巴胺能神经元丢失的幅度，而全文所有体内结论（行为学、TH 计数、存活率、Hspb1 时程）都建立在这一批动物上。

### 行为学取“最好的一次”，五个终点都不校正

杆测试做 3 次取最短时间，转棒与挂线各做 3 次取最长时间（Methods, Behavior tests）。取极值会压缩组内方差，使组间差异更容易达到显著；对一组以星号为主要报告方式的行为数据，这种处理会系统性抬高 I 类错误。同一批小鼠还做了杆、转棒、挂线、尾悬、旷场五个终点（旷场又分总路程与中央区进入次数），n 为 8 到 12，全文没有任何多重比较控制。存活率单独一组 n=12，也没有写生存曲线的检验方法。

### 单细胞数据用核当统计单位

人源数据来自三个公共数据集（GSE178265 的 37 例非 PD 与 34 例 PD、GSE157783 的 6 与 5、GSE166790 的 2 与 1，合计 45 与 40）。差异表达用 Seurat 的 FindAllMarkers，即核水平的 Wilcoxon 秩和检验；随后从各细胞类型取“前 100 个上调基因（p<0.001，fold change >0.3）”取交集，得到 Hspb1、Hsph1、Hibch。这里有三层问题叠在一起：检验单位是核不是供体（每例供体贡献成百上千个核，p 值随核数任意缩小）；阈值写成 “fold change >0.3”，而 0.3 倍的倍数变化在量纲上不成立（究竟是 0.3 倍、1.3 倍还是 log 值 0.3，文本没有说明）；三套数据集的供体年龄、性别、死后间隔、测序深度都没有作为协变量进入模型，Harmony 只处理批次。

### 自己的 RNA-seq 没有分析流程

Methods 有一节标题叫 “Whole-genome sequencing analysis”，内容却是 poly-A 富集、片段化、cDNA 合成、接头连接、400–500 bp 片段选择、NovaSeq 6000 测序——这是标准 RNA-seq 建库，没有任何全基因组测序成分。更关键的是缺后续：没有比对工具、没有参考基因组版本、没有定量方法与归一化方式、没有每组测序的动物数、没有重复间一致性。差异基因的判定写作 “fold change threshold of ±1.2 and p-value < 0.05”，FDR 未提。Fig 3A 的 315 与 616 这两个数字（MPTP 影响 315 个基因、CFA 逆转 616 个）因此无法被任何人复算。

### 两个细胞模型的剂量与纯度都对不上

iPSC 来源的多巴胺能神经元由单一细胞系 nciPS01（P35–55）分化，Floor-plate 方案得到 86.13% TH+ 神经元（Fig S4A–S4C）；另一套两步法得到约 92% β-tubulin III+ 神经元，其中约 12% TH+、8% 星形胶质细胞。实验里 MPP+ 在 iPSC 神经元用 600 μmol/L、36 小时，CFA 用 50 μmol/L；在 SH-SY5Y 里 MPP+ 用 300 μmol/L、CFA 用 100 μmol/L。两套模型的剂量差了一倍，正文没有给依据——没有测 DAT 表达量、没有测 MPP+ 摄取速率、没有做剂量-反应曲线来确定各自的 EC50。对“同一机制在两个模型中一致”这一叙述，剂量不可比是一个实质缺口。

### CRISPR 敲除的对照链不完整

Hspb1-KO 与 Nrf2-KO 的 SH-SY5Y 由 CRISPR/Cas9 生成，Methods 只写“用 crispor 设计 gRNA、流式分选单克隆、Sanger 测序筛选”。没有 gRNA 序列、没有克隆编号、没有脱靶预测与验证、没有蛋白水平的敲除确认（只提 Sanger），也没有说明 WT 对照是同批未转染细胞还是转染空载体的克隆。对以“基因缺失后保护消失”为核心论据的实验，克隆层面的对照是必需的。

### 铁死亡这个前提本身没有被药理学确认

全文判定铁死亡的依据是脂质过氧化（C11-BODIPY、MitoPeDPP）、Fe2+（FerroOrange）、MDA 与 GPX4 表达下降。但铁死亡的经典判据是“可被铁螯合剂或亲脂性抗氧化剂（如 Ferrostatin-1、去铁胺）挽救，且不被凋亡/坏死/焦亡抑制剂挽救”。全文没有出现任何这类阻断实验，也没有 GPX4 条件敲除或 ACSL4 的干预。因此“MPTP 引起的是铁死亡”在本文里是由标志物推断的，而不是由可挽救性证明的；二氢乙锭、DAF-FM 这类探针本身也有非特异性问题（DHE 可被超氧以外的氧化剂氧化，DAF-FM 对 NO 的定量受 pH 与金属离子干扰）。

### 同一面板里的 n 是一个跨度

Fig 2E–F 报 TH 阳性神经元的体视学计数，图注写 “n = 5-14 mice per group”。一组实验里各组的动物数在 5 到 14 之间摆动，差别接近三倍，而这是全文“多巴胺能神经元是否被保住”的核心读数。n 为什么不等、哪些组少、少的原因（切片质量、灌注失败还是中途死亡）都没有交代；在这种不均衡下，同样大小的均值差会因为方差估计不同而得到不同的显著性。Fig 2D 的存活率写 n=12 只/组，与同一实验的 5–14 又对不上，读者无法判断这些小鼠是不是同一批。

### 无法核实（需补充材料）

MPTP 的真实剂量（23.4 还是 20 mg/kg）；每组测序的动物数与是否混池；RNA-seq 的比对与定量流程；差异基因的 FDR；snRNA-seq 的供体级协变量；DEG 阈值中 fold change 的定义；HMC3 细胞的来源、培养条件与鉴定（Methods 的 Cell culture 只写了 hPSC 与 SH-SY5Y）；CRISPR 的 gRNA 序列、克隆号与脱靶评估；铁死亡阻断实验是否做过——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
