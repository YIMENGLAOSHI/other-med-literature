# 用重复测量评估全基因组 DNA 甲基化在吸烟与肺癌风险之间的作用（*International journal of epidemiology*，2021）
证据基础：全文（*International journal of epidemiology*，2021；DOI: 10.1093/ije/dyab044，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 一个被作者自己判为功效不足的设计，得出了一个肯定语气的阴性结论

`Evaluation of putative causal association between DNA methylation and lung cancer risk` 的落点是"None of the 13 DNA methylation sites demonstrated a causal effect on the risk of lung cancer"，`Conclusion` 进一步写"DNA methylation modifications in blood did not seem to represent a causal pathway linking smoking and the lung cancer risk"。

支撑这句的是两步里最弱的一步。第二步 MR 用了 1 到 9 个 mQTL 作为工具，这些工具解释的甲基化方差是"0.6% to 6.8%"；两样本 MR 中弱工具偏倚把估计拉向零，这一点作者在局限性里写得很清楚："Some of the null associations may be due to weak instrument bias ... In two-sample MR, weak instrument bias inclines the association towards the null"。在同一段里还写了"Our study may not have sufficient power to detect a small effect of DNA methylation on the risk of lung cancer. This power issue is reflected by the relatively wider 95% confidence intervals (CIs) in Table 5"。

两句话合起来，等于承认这 13 个零结果无法区分"没有效应"与"看不出效应"。而摘要把它们写成了"no evidence for a causal link"，结论段再升一级为"did not seem to represent a causal pathway"。对读者来说，前者是"证据不足"，后者是"通路不存在"，两者之间隔着一个功效计算，而全文没有给任何功效计算或最小可检测效应。

Table 5 里多数位点的置信区间跨过 1 但下界在 0.80 附近（cg05575921：OR 0.96，95% CI 0.80–1.16）。以这样的区间宽度，即使真实效应是每单位 M 值 20% 的风险变化，本研究也无法排除。要否定一个中介通路，需要报告"能排除多大的中介比例"，本文没有。

### 血液甲基化被当作肺癌的近端中介，中间缺一个组织对应的论证

整条链的设定是：吸烟 → 血液 DNA 甲基化 → 肺癌。第二步 MR 的结局是肺癌，暴露是血液甲基化，中介变量与结局在不同组织里。

血液甲基化能否代表肺组织的甲基化，本文只在讨论里用三句旁证带过：唾液中的 cg05086879 与 cg12956751、支气管肺泡灌洗液中的 cg24797066 也曾被报道与吸烟相关。这三条支持的是"吸烟相关甲基化在多个可及组织里都能看到"，不是"血液甲基化是肺组织甲基化的代理"。中介分析要求的更强条件——中介变量位于暴露作用于结局的那条通路上——在本文里从未被检验：没有同一批人的肺组织甲基化，没有血液-肺的配对相关，也没有用遗传工具同时预测两个组织的甲基化。

血液是多种细胞的混合物。吸烟会改变白细胞构成（粒细胞比例上升），而本文把"estimated cell counts"放进协变量。这一步在吸烟研究里是一个两难：若细胞构成是吸烟的结果，调整它就是调整了中介，会低估总效应；若不调整，甲基化差异会混入细胞比例差异。文中没有讨论这个取舍，也没有报告调整前后的效应变化。

### 病例与对照的甲基化差异，本质上是吸烟差异；这一点被回避了

`Characteristics of study participants` 写"There were more men than women (55% vs 45%) ... About 90% of the lung cancer cases were former or current smokers whereas about half of the controls were never smokers in HUNT2 and HUNT3"。

在这个对比下，肺癌 EWAS 得到的 50 个位点（HUNT2）里 30 个与吸烟位点重叠，而调整吸烟后"no DNA methylation sites survived adjustment for multiple tests"，这两句已经说明：这批信号可以被吸烟状态解释掉。作者没有把这一层写进结果段，而是把它转成了中介分析的入口——30 个重叠位点被当作"吸烟经甲基化影响肺癌"的候选中介。

还有一个未被讨论的模式：Table 3 列出的 50 个位点，OR 全部小于 1（从 0.51 到 0.93），没有一个高甲基化位点与风险正相关。全基因组扫描在 140 例病例中只给出单向关联，可能反映真实的生物学（吸烟所致低甲基化），也可能是系统性的技术或分组差异。作者对这一致的单向性一字未评。

### HUNT3 的采血到诊断只有 3.8 年，反向因果在这一批里没有被处理

`Study design and population` 写"Among the incident cases, the mean years from blood collection to lung cancer diagnosis were 15.0 (range: 11.8–18.0) in HUNT2 and 3.8 (range: 1.0–6.7) in HUNT3"。

这组数字是全文最有力的设计优势，也是最明显的软肋。讨论里只用 HUNT2 的数字为反向因果辩护："In HUNT2 this was on average 15 years before diagnosis and therefore reverse causation was unlikely"。HUNT3 那一批的最短间隔是 1.0 年，最长 6.7 年；肺癌从起始到临床诊断的滞留时间常常超过这个窗口，因此 HUNT3 的病例在采血时可能已处于亚临床期。作者没有对 HUNT3 单独讨论反向因果，也没有把两批结果分开解释，只在重叠位点数上做了比较。

如果两批的方向或强度不同，其中一批更适合回答因果问题。文中给出了"50 sites (HUNT2) vs 18 sites (HUNT3)"这个差异，却没有给出解释。

### 位点重叠数的呈现方式掩盖了两次结果的不一致

`Identification of DNA methylation sites associated with lung cancer` 的原文是"associations at 50 and 18 DNA methylation sites survived adjustment for multiple tests in HUNT2 ... and HUNT3, respectively. Of these, 30 sites from HUNT2 and all the 18 sites from HUNT3 overlapped with the 76 smoking-related sites and 17 sites overlapped between HUNT2 and HUNT3"。

两句放在一起读，可以看出：HUNT3 只找到 18 个位点，而这 18 个全部落进吸烟位点集合；两批之间只有 17 个重叠，也就是说 HUNT3 的 18 个里 17 个在 HUNT2 也出现，而 HUNT2 的 50 个里只有 17 个在 HUNT3 出现。三分之二的 HUNT2 位点在 HUNT3 消失。

这不是小瑕疵。两批用的是同一批人在 11 年前后的两次采血，个体内稳定性应当让重叠率更高而不是更低。重叠率只有 34%，提示 HUNT2 那 50 个位点里有相当一部分是批次、细胞构成或统计波动带来的。摘要完全没有提到这个数字，也没有提到 18 与 50 的差距。

### "首次"与"少数"：新颖性的落点只有三个注释到基因的位点

`Key Messages` 写"This is the first study to apply repeated measurements of DNA methylation in blood analysed by MethylationEPIC BeadChip (850K) to identify smoking-related DNA methylation sites"，讨论开头写"To our knowledge, this is the first study to use the MethylationEPIC BeadChip to identify smoking-related DNA methylation sites in the blood"。

这两句的成立依赖一个没有交代的检索：检索式、数据库与截止日期都没有给（Table 1 的脚注给了"By searching the EWAS catalogue ... per 2020-05-15"，但那是用于判定新位点的，不是用于判定"首次"）。更实际的问题是新颖性的落点太窄。76 个位点里 41 个复现了 450K 的既有结果，35 个是 EPIC 独有，其中 19 个确认了已知吸烟位点，16 个被称为新信号，而 16 个里只有 3 个注释到基因（NBR1、SLAMF7、HERC2），其余 13 个没有注释到任何基因。

这 3 个位点没有一个通过第二步 MR 的因果检验（cg00045592/SLAMF7：OR 0.96，95% CI 0.86–1.08；cg13849276/NBR1 未进入 MR；cg13258799/HERC2 未进入 MR）。于是本文真正的增量是"把 EPIC 相对 450K 多覆盖的探针扫描了一遍，找到 16 个新关联，其中 13 个生物学归属未知，3 个有基因名但不显示因果效应"。这仍然是有价值的数据贡献，但它支撑不了"首次"所暗示的范式推进。

### 无法核实（需补充材料）

第二步 MR 的最小可检测效应与功效；13 个位点的中介比例置信区间；血液与肺组织甲基化的对应关系；细胞构成调整前后的效应变化；HUNT2 与 HUNT3 结果不一致的原因；HUNT3 反向因果的敏感性分析（例如排除诊断前 2 年内采血的病例）；16 个新位点在独立人群中的复现；"首次"判定的检索策略；50 个肺癌位点的单向性是否有技术解释。以上几项分别对应"阴性结论是否可信""血液能否代表肺""重叠率为何只有三成""新颖性是否成立"四个断言，正文均无对应材料。

DeepSeek
