# PEDF 在肝细胞癌发展中胞内与胞外的相反功能（*Cell Death & Disease*，2019）
证据基础：全文（*Cell Death & Disease*，2019；10:742；DOI: 10.1038/s41419-019-1976-4）

## 第二遍：证据强度与结论边界

### "胞内 vs 胞外 PEDF 功能相反"是方法学操作造成的假现象

如果突变体 mPEDF 是分泌信号肽缺失的版本，那么它的"胞内积累"是人为阻止了正常的分泌途径——这并不代表肝癌细胞中真实存在"胞内 PEDF 大量积累、胞外 PEDF 正常分泌"的状态。生理情况下，PEDF 在内质网合成后立即被送入分泌途径，胞内（胞浆）PEDF 的浓度极低。让 mPEDF 在内质网中卡住、积累、然后触发 AMPK 泛素化降解，这可能是一种内质网应激下的非特异反应，而非 PEDF 的"正常胞内功能"。

作者没有在患者肿瘤组织中用 IHC 区分胞内 vs 胞外 PEDF 的分布，也没有测量肝癌细胞中是否真的有胞内 PEDF 积累。如果真实肿瘤细胞中 PEDF 全部被分泌出去了，那这篇论文的核心故事（胞内促肿瘤 vs 胞外抑血管）在生理条件下根本不存在。

### 治疗策略"补充胞外 PEDF 并下调胞内 PEDF"在临床上不可行

摘要末尾写"This study will lead to a comprehensive understanding of the diverse role of PEDF in HCC and provide a new selective strategy by supplement of extracellular PEDF and downregulation of intracellular PEDF for the prevention and treatment of liver cancer"。

但 PEDF 是由单基因编码的分泌蛋白——在临床上无法实现"只补充胞外 PEDF 而不增加胞内 PEDF"。如果用基因治疗过表达 PEDF，新合成的 PEDF 仍然是先在胞内合成再分泌，胞内的 PEDF 依然会积累触发 AMPK 降解。如果用重组 PEDF 蛋白直接给药，那只能补充胞外（血浆）的 PEDF，胞内的 PEDF 水平不受影响。所以这个策略要么不可行，要么需要完全不同的技术手段（例如靶向 PEDF 的特定结构域——但 PEDF 是 Serpin，没有典型的结构域分离）。

### AMPK 泛素化降解的因果链断裂

完整的因果链应该是：胞内 PEDF → [直接结合 AMPK] → [激活某个 E3 连接酶] → AMPK 泛素化 → AMPK 蛋白酶体降解 → FFA 积累 → 肿瘤细胞增殖。

正文只展示了链的两端（PEDF 过表达→AMPK 减少→FFA 积累→细胞增殖），但中间两个关键环节没有验证：（1）PEDF 与 AMPK 的直接物理结合（需要 Co-IP 或 GST pull-down）；（2）哪个 E3 连接酶被激活了（MDM2？TRIM63？）。没有这两步，"ubiquitin–proteasome-mediated degradation"只是相关性证据，不是因果证据。AMPK 的减少也可以有其他解释——例如 PEDF 过表达抑制了 AMPK 的磷酸化（AMPK 的激活本身受上游激酶调控），而不是促进了它的降解。作者用 MG132 处理恢复了 AMPK，这确实提示蛋白酶体参与，但也可能是 MG132 抑制了上游激酶的降解，而非 PEDF-AMPK 的直接相互作用。

### 动物实验的"晚期"定义模糊

Methods 提到"full-length PEDF exhibited equalizing effects on tumor growth activation and tumor angiogenesis inhibition in the late stage of HCC progression"，但没有说明：（1）动物实验的持续时间是多少周？（2）"late stage"是指移植后多少天？（3）这个"抵消效应"是在时间序列上观察到的（例如早期胞外抑血管效应占主导、晚期胞内促肿瘤效应占主导），还是在终点看到的两者叠加？如果没有生长曲线数据，读者无法判断"equalizing effects"是不是只是随机波动。

### 患者预后的解释过于特化

74 例患者样本中 PEDF 表达与预后无关联，TCGA 50 对样本中 PEDF 在肿瘤 vs 癌旁的差异也没报告 p 值（正文只说"highly expressed"）。作者的解释是"胞内与胞外效应相互抵消"，但这需要更多证据——例如：如果真的有抵消，那血浆 PEDF 高的患者应该预后好，而组织胞内 PEDF 高的患者应该预后差，两者同时高则居中。但作者没有做任何分层分析。

另一个更简单的解释是：PEDF 在不同肿瘤细胞中表达异质性很大，总 PEDF 水平不与预后相关；或者 PEDF 的作用依赖于肿瘤的分期——早期肿瘤中 PEDF 可能主要是抑血管的，晚期则有促肿瘤作用，但如果样本中早期和晚期混合，总体相关性就会消失。

### 无法核实（需补充材料）

mPEDF 突变体的具体设计与结构确认；肝癌细胞系中胞内 PEDF 的真实表达水平（亚细胞分馏数据）；AMPK 泛素化的直接 E3 连接酶鉴定；患者样本中胞内/胞外 PEDF 的分层预后分析；动物实验完整生长曲线；"晚期 HCC"的具体时间点定义——正文均未提供，本批判无法核实。

DeepSeek
