# 巨噬细胞转录因子 FoxO1 缺失减轻缺血再灌注诱导的急性肾损伤（*Acta Pharmaceutica Sinica B*，2025）
证据基础：全文（*Acta Pharmaceutica Sinica B*，2025；DOI: 10.1016/j.apsb.2025.04.009）

## 第一遍：对照设置、统计单位与剂量表述

### CreERT2 用了，但诱导剂对照没交代

髓系敲除用的是 Lyz2-CreERT2 × FoxO1flox/flox，活化依赖他莫昔芬 75 mg/kg 连续五天（Methods）。文中对对照只有一句"Age-matched and sex-matched littermate mice were used as controls"，没有说明对照组是否同样接受他莫昔芬。这不是细节问题：他莫昔芬本身会改变巨噬细胞的炎症表型与肾脏损伤易感性，而本文引文里恰好列了"Spontaneous recombinase activity of Cre-ERT2 in vivo"与"Limitations of tamoxifen application for in vivo genome editing using Cre/ERT2 System"两篇——引了却没有据此设置"他莫昔芬处理的 Cre 阴性同窝"这一臂。图 3D 的图注用 "I/R-control"指代对照组，读者无从判断该组是否经过诱导。在这个对照缺位的情况下，"基因型差异"与"诱导剂暴露差异"无法分离。

### 相关分析的十八只小鼠来自哪些组

图 1B、1C 把肾脏 FoxO1 mRNA 与血清肌酐、Paller 评分做相关，n = 18。全文未说明这 18 只如何构成：是 sham 与 I/R 混合、还是跨 24/48/72 h 合并。若是混合，那么相关系数主要由"sham 低—I/R 高"这一组间落差贡献，而不是损伤程度与 FoxO1 表达之间的连续关系；这类合并相关的 r 值不能解释为"FoxO1 表达越高损伤越重"。要支撑后者，需要在 I/R 组内部单独做相关，并报告斜率与置信区间。

### 半定量评分与随机化的表述都停在口号层

Statistical analysis 只有一句"All animal studies were performed after randomization"，没有随机化方法、没有分配隐藏，也没有说明 Paller 评分由几人、是否盲法完成。Paller 评分是分级半定量指标，单观察者非盲评分在 0–4 级的尺度上很容易向预期方向偏移，而图 3E 的统计结论完全建立在这个评分上。此外，图注里的样本量写作"n = 5–6""n = 3–6"这样的区间（图 2M、图 4G），并未逐图给出确切只数，读者无法判断某一比较究竟用了 3 只还是 6 只。

### 正态性检验与小样本

Methods 写 "Kolmogorov–Smirnov's test was used to determine normality"，随后按正态性选择 t 检验或 ANOVA+Tukey。KS 检验在 n = 3–6 时几乎不可能拒绝正态假设，等于默认所有数据都服从正态；图 4A 的 Western blot 定量、图 5C/D 的 GTP-RhoA 定量都是 n = 6 的水平。以 n = 3 的组做 t 检验，单个异常值即可决定结论，而全文没有一处置信区间或效应量。

### 脂质体的剂量单位与缺少游离药对照

AS-Lipo 的给药写作"a dose of 5 mg/kg"，未说明这 5 mg/kg 指 AS1842856 还是总脂质。Fig. 2 展示了摄取与离体器官荧光，但全文没有粒径、电位、包封率与载药量中的任何一项，也没有"游离 AS1842856 同剂量"这一组。缺了这一组，"AS-Lipo 主要作用于巨噬细胞因而更优"这一命题无法与"任何剂型的 AS1842856 都有效"区分开；图 2B 还显示 HUVEC 同样摄取 AS-Lipo，"主要作用于巨噬细胞"的表述与这张图本身就不完全一致。

### ChIP 与 siRNA 的顺序

ARHGEF1 一节先用 JASPAR 预测启动子含 FoxO1 结合基序，再在 RAW264.7 中做 ChIP-qPCR（图 5I，n = 4）。问题在于 ChIP 只在 AS1842856 处理后进行：抑制剂处理会同时改变 FoxO1 的核内丰度，因此"结合减少"既可能是占据率下降，也可能只是核内 FoxO1 总量下降。缺一个"输入标准化 + 无关区段阴性对照 + 结合位点突变报告基因"的闭环。si-ARHGEF1 与 Ad-FoxO1 的先后顺序写清楚了，但没有报告敲低效率的定量。

DeepSeek
