# TPRA1 作为溶瘤病毒 M1 的新型受体与疗效预测生物标志物（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202510597，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 全库筛选只有一轮生物学重复，富集基因的假阳性无从估计

"Pooled sgRNA Screen" 一节写：文库含 30848 条 sgRNA、覆盖 3283 个膜蛋白基因，MOI 0.3 转导，约 2×10⁷ 细胞以 MOI 0.25 做第一轮 OVM 选择，存活细胞扩增到约 10⁷ 后再以 MOI 0.5 做第二轮；两轮都在同一个细胞池里连续进行，没有第二个独立的文库转导与筛选。读数据时被排除的只有"对照文库中 read counts 低于 50"的 sgRNA。于是"两轮均富集"这一条筛选标准，靠的是同一批细胞的两次连续压力，而不是两次独立实验的重复；在此基础上再挑出的六个候选（CALY、SH3GL2、DST、IGSF1、NRXN1、TPRA1），其富集倍数与 FDR 在正文中一个都没有出现。对一个以"筛选"为起点、后续全部机制都围绕单一候选展开的研究，这一步的统计稳健性决定整篇文章的入口是否牢靠。

### 细胞学图注没有一处给出每组样本量

从 Figure 1 到 Figure 6，细胞与分子层面的图注统一以 "The data are representative of three experiments" 收尾，没有一条写出每组孔数、独立实验批次数与误差棒定义。而 "Statistical Analysis" 一节声明 "Data are expressed as mean ± standard deviation (SD)"，图注却既不标 SD 也不标 SEM。这不只是格式问题：Figure 1B 的六个候选过表达比较、Figure 1C–1F 的多细胞系敲除与回补，都是组间差异百分之几十的结论，没有 n 与离散度，读者无法判断某个细胞系里的"显著"是不是三个复孔内部的差异。

### 肿瘤体积用"终点单因素方差分析"，纵向数据被压成一个点

"Statistical Analysis" 明确写 "Tumor volumes were analyzed using one-way ANOVA at the terminal endpoint"。Figure 5D 与 5G 展示的是每 2–3 天测量一次的生长曲线，其中包含治疗组与对照组的分离时序；只取终点做一个单因素方差分析，等于丢弃时间维度，也无法处理中途因肿瘤超过 2000 mm³ 而安乐死的个体。生存分析用 log-rank（Figure 5E），但正文没有交代"事件"如何定义——是死亡、还是肿瘤达阈值即安乐死即算事件；也没有给出每组的事件数与删失数。UMUC3 模型 n = 7、PC-9 模型 n = 6（Figure 5C、5F），每组不足十只，且正文未说明这两组体内实验是否做过第二次独立重复。

### 三个相关分析都没有分母与统计量

生物标志物一节的三条核心证据全部是相关：Figure 6A 用 CCLE 乳腺癌细胞系的 OVM 药敏 AUC 对 TPRA1 mRNA 作图；Figure 6B 用 12 个同种移植模型的肿瘤生长抑制率对 TPRA1 蛋白作图；Figure 6C 用病人来源离体组织的药敏对 TPRA1 表达作图。三处的正文都没有给出细胞系数量、模型数量之外的样本数、相关系数与 P 值；Figure 6C 的图注只写 "R2: Pearson's coefficient of determination"，正文没有把这个 R² 写出来，也没有给病人例数。Figure 6B 的 12 个模型是本文唯一能同时提供"表达"与"疗效"配对数据的体内材料，却没有做多因素分析，也没有把已知的 MXRA8 表达与 ZAP 状态纳入。

### 结合亲和力的单位与传感器设置都需澄清

正文写 BLI 测得 "an affinity of ≈91 nm"，Figure 3B 图注写蛋白浓度为 "(8 µm)"，两处单位的大小写与量级都不规范（应为 nM 与 μM）。方法里 "Biolayer Interferometry (BLI)" 一节写用 APS 传感器 "loaded with OVM in PBS for 540 s"，即以静电吸附方式把完整病毒固定在传感器表面，再以 1:1 模型拟合得到 kon、koff 与 Kd。病毒颗粒是非均一的、多价展示 E1/E2 的客体，用 1:1 模型拟合多价结合，得到的 Kd 只能视为表观值；正文没有给拟合残差、没有给 kon/koff 数值，也没有做"空传感器"以外的非特异结合对照（方法只提到"empty APS sensors"这一项）。

### 感染剂量在各图之间不统一，跨图比较缺少共同基准

Figure 1B 用 0.01 MOI、48 hpi；Figure 1C 的 Hs 578TΔMXRA8 用 1 MOI、24 hpi，HEK293 用 2 MOI、24 hpi；Figure 1D 与 1E 用 1 MOI、48 hpi；Figure 3H 用 0.1 MOI、48 hpi；Figure 5A、5B 用 0.1 MOI、72 hpi。每个实验内部的对照是同批同剂量的，这一点没有问题；但全文反复用"感染率下降/上升多少"来累积证据链，而不同 MOI 与不同时间点下，病毒的进入、复制与细胞病变所处的阶段完全不同，读者无法把这些百分比放到同一把尺子上。此外 Figure 2C、2D 的病毒结合与内化用 qRT-PCR 定量并以 β-Actin 归一化，病毒基因组 RNA 与细胞 mRNA 的提取回收率并不相同，方法里没有加外源 spike-in 对照来说明归一化的可靠性。

### 无法核实（需补充材料）

筛选两轮的 sgRNA 计数表与富集倍数、FDR；每个细胞学面板的 n、独立实验批次数与误差棒定义；体内实验是否重复、每组事件数与删失定义；CCLE 细胞系数量、离体病人组织例数与三个相关分析的 r、P、R²；BLI 的 kon/koff 与拟合质量；proteinase K 处理只去除表面病毒的正对照；β-Actin 归一化的回收率验证；TPRA1 与 MXRA8 双敲除的上位性实验——以上正文与图注均未提供，本批判无法核实。

DeepSeek
