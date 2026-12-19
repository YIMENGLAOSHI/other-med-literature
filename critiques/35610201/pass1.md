# 破坏 β-catenin 介导的负反馈增强 cAMP 诱导的胶质瘤干细胞神经元分化（*Cell Death & Disease*，2022）
证据基础：全文（*Cell Death & Disease*，2022；DOI: 10.1038/s41419-022-04957-9，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 只有两株细胞系，且来源信息被推到补充图

"Cell culture and reagents" 一段写 "GSC1 and GSC11 cell lines were derived from human GBM tumor samples and were characterized as reported previously (also in Supplementary Fig. S1)"。全文没有交代这两例患者的年龄、性别、IDH 与 MGMT 状态、原发还是复发、是否接受过放化疗。胶质瘤干细胞的行为高度依赖这些背景，而本文的全部体外结论都建立在这两株细胞上，体内实验也只用了它们。两株细胞既不足以代表 GBM 的分子分型谱，也无法判断"cAMP 诱导神经元分化"是普遍现象还是这两株细胞的特例。补充图 S1 在本批判所据文本中不可见，因此"已表征"这一说法无法核对。

### 试剂只给储备浓度，工作浓度缺失

"Cell culture and reagents" 一段给出的是储备液浓度："dbcAMP (100 mM, dissolved in double distilled water)"、"forskolin (20 mM, dissolved in DMSO)"、"Luteolin (25 mM, dissolved in DMSO)"、"FH535 (20 mM, dissolved in DMSO)"。正文从未说明细胞实验的终浓度是多少 μM，而体外剂量是判断"生理相关性"的唯一依据。体内部分给了剂量（dbcAMP 20 mg/kg、Luteolin 20 mg/kg、FH535 5 mg/kg），但体外与体内之间没有任何换算或血药浓度数据衔接。读者能复现溶剂，不能复现暴露。

### 皮下瘤的六组剂量描述在文本中断裂

"Subcutaneous and intracranial xenograft models" 一段写 "the mice were randomly divided into six groups (n = 8). These six groups were injected intraperitoneally once per day with vehicle, 20 mg/kg dbcAMP, 20 mg/kg. Luteolin, 5 mg/kg FH535, dbcAMP+FH535, or Luteolin+FH535 respectively for 14 days"。第二个 "20 mg/kg" 之后是一个句号，紧接着才是 "Luteolin"，读者无法确定 Luteolin 的剂量是 20 mg/kg 还是被截断的数值。六组、每组 8 只、腹腔给药 14 天，这一段的剂量表是全部体内药理结论的基础，而它在文本中不完整。

### 协同作用只有组间比较，没有协同性检验

体内与体外反复使用 "synergize"、"cooperated" 来描述 cAMP 激动剂与 FH535 的联合效应（Figure 5A、5E）。但统计上只做了单药与联合的组间差异，没有做析因设计下的交互项检验（two-way ANOVA 的 interaction），也没有计算协同指数（如 Chou‑Talalay 的 CI 值或 Bliss 独立模型）。没有交互项，"联合组优于任一单药"只能说明效应叠加，不能说明协同。Figure 4 的体外联合实验同样如此。更基础的一层是：FH535 单药本身即显著抑制成球与增殖（Figure 4A–C），因此联合组的表现有一部分来自抑制剂自身的细胞毒性，而全文没有给出 FH535 在不抑制增殖的浓度下的分化指标，无法把"促分化"与"抑增殖"分开。

### 统计方法与样本量报告不一致

"Statistical analysis" 一段写 "Student's t test (two-tailed, unequal variance) or ANOVA followed by LSD post hoc test"，LSD 是不做多重比较校正的事后检验，而全文每个图都含 3–4 组、多个终点（形态、成球、限稀、EdU、流式双标记、WB 定量、免疫荧光定量），比较数远超十次。图注统一写 "Data are shown as the mean ± SD"，但体外实验从未报告独立重复次数：Neurosphere formation assay 只写 "at least 10 newly formed neurospheres diameter were measured per condition"，免疫荧光只写 "approximately 30 GSC cells from random fields"，限稀实验写 "replicates of 10"。这些是孔内或细胞内的重复，不是生物学重复；以孔为单位做统计会把技术误差当成生物学变异。体内 n=8 与 n=7 均无样本量估算。

### 差异基因的筛选链条中途丢弃了一个候选且未说明

"APELA and CARD16 are downstream effectors" 一节的流程是：β-catenin 敲低后 749 个差异基因（116 上调、633 下调），再与 dbcAMP 单药对 dbcAMP+FH535 的差异基因取"top 100 top downregulated"交集，得到 4 个基因（APELA、HIST1H2AJ、CARD16、MSLN），qRT‑PCR 验证 3 个（APELA、CARD16、MSLN），HIST1H2AJ 未做验证也未说明排除理由，最终功能验证只做 APELA、CARD16、MSLN。一个在两次独立筛选中都进入前 100 的候选基因，在没有给出任何理由的情况下退出，读者无法判断这是生物学判断还是选择性取舍。"top 100"这一阈值本身也没有说明依据。

### 分化与干性的读出之间存在此消彼长的循环

判定"分化"用的是 MAP2 与 TUJ1 升高，判定"干性受损"用的是 CD133、SOX2 下降、成球变小、限稀成球单位减少与 EdU 比例下降。这两组指标在同一批处理里同时测量，且都以"cAMP 处理后"为对照。问题在于：细胞一旦停止增殖，成球与 EdU 必然下降；细胞一旦贴壁拉长，形态学与标志物也会随之改变。全文没有把"分化"与"增殖受抑"分开的实验——例如在抑制增殖但不诱导分化的条件下观察 MAP2/TUJ1，或分选出停止分裂的细胞单独计数。于是"cAMP 使 GSC 向神经元分化并丧失干性"这一句里，两个动词实际上是同一组读出的两种表述。

### 无法核实（需补充材料）

GSC1 与 GSC11 的供者临床信息；体外各药的终浓度；Luteolin 的实际剂量；独立生物学重复次数与统计单位；β-catenin 敲低效率的定量；HIST1H2AJ 被排除的理由；RNA 测序的生物学重复数与数据存放编号；体内给药的盲法与肿瘤测量的盲法——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
