# PinX1 的微管结合与乙酰化经 RNA 聚合酶 I 预起始复合体协调核糖体生物合成（*Journal of Biological Chemistry*，2025）
证据基础：全文（*Journal of Biological Chemistry*，2025；DOI: 10.1016/j.jbc.2025.110465）

## 第一遍：统计单位、对照臂与两处硬性数据问题

### 五个视野被当成五个重复

Fig. 7D 的图注写："Five fields of cells for each sample were counted and analyzed using one-way ANOVA. Data are shown as mean ± SD (n = 5)." Fig. 6G 与 6J 的共定位比值同样是 n = 5，来源是同一张玻片的五个视野。视野之间共享同一批细胞、同一次染色、同一次成像，不独立；以此计算标准误会把误差压小，把 F 值抬高。真正独立的单位是"一次转染/一次分化/一次独立实验"，文中若能给出三次独立实验各取若干视野，并以后者为 n，结论会稳得多。同类问题也出现在 Fig. 2D 的 "triplicate experiments" 与 Fig. 7F 的 "triplicate"：是三个技术复孔还是三次生物学重复，图注没有区分。

### 公共数据库的比较被当成实验对照

Fig. 1A、1B 把 TCGA 的 COAD、READ 肿瘤与 GTEx 的正常结肠放在一起做非配对 t 检验。两组来自不同项目、不同取材与建库流程、不同病人构成，差异里混着批次与队列效应；在数百例样本上，即便真实差异只有几个百分点也会给出 p < 0.0001，而图注只标 ∗∗∗∗，没有效应量。Fig. 1C 换成 GSE20916 复核，做法相同。Fig. 1D 更极端：HPA 的正常结肠只有 n = 2，肿瘤 n = 21，用 Mann–Whitney U 检验比较两组平均光密度——两组各 2 例与 21 例，秩和检验的实际效能与代表性都极有限，且 HPA 图像来自不同染色批次，未做批次校正。

### 生存分析只给曲线，不给切点与风险比

Fig. 1F 的 Kaplan–Meier 来自 BEST 网络工具、基于 GSE29621。图注与正文都没有交代分组切点（中位数、最佳切点还是三分位）、随访时长、事件数、是否多因素校正，也没有给 HR 与 95% CI。最佳切点法在无校正时会系统性夸大生存差异，读者无法从文本判断用的是哪一种。

### 质谱鉴定里的两处不自洽

Methods 写"Peptide/protein identifications were filtered at FDR < 1% (minimum ratio count = 2)"。Mascot 是谱图—序列匹配的打分引擎，没有"ratio count"这一参数；ratio count 是 MaxQuant 在稳定同位素标记实验里用的计数。本文既未做 SILAC 也未做二甲基标记，因此这一参数无处安放，属方法段拼贴。更实质的是 Fig. 6A/6B：WT 与 6KQ 的互作组比较没有给重复数、没有给定量（谱图数或 LFQ 强度）、没有统计检验，只是"6KQ captured less"。以单次免疫共沉淀的银染胶条做互作组差异，最多只能算提示。

### 剂量单位与实验设计不匹配

Fig. 2H 与 Fig. 7A 写 "puromycin (10 mg/ml, 30 min)"，Fig. 5A 写 "TSA (1 mM)"。嘌呤霉素的常规工作浓度是 1–10 μg/mL，1 mM 的 TSA 比常用浓度高三个数量级。这两个数字若真按所写执行，细胞在 30 分钟内就会停止一切翻译、HDAC 抑制也会完全饱和，后续所有"特异性"解释都要重估。合理的推测是 μg/mL 与 μM 的笔误，但方法段与图注同时出错，读者无法自行校正。

### 统计报告方式

全篇只用 Student's t 检验、Mann–Whitney U 与单因素方差分析，没有多重比较校正（Fig. 6 一张图内比较了多个互作蛋白），没有效应量，精确 P 值被推到"a separate supplementary file"。这意味着读者无法在阅读图表时核对任何一个具体比较的 p 值。

DeepSeek
