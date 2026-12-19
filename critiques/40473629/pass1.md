# WDR45 经与 Caprin-1 相分离调控应激颗粒解聚（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-60583-x）

## 第一遍：研究方法与统计

### 蛋白组差异分析只用未校正的 t 检验

Methods 写 "We quantified differences of protein abundance between groups using log2 fold change and applied the Student's t-test to assess statistical significance"，保留标准是 log2FC > 0 且 p < 0.05。三重复孔的定量蛋白组，每个蛋白单独做 t 检验，等于在数千个蛋白上跑数千次检验；文中给的 FDR 0.01 只作用于质谱搜库的 PSM 与蛋白定量环节，与差异筛选不是一回事。以 log2FC > 0 作单侧门槛，也意味着任何微小上调都进入候选池。后续 Venn 图（Fig. 1b）以这份名单与 SG 核心组分取交集，交集的可靠性直接受制于这一步没有多重校正。

### 把液滴当样本做 ANOVA

Fig. 5e 的图注写 "WT: n = 72; R13P: n = 63; L98P: n = 43; ... S251 del: n = 56 from 3 independent experiments"，统计是 one-way ANOVA with Tukey。这里的 n 是液滴个数，不是独立实验次数。同一批蛋白纯化、同一块玻片上的几十个液滴彼此不独立，把它们当重复会使组间标准误被压低十几倍，Tukey 的校正也建立在错误的自由度上。真正可独立变异的单位是"一次纯化 + 一次成相实验"，即 3。同样的处理出现在 Fig. 5i 与 Fig. 4 的成相量化里。

### 手动计数没有盲法说明

Methods 交代 "cells harboring SGs were quantified manually, at least three fields per experiment were analyzed"，Fig. 1d、1f、3d 等图注写 "every treatment cell number > 200"。三个视野、每视野 200 个以上细胞、人工判读，却没有任何一处说明判读者是否知道分组、视野是否随机选取、边界细胞如何处理。SG 的解聚表型差异（例如 KO 与 WT 在恢复 1.5 h 的差距）恰恰是判读者预期方向的差异，缺盲法会系统性放大效应。

### R = 0.598 被称作 "strong positive correlation"

Fig. 5b 把八个 BPAN 突变的成相缺陷程度与患者发病年龄做相关，正文写 "Linear regression analysis revealed a strong positive correlation ... (Pearson correlation coefficient R = 0.598)"。八对数据点、只给 R、不给 P 值与置信区间，也未说明成相能力是从哪一张图、几次实验中取的哪一个统计量。R = 0.598 在 n = 8 时属于中等强度，"strong" 与数字不匹配。更要紧的是发病年龄的来源：图注写 "The age of onset for these symptoms is provided in parentheses after each mutation"，即逐个突变从文献中摘取，不同突变的年龄来自不同队列、不同判定标准，且女性患者存在 X 染色体失活比例的个体差异，这些变异全部被压进一个点。

### 单病人细胞系与"年龄匹配对照"

患者 iPSC 只有一条系（CIPi005-A，c.827+1G > A，p.Ala276AlafsTer1），对照是 "age-matched control"，Fig. 6b 写 "Data were performed with three biological repeats"。三次生物学重复是三次分化，还是一条系的三次染色，文中没有区分；单病人单对照的设计无法把"WDR45 突变"与这条系在重编程、分化效率上的偶然差异分开。要支撑"患者神经元 SG 恢复延迟"，至少需要第二条独立患者系或 CRISPR 校正后的同基因对照，本文给出的是后者的一部分——把患者突变回补到 U2OS KO 细胞（Fig. 6d、e），而不是回补到患者 iPSC。

### FRAP 的分组样本量与配对方式

Fig. 2h、2n 的 FRAP 分别用 n = 7 与 n = 17，检验写 "paired and two-sided t-test"，但配对的是什么没有说明——若把同一液滴在漂白前后的荧光强度配对，得到的是"恢复确实发生"，而不是"加不加 Caprin-1 有差异"。组间比较本应采用非配对检验或对每条曲线的平台值做混合效应模型；此外 n = 7 与 n = 17 的悬殊也提示两条曲线的取样条件不同，正文却以 "significantly lower" 一语带过。

### 没有统计方法小节

全文统计信息散落在 Methods 各处与图注，没有独立小节汇总检验选择、正态性/方差齐性判断、多重比较策略与软件版本（只提到 GraphPad 与 Fiji）。对一个同时含蛋白组、成像、体外成相与患者细胞的研究，这是结构性缺失。

DeepSeek
