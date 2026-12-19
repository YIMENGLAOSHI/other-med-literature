# 一氧化碳中毒与心血管疾病风险的关联：系统综述与 meta 分析（*Heliyon*，2024）
证据基础：全文（*Heliyon*，2024；DOI: 10.1016/j.heliyon.2024.e34062，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 摘要的 251,971 例在 Table 1 里加不出来

摘要写"Eight eligible articles, involving a total of 251,971 patients, were included for evidence synthesis"。Table 1 逐行给出八个研究的 CO 组与对照组人数：8,381/33,524、13,939/55,756、20,942/62,826、22,258/66,774、28,113/28,113、36/40、30/37、166/68。把 CO 组相加得 93,865，对照组相加得 247,138，合计 341,003，既不是 251,971，也不是正文 MACE 一节所用的 251,594（71,375 加 180,219）。三个总量互不相等，而它们描述的是同一批纳入研究。Table 2 的基线比较用的又是 93,633/246,993，即从八个研究中剔除了三个小样本（36/40、30/37、166/68）之后的五个中国与韩国队列。于是同一篇论文里同时存在 341,003、251,971、251,594、340,626 四个"总样本量"。系统综述的第一张表必须能让读者把各研究加总到摘要的数字，这里四个数都对不上。

### 基线特征用 HR 合并，还报了 I²=100%

Table 2 的列头是"HR or OR"，逐行是 Age (years)、Gender (male)、T2DM、Hypertension、Hyperlipidemia。年龄是连续变量，两组之间的差异应当用均数差（MD）而不是 HR；把"HR: 0.02; 95% CI: 0.11, 0.15"当作年龄差异的合并结果，读者无法知道这 0.02 的单位是岁、标准差还是别的量，而且置信区间下限写成 0.11，比点估计还大，符号也缺了负号。性别是二分类比例，同样不应以 HR 呈现，其合并结果为 1.74（0.60–5.09），I²=100%。T2DM、高血压、高脂血症的 I² 分别为 97%、99%、98%。在基线变量上得到 97% 至 100% 的异质性，说明这些研究的人群构成根本不可合并；此时报告一个"合并 HR"及 P 值没有解释意义。更实际的问题是，基线不平衡应当通过设计（匹配）或多因素模型处理，而不是把基线患病率当成结局去 meta 合并。

### 表里说 p = 0.0003，正文说 p < 0.00001

同一段先说"significant differences were found in diabetes (HR: 1.58; 95 % CI: 1.23, 2.03; p < 0.00001), hyperlipidemia (HR: 1.47; 95 % CI:1.15, 1.87; p = 0.002)"，而 Table 2 中 T2DM 一行的 P 值是 0.0003。两个数字描述同一个合并结果。这类不一致在基线段落里出现，说明表格与正文是两个独立的抄写路径，没有交叉核对。对 meta 分析而言，基线表是判断混杂的基础，它的 P 值与正文不符，读者就失去了判断"糖尿病与高脂血症是否为两组的差异因素"的依据。

### 连续变量被冠以 HR，且有一处点估计落在自己的区间之外

`## Electrocardiogram parameter` 写"No significant difference was foud in QTc (msec) between COP patients and the control group (HR: 1.65; 95 % CI: 43.92, 47.22; p = 0.94)"。QTc 是毫秒为单位的连续变量，两组之差用均数差表示才合理；这里点估计 1.65 落在 95% 置信区间 [43.92, 47.22] 之外，区间本身也不包含 0 却对应 P=0.94。三个量彼此不相容，说明这一行不是从同一份统计输出抄来的。同一节的 pH 写作"HR: 0.10; 95 % CI: 0.25, 0.04"，置信区间上下限颠倒；COHb% 写作"HR: 21.57; 95 % CI: 9.66, 33.48"，把两个组的均值差 21.57 个百分点标成了 HR，同时报告 I²=98%。四个心电图参数、一个血气血红蛋白、一个 pH，六行连续变量的结果全部使用 HR 标签，全文没有一处使用 MD 或 SMD。

### 韩国亚组的效应量显著而 P = 0.17

`## Region (China, Korea)` 写"the incidence of MACE in Korean COP patients was significantly different from that in that control group (HR: 2.16; 95 % CI: 1.87, 2.50; p = 0.17)"。95% 置信区间 1.87 至 2.50 不含 1，对应的 P 值必然小于 0.05；同一句却写 p = 0.17，并称"significantly different"。这三者不可能同时成立。同段对中国亚组写"with no statistically significant heterogeneity (I 2 = 0 %, p < 0.00001)"——I²=0% 与异质性检验 P<0.00001 也互相矛盾，因为 I² 正是由那个 Q 检验的 P 值决定的。亚组分析是本文结论的第二层支柱（"Korean and Chinese populations 相似"），而它的关键数字在两处都不自洽。

### 只有四个研究却做了漏斗图与 Egger 检验，违反自己写的规则

`## Statistical analysis` 明确写"For outcomes with 10 or more included studies, publication bias was visually evaluated through funnel plots ... and by conducting Egger's regression tests"。全文纳入研究最多的结局是 MACE，只有四个研究；CHD、心衰、COHb、ECG 各只有两个。按作者自己设定的规则，任何结局都不应做发表偏倚检验。但 `## MACE` 一节仍写"Visual evaluation of the funnel plot showed a slight publication bias (Fig. 3). However, Egger's test was not statistically significant (p = 0.774)"。四个点的漏斗图无法判断对称性，Egger 检验在 k=4 时的把握度极低，得到 P=0.774 只能说明"没有检出"，不能说明"没有偏倚"。而且"目测有偏倚、检验无偏倚"这一对矛盾的表述被并列写出，作者没有解释以哪一个为准。

### 两个研究、I² 超过 90% 仍然合并出点估计

`## Coronary heart disease` 与 `## Heart failure` 各由两个研究合并。CHD 的合并结果为 HR 1.58（0.84–2.95），I²=96%；心衰为 1.49（0.81–2.77），I²=92%。在两个研究、异质性超过 90% 的情况下，随机效应模型的合并方差几乎完全由两项研究的差异决定，得到的区间既不代表任何一个研究，也不代表总体。作者在讨论中承认"these conclusions are based on a limited dataset comprising only two studies and two cohorts"，但在结果段仍以"Pooled analysis showed no statistically significant difference"的句式表述，读者容易把它读成"COP 与冠心病、心衰无关"的证据，而实际上这只是两个不可合并的研究的加权平均。

### 没有做亚组差异的检验

`## Sex` 一节写"The incidence of MACE was slightly higher in female COP patients compared to male COP patients"，`## Region` 写"The incidence of MACE in Korea COP patients was higher than that in Chinese COP patients"，但全文比较的始终是"各亚组内部的 COP 组对对照组"，从未做亚组之间差异的交互检验（例如 China 的 HR 1.99 与 Korea 的 2.16 之间的差异是否显著）。摘要因此写"there was no significant effect of gender or underlying diseases on MACE incidence following COP"——这句话需要的是交互项的 P 值，本文没有计算。把"两个亚组各自都显著"当成"亚组之间无差异"，是 meta 分析亚组解读中最常见的错误。

### 年龄亚组的样本量等于整个队列

`## Age` 写"Subgroup data for patients aged ≥65 years were obtained from four articles including 251,594 patients (71,375 COP patients and 180,219 control patients)"，而 251,594 正是 MACE 分析的全部样本。一个"≥65 岁"的亚组不可能包含全部患者。紧接着写"Subgroup data for patients aged 50–64 years were obtained from two articles, including 125,673 patients (29,323 COP patients and 96,350 control patients)"，而 125,673 与 29,323/96,350 又是心衰分析所用的总数。也就是说，两个年龄亚组分别复用了另外两个分析的全部样本量，年龄分层实际上没有对应的数据。结论"COP 对 50 岁以上人群 MACE 的影响相似"因此没有数据基础。

### 无法核实（需补充材料）

四个"总样本量"中哪一个是正确的；每个研究 MACE 的具体定义与组成部分；合并所用的是原始率、未调整 HR 还是调整后 HR，调整了哪些变量；Table 2 中年龄与性别合并所用的统计量；各研究的随访时长；三个小样本研究（36/40、30/37、166/68）被纳入 MACE 与否；NOS 评分为 6 的两个研究是否做过剔除后的敏感性分析；与作者联系索取缺失数据的结果；Table S1 的完整检索式与 Table S2 的质量评价明细。以上均未提供，本批判无法核实。

DeepSeek
