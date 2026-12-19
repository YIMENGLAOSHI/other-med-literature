# 用三种统计方法分析北方老年人群多种营养素混合暴露与轻度认知障碍风险的关联（*Scientific Reports*，2024）
证据基础：全文（*Scientific Reports*，2024；DOI: 10.1038/s41598-024-75010-2，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 纳入标准把结局排除在外，却又报告了 253 例结局

`## Study population` 列出四条纳入条件，其中第（3）条写"subjects free from comorbidities that could affect assessment, such as congenital or acquired intellectual disability, MCI, and visual/hearing abnormalities"。MCI 被明确列为排除项。但 `## Population characteristics` 写"A total of 612 participants were included in this study; 253 (41.3%) were diagnosed with MCI"，Table 1 也按非 MCI（359）与 MCI（253）两列展开。同一条纳入标准里的第（2）条写"subjects with AD without clinical diagnosis at baseline"，字面上是"纳入有阿尔茨海默病但基线未临床诊断者"，语义自相矛盾——既已诊断 AD 又未诊断。这两处合起来说明纳入排除段落是从别处移植来的，未经改写。其后果不是文字问题：读者无法知道这 253 例 MCI 是按什么标准在"排除了 MCI"的队列里被识别出来的，也无法知道基线是否已存在痴呆。

### 结局只由一次 MoCA 的三种切点决定，且切点体系前后描述不一致

`## Assessment of cognitive function` 写"The MoCA includes ten tests and fifty-two questions ... The possible scores ranged from 0 to 30 points, and thirty-two questions were scored"，同一段先说 52 题后说 32 题计分，两个数字未统一。MCI 判据写"The criteria for MCI were a MoCA score of ≤ 13 for illiterate individuals, ≤ 19 for individuals with primary school, or ≤ 24 for individuals with high school or higher"，即以单次 MoCA 分数按教育程度分三层切点判定，没有功能受损的独立评估，没有知情者报告，没有临床会诊复核，也没有报告 MoCA 的测试者培训与施测时长。Table 1 显示文盲占 28.1%，这一亚组的切点为 13 分，而该亚组的人数与分数分布未给出。用一套未在本队列验证过的切点把 41.3% 的人划为 MCI，结局的定义本身就是最大的不确定性来源；全文没有用连续 MoCA 分数或替代切点做敏感性分析。

### Table 1 的百分比在列之间整体错位

Table 1 的 LTPA 行为"No 408(63.0) 226(71.9) 182(66.7)"与"Yes 204(37.0) 133(28.1) 71(33.3)"。按单元格反算：226/359 = 63.0%，182/253 = 71.9%，133/359 = 37.0%，71/253 = 28.1%。也就是说，表中标注的 71.9% 与 66.7% 分别属于另外的单元格，整行百分比被平移了一格。同样的错位出现在高血压行（No 153(36.4)、92(42.6)，而 153/359 = 42.6%、92/253 = 36.4%）与糖尿病行（296(82.5)、221(87.4)，而 296/359 = 82.5%、221/253 = 87.4%）。居住地一行更严重：Urban 166(21.7) 与 Rural 466(72.9)，两格相加等于 632，超出总样本 612，而 166/612 = 27.1%、466/612 = 76.1%。Table 1 是全文所有混杂变量的来源表，它的百分比错位使读者无法判断 MCI 组究竟在城市还是农村占比更高，而正文恰恰据此写"those with MCI were more likely to be men, living in rural areas, smokers, and doing physical exercise"——按表中 LTPA 的实际数值，MCI 组规律运动比例（28.1%）低于非 MCI 组（37.0%），与正文"更常锻炼"的表述相反。

### Table 3 出现三个在数学上不可能的区间

Table 3 是 15 种营养素按四分位与 MCI 的 logistic 回归。逐行核对可见：Diet fiber 的 Model 2 第二分位写作"0.306(0.426,1.307) 0.747"，点估计 0.306 落在自己的 95% 置信区间 [0.426, 1.307] 之外；Iron 的 Model 2 第四分位写作"0.546(0.146,0.146) 0.369"，置信区间上下限完全相等；β carotene 的 Model 1 第二分位写作"0.904(0.559,) 0.68"，置信区间上限缺失。Diet fiber 的 Model 2 第二与第三分位还共享同一个 P 值 0.645，而两者的 OR 分别为 0.306 与 0.645。这些问题无法用排版解释：OR 不在自己的区间内、区间宽度为零，都说明单元格内容与统计输出不对应。Table 3 是本文第一层"单营养素—MCI"结论的唯一来源，正文正是从中挑出叶酸、维生素 E、维生素 B6、镁、膳食纤维与铁六项写入结果段。

### Table 2 的合并标准差小于其亚组标准差

Table 2 中维生素 E 一行写"Vitamin E 12.17 ± 4.91 12.57 ± 11.59 11.59 ± 4.85"，全样本标准差 4.91，而非 MCI 组的标准差是 11.59。两组合并后的方差不可能小于其中任一组的方差（合并方差是组内方差与组间均值差的加权和），因此这三个数字不能同时成立，最可能的是某一格录入错误或把标准误写成了标准差。同一表中年龄一行在 Table 1 里三列的标准差完全相同（67.14 ± 7.39、66.41 ± 7.39、总 66.84 ± 7.39），也是复制痕迹。Table 2 的 15 个 P 值同样与差值不匹配：硒的两组均值为 42.16 与 40.38（差 1.78，标准差约 11–12），P 写 0.065；铁的两组为 16.60 与 15.85（差 0.75，标准差约 4.6），P 却写 0.897。差值更小、离散度更小的变量反而得到更小的 P，说明这批 P 值并非由表中数值算出。

### 三个模型在同一批数据上依次挑选变量，被当作互相验证

方法与结果的顺序是：先用 15 个营养素各自的四分位做 logistic 回归（Table 3），再用 LASSO 从 15 个中挑出 5 个（叶酸、维生素 E、维生素 B6、膳食纤维、镁），再把这 5 个放进 WQS，最后用 BKMR 的分层变量选择又挑出铁、维生素 C、维生素 B6、维生素 E、膳食纤维。WQS 的输入是 LASSO 在同一 612 人上选出的变量，BKMR 的选择又参照了前两步的结果（`## Bayesian Kernel Machine Regression` 一节的分组依据是"Based on Pearson correlation coefficient values (r> 0.8) and their classification of nutrients"，分组本身由作者按相关性手工设定）。三套方法共享同一批观测、同一批协变量与部分相同的入选变量，得到的相似结论不能算独立重复；正文却写"Comparing the results from these three models, vitamin E and vitamin B6 were identified as the most important factors"，把方法间的一致性当成了稳健性证据。

### WQS 被强制为单一方向，而作者自己承认方向不一致

`## Weighted quantile sum (WQS) regression` 写"This method included all selected nutrients and assumed that the association between nutrients in the model and MCI had the same positive direction"，随后写"We also set to be negative"，即把五种营养素全部约束为保护方向。Discussion 却写"In the previously published literature, the effects of vitamin E and magnesium on MCI are inconsistent"以及"WQS cannot simultaneously evaluate the combined effects of chemicals with different action directions"。也就是说，作者知道方向约束是强假设，仍在主分析中使用它，并用得到的 OR = 0.756（95% CI 0.541–0.976）宣称"the overall mixing effect of the five nutrients was significantly negatively associated with MCI"。若真实方向有正有负（作者在 BKMR 中恰恰发现维生素 C 为正、铁为 U 形），强制单向的 WQS 指数没有明确的解释对象。

### WQS 的训练集只占 40%，且未说明报告的是哪一部分

同一节写"We divided the data into the training set (40%) and the validation set (60%); We bootstrapped the training set 10,000 times and got the estimated weights"。常规做法是大部分样本用于估计权重、较小部分用于检验，本文反其道而行，用 245 人估计权重、367 人验证，却没有说明 Table 4 的 OR 来自训练集还是验证集，也没有给出随机种子与重复划分下的稳定性。权重估计在 245 人、5 个变量、再加 11 个协变量的模型里，样本量与参数之比相当紧张。

### BKMR 的 condPIP = 1.00 是结构性的，不构成选择证据

`## The hierarchical variable selection analyses of the BKMR` 一节把 15 种营养素按相关性分成 8 组，其中第 3、4、5、6、7、8 组各只含一种营养素（维生素 B1、维生素 B6、维生素 B12、维生素 E、硒、膳食纤维）。Table 5 中这六组的 condPIP 全部为 1.00。单成员组的条件后验纳入概率在定义上必然为 1，因此"vitamin B6 (PIP = 1.00), vitamin E (PIP = 1.00), and Diet fiber (PIP = 1.00) had the highest PIPs within each group and were then selected as significant nutrients"这句话等于说"只有一名候选人的组，其候选人入选概率为 1"。真正携带信息的只有第 1 组（铁 0.39、锌 0.28、镁 0.33）与第 2 组（维生素 C 0.38、维生素 B2 0.29、叶酸 0.12、维生素 A 0.10），而这两组的 condPIP 都远低于 0.5。换句话说，BKMR 实际支持的选择很弱，被单成员组的 1.00 掩盖了。

### 组 PIP 的数值在表与正文之间不一致，且低于阈值的组仍被称为入选

Table 5 列出的组 PIP 依次为 0.58、0.56、0.45、0.50、0.36、0.57、0.47、0.73（八个组），正文却写"the group-PIP for eight groups were 0.58, 0.56, 0.627, 0.45, 0.5, 0.36, 0.57, 0.47, and 0.73 respectively"——九个数字，多出的 0.627 在表中不存在。紧接着正文写"providing evidence that one of the nutrients within each group should be included according to the criteria of overall posterior probability ≥ 0.5"，但第 3 组（0.45）、第 5 组（0.36）、第 7 组（0.47）都低于 0.5，按作者自己设定的阈值不应纳入，正文却把它们一并算作"每组应纳入一种"。这一处不一致直接决定了 BKMR 最终模型里到底有几个变量。

### 无法核实（需补充材料）

612 人从多少 eligible 居民中筛出、应答率与拒访原因；253 例 MCI 的判定流程与判定者资质；MoCA 的中文版本、施测时长与是否盲法；FFQ 在河北老年人群中自身的效度与信度（正文引用的验证文献是河南农村队列与微量元素 FFQ）；营养素计算所用的食物成分数据库版本；营养补充剂使用情况；抑郁与听力视力对 MoCA 的影响如何排除；Table 3 中三个不可能区间的原始统计输出；WQS 的随机种子、训练/验证划分与权重分布；BKMR 的 MCMC 收敛诊断（R-hat、轨迹图）；BKMR 联合效应的具体数值（正文只有图）；铁 U 形的非线性检验 P 值与拐点位置。以上均未提供，本批判无法核实。

DeepSeek
