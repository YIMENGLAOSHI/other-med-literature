# 轮虫的分子鉴定及其在双脐螺生物防治中的潜在用途（*Frontiers in Cellular and Infection Microbiology*，2021）
证据基础：全文（*Frontiers in Cellular and Infection Microbiology*，2021；DOI: 10.3389/fcimb.2021.744352，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 轮虫的密度从未出现，剂量这个自变量全文缺席

`Exposure Experiment Design` 一节写"We randomly divided eggs or snails on the same developmental stage into two groups: normal snails being exposed with or without rotifers"，此后再没有出现过任何数量：每只螺配多少只轮虫、容器多大、水量多少、是否换水、投喂什么、轮虫是否繁殖或被螺吃掉、实验期间轮虫密度如何维持，全部没有。对一项以"轮虫能否杀死螺"为问题的实验，密度就是剂量；没有剂量，读者无法判断观察到的效应是轮虫的真实作用，还是"水里放了东西"带来的水质变化（轮虫代谢会改变氨氮与 pH），也无法让另一个实验室重复。Fig 4A 的图注甚至没有给容器与水量，只写"Pictures of juvenile B. straminea being exposed to rotifers (right) and control group with rotifer exposure (left)"。这一点是全文最根本的方法缺口，后面所有结论都建立在它之上。

### 生存数据用 t 检验与卡方，删失完全没有处理

`Statistical Analysis` 一节写"The differences between groups were analyzed by Student's t-test using SPSS 19.0 software. The survival rates between groups were analyzed using the chi-square test"。但本文的核心终点是时间-事件数据：Fig 6、Fig 7B、Fig 8B 都是 6 周、15 周甚至更长的生存曲线，Table 2 与 Table 3 报的是"Life span (days)"。存活到实验结束的个体是删失观测，不能当作完整寿命进入均数计算，也不能用 t 检验比较；正确的做法是 Kaplan-Meier 加 log-rank，或 Cox 模型给出风险比。卡方检验只能比较某一个固定时点的存活比例，无法利用整条曲线的信息，也无法处理中途撤出。Table 2 的"401.0 ± 19.59"与"334.4 ± 19.70"看上去像完整寿命，但实验是否观察到全部个体自然死亡、观察窗多长，正文没有写；若存在删失，这两个均数都被系统性低估。

### Table 3 的数据方向与正文结论相反，且只有 4 只与 5 只

`Rotifer Exposure Affected the Survival of S. mansoni-Infected B. straminea and B. glabrata Snails` 一节的正文写"After rotifer exposure, the S. mansoni-infected B. straminea died faster than the unexposed snails (Figure 7B and Table 3), showing a decline in the release time of cercaria from intermediate hosts"。Table 3 给出的却是：Unexposed（n = 5）66.80 ± 2.417 天，Exposed（n = 4）76.50 ± 2.723 天，p < 0.05——暴露组的寿命比对照长近 10 天。表格与正文的结论方向正好相反，而摘要采用的是正文的说法（"the S. mansoni-infected B. straminea snails died significantly faster than those without rotifer exposure"）。这一处不是排版可以解释的分歧：它决定了"轮虫是否缩短感染螺的排蚴期"这个核心主张能否成立。同时，这两个数字来自 4 只与 5 只螺，任何一方死一只，均值就会移动 2 天以上，用 t 检验得到的 p < 0.05 在这种样本量下几乎不具稳定性。

### 寿命的"均数"与"中位数"在文中被互换

摘要写"showing a 16.61% decline in the average life span"，Table 2 的标题写"Life span (days) Mean ± SEM"，而正文写"We found that exposed B. straminea experienced dramatic life span shortening as compared with the control group (Figure 6, Table 2), showing a 16.61% decline in median life span after rotifer exposure"。同一组数字（401.0 与 334.4，差 16.6%）在一处叫 average、一处叫 median。对生存数据，均数与中位数在有删失时差别很大，报告哪一个取决于分析方法；把两者混用，说明作者并没有明确自己算的是什么统计量。这一点与上一条的检验方法问题是同一根源：生存数据没有按时间-事件数据对待。

### 系统发生的方法在四处各不相同

`Phylogenetic Analysis` 一节写"were aligned and concatenated by the neighbor-joining method using the molecular evolutionary genetics analysis (MEGA) 7. We performed the parsimony analysis by generating 1,500 bootstrap replicates"——"concatenated"用在一个单基因片段上是错的（没有可拼接的对象），"parsimony analysis"与前面说的邻接法并列，读者不知道最终树是哪种。Fig 1E 的图注写"Neighbor-joining tree constructed based on the K2P+G model"，Fig 2C 也写"Neighbor-joining tree constructed based on K2P+G model"，而 Results 正文关于同一批图写"In addition, maximum-likelihood trees showed that both the red and black phenotypic Biomphalaria snails collected from Shenzhen were similar to the South American B. straminea strain"。四种说法（NJ、ML、parsimony、concatenated）指向同两组图，没有一处说明模型选择依据、bootstrap 次数与所用外群。对一个"鉴定到属"的结论，树的方法学是全部证据的来源，这里却最含糊。

### 各组的分母散落在图表里，正文从不交代

Table 1 的性成熟时间是 Control（n = 64）与 Exposed（n = 67），Table 2 的寿命是 Control（n = 50）与 Exposed（n = 48），Table 3 是 5 只与 4 只；Fig 3B 的孵化率给出 0.7839 ± 0.03658 与 0.8267 ± 0.02927，但正文与图注都没有给卵块数；Fig 4B 的幼螺生存曲线没有给起始只数。这些分母之间是什么关系——是否来自同一批螺、是否在实验过程中因死亡而减少、减到多少时停止统计——正文完全没有交代。统计单位也不统一：卵块、单只螺、单次观察混用，而 t 检验假设每个观测独立。

### 没有"轮虫条件水"对照，也没有饥饿对照

两组之间唯一的差别是"放不放轮虫"，而轮虫在水中会持续排泄含氮废物、消耗溶解氧与藻类。要判断效应来自轮虫本身还是来自水质，至少需要第三组：同样体积的水、同样换水频率、但不放轮虫，或用滤除轮虫后的条件水。本文没有这一组，也没有测量任何水质参数（氨氮、亚硝酸盐、溶解氧、pH），没有测量藻类或食物浓度。于是"壳径变小"既可能是轮虫争夺食物导致的营养不良，也可能是氨氮升高抑制了生长，还可能是轮虫附着干扰了螺的摄食——三种机制在本文的数据里完全等价。作者在讨论里给出了一个猜测："Rotifers not only grab food from other species ... Therefore, rotifer exposure may increase the burden on the survival of Biomphalaria snails"，这个猜测恰好说明竞争与毒性两条路径都没有被排除，而排除它们只需要一个条件水对照。

### 无法核实（需补充材料）

轮虫密度、容器体积、水量与换水频率；每组的起始个体数与卵块数；生存曲线的删失比例与观察截止时间；Table 3 方向矛盾的原始记录；系统发生所用模型、bootstrap 次数与外群；coxI 序列的比对长度与位点表；轮虫与螺的共培养是否投喂、投喂量；S. mansoni 感染率与阳性螺的筛选标准。以上信息在正文与可见补充材料中均未给出。

DeepSeek
