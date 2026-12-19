# 心肌细胞线粒体来源囊泡作为应激反应器（*Cell Communication and Signaling*，2025）
证据基础：全文（*Cell Communication and Signaling*，2025；DOI: 10.1186/s12964-025-02547-8）

## 第一遍：研究方法与统计

### 一粒囊泡算一次观测

图注里反复出现 "n = 60 MDVs from 40 cells examined over three independent experiments"、"n = 17 MDVs from 10 cells"、"n = 32 cells"、"n = 25 cells"、"n = 30 MDVs"、"n = 39 MDVs"。统计单元在囊泡、细胞、视野之间来回切换，而独立的生物学单位本应是大鼠或心脏。同一张共聚焦图里的 30 个囊泡共享同一次染色、同一台 STED、同一组激光功率，把它们当作 30 个独立观测做 t 检验或方差分析，标准误会按根号 30 缩小。作者在图注里交代了"来自几次实验"，但没有说明统计时是否先把每只动物/每次实验的均值聚合。对"数量增加"这类核心结论，细胞级 n 会系统性放大显著性。

### 同一个基线在两次实验里差近一倍

Fig. 4B 的生理性刺激实验，对照组的 TOM20⁺ MDV 为 1.34 个/30 µm²；Fig. 4E 的病理刺激实验，对照组为 0.80 个/30 µm²。两处都是成年大鼠心室肌细胞、都用 mCherry-TOM20 与同一套计数规则，基线却差 1.7 倍。讨论的局限性一节又写基线频率为 "1–3 per 30 μm²"。这说明批间波动本身就有近两倍量级，而部分处理效应（如 LPS 的 2.36 与 Tm 的 2.32 之间）小于这一波动。文中没有按批归一化，也没有把"批"作为随机效应放进模型。

### 以膜连续性定义 MDV，只数得到正在出芽的

Methods 把 MDV 定义为"直径 70–150 nm、与线粒体膜连续、电子密度可区分单/双膜"的囊泡。这个定义把"已脱离、正在胞质中移动"的囊泡排除在外，而后者恰恰是功能上更重要的一群。TEM 计数因此是"出芽事件数"的下界，而不是 MDV 总数；同一节又说"for 300 µm² area, the average number of MDVs was calculated"，但没有说明每个心脏取几个 300 µm² 视野、如何避开切片边缘与收缩带。两位盲法评分者的一致性（kappa 或 ICC）也没有报告，而 70–150 nm 的判别在 9300× 下对评分者的经验相当敏感。

### 六种刺激只有一个浓度、一个时点

H₂O₂ 100 µM、Dox 25 µM、CoCl₂ 600 µM、LPS 10 µg/mL、Tm 1 µg/mL，全部处理 60 min；生理性刺激琥珀酸 200 µM、苹果酸 20 mM 也是 60 min。没有剂量—反应曲线，没有时间进程（除 H₂O₂ 的 300 s 活细胞成像外）。因此"MDV 数量随应激增加"只能说在这六个点上成立，无法判断是否存在阈值、饱和或双相反应。作者用这六个点合并出"应激越强、MDV 越多"的印象，但图中 2.32 到 2.88 的跨度与基线批间差同量级。

### 外加囊泡不等于细胞内囊泡变多

Fig. 5 的设计是：纯化心肌 MDV，用 PKH67 标记，加到新生大鼠心肌细胞上 24 h，再做 RNA-seq。这一操作增加的是"外源囊泡的摄取量"，而结论句写的是 "an increase in the number of MDVs in cardiomyocytes"。内源性生成与外源性摄取在机制上完全不同：前者受 Drp1、Snx9、MIRO 等调控，后者走内吞途径。文中没有测处理后细胞内 TOM20⁺ 囊泡的数量，也没有剂量—反应，唯一的功能桥接是 Drp1 敲低那一组（Fig. 5O–P），而那一组的读出是 CHOP 蛋白，不是囊泡数。

### PKH67 的信号不能证明囊泡完整进入

PKH67 是亲脂性染料，会从标记膜上脱落并转移到细胞膜与其他膜结构上，这是活细胞示踪的已知局限。Fig. 5B、5C 显示"外源 MDV 进入线粒体与细胞核"，但单凭绿色信号无法区分"完整囊泡被内吞并转运"与"染料转移到内源膜"。要支撑前者，需要用囊泡内腔标记（如荧光蛋白标记的 cargo、pH 敏感染料）或电镜免疫金标记；文中两者都没有。细胞核内出现强绿色信号尤其需要排除染料转移这一解释。

### Drp1 敲低是广谱干预

Fig. 5O–P：siDrp1 降低 TOM20⁺ MDV 数，并在 Tm 诱导的 ER 应激下降低 CHOP。作者由此写 "Drp1 knockdown alleviates the ER stress in cardiomyocytes partially due to the reduction of MDV number"。但 Drp1 同时控制线粒体分裂、线粒体自噬与过氧化物酶体分裂，敲低它不可能只减少 MDV；文中也没有做"Drp1 敲低 + 外源 MDV 回补"这类解耦实验。用一个上游广谱干预的效应去指认下游某一群囊泡的作用，因果链在这一步断开。

### RNA-seq 的阈值两处写法不同，两组 n 也不等

Methods 写 "The screening criteria for significant DEGs were P < 0.05 and |log2FoldChange| ≥ 1; the Padj value was used for further analysis"，Results 写 "2,382 differentially expressed genes ... (Padj < 0.05, |log2FoldChange| ≥ 1)"。到底是未校正 P 还是校正后的 Padj 作为筛选门槛，两处不一致。图注又写 "n = 3 in SVs group, n = 6 in MDVs group"，两组样本量不等且未配对；若 6 个 MDV 样本来自 3 次实验的两次重复，则独立性也不成立。

### 无法核实

每只大鼠/每个心脏对应的细胞数与视野数；TEM 两位评分者的一致性统计；每次实验的基线 MDV 计数与批间校正方式；外源 MDV 的给药剂量（颗粒数或蛋白量）；PKH67 标记效率与染料转移对照；Drp1 敲低效率的定量；RNA-seq 的 3 对 6 是否配对；蛋白组学的重复数。以上均无法从本文本核实。

DeepSeek
