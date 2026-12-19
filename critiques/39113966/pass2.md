# 一氧化碳中毒与心血管疾病风险的关联：系统综述与 meta 分析（*Heliyon*，2024）
证据基础：全文（*Heliyon*，2024；DOI: 10.1016/j.heliyon.2024.e34062，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 四个大型队列中有三个来自同一套数据库，独立研究数被高估

Table 1 显示八项研究的来源：Lee（2000–2011，中国）、Wong（2005–2013，中国）、Huang 2021（1999–2012，中国）、Huang 2018（1999–2013，中国）、Bahng（2002–2017，韩国）。其中 Huang 2018 与 Huang 2021 在正文里被明确写为"As the population of Huang 2018 and Huang 2021 originated from the same unit and had the same research period, the newer Huang 2021 was selected for data analysis, while Huang 2018 was used for system description"。这一处理本身合理，但它暴露了一个更大的问题：中国三项队列（Lee、Wong、Huang 2021）的样本量分别为 8,381、13,939、20,942，对照分别为 33,524、55,756、62,826，合计占 MACE 分析的绝大部分；如果这些研究都基于台湾或全国健保数据库，其对照人群高度重叠，把它们当作三项独立研究合并会低估方差，使 95% 置信区间偏窄、异质性偏小（MACE 的 I²=0% 正是这一点的征兆）。正文没有讨论各研究的数据来源是否重叠，也没有做剔除同源研究后的敏感性分析。

### MACE 是一个定义各异的复合终点，合并前没有拆解

纳入标准第（3）条要求"with a clear diagnosis or definition of MACE"，但正文从未列出各研究的 MACE 包含哪些事件。MACE 在文献中通常指心血管死亡、心肌梗死、卒中、心力衰竭住院的组合，也可只含前两项；不同研究的组成不同，复合终点的发生率就不可直接比较。本文把 MACE 与"冠心病""心力衰竭"并行分析，而冠心病与心衰本来就是 MACE 的常见组成部分，于是"MACE 升高（HR 2.02）"与"冠心病无差异（HR 1.58, I²=96%）""心衰无差异（HR 1.49, I²=92%）"三组结果在逻辑上互相牵扯：若 MACE 主要由心梗与心衰住院驱动，则 MACE 显著而两个组分不显著，需要解释是哪个组分在起作用。作者在讨论中没有做这个拆解。

### 对照组是"无心血管病史者"，因此结果只能说明相对风险

Table 1 的纳入人群描述显示，各研究普遍排除了既往有冠心病、心律失常、心衰者（"No arrhythmia, coronary heart disease, heart failure"、"No heart disease"）。这意味着暴露组与对照组都是"心血管病史阴性"的人，比较的是两类人在随访期内的新发事件。这个设计本身没有问题，但它决定了结论的表述方式：HR 2.02 是相对风险，不是绝对风险。正文没有给出任何一组的事件率（每千人年），也没有给出绝对风险差或需治疗人数。对急诊医师而言，"COP 患者的心血管事件风险约翻倍"这句话在没有基线发生率的情况下无法转化为处置决策，而摘要与结论恰恰只提供了相对值。Discussion 写"Timely identification and targeted cardiovascular management may improve the prognosis of patients with COP-related cardiovascular complications"，这一建议所需的绝对风险与干预有效性，本文一项都没有。

### 大多数纳入研究是回顾性数据库分析，适应证与监测偏倚无法排除

八项研究全部标注为"retrospective"，其中五项是大样本登记数据库分析。在这类设计中，COP 患者入院后会被更密集地做心电图、心肌酶与住院观察，而对照组（同一数据库中的非中毒者）通常不会。检出机会的差异会直接放大 MACE 的发生率，尤其当 MACE 的判定依赖住院记录中的诊断编码时。本文的质量评价用 NOS，六个研究得 8 分、一个得 7 分、两个得 6 分，但 NOS 的"结局评估"条目无法捕捉"监测强度不同"这一信息偏倚。作者在局限性中只提到"retrospective analyses"与地区分布，没有讨论监测偏倚，也没有用阴性对照结局（例如与心血管无关的住院）来检验这一偏倚。

### 亚组结论被写进摘要，但亚组差异从未检验

摘要写"The incidence of MACE after COP was found to be similar in Korean and Chinese populations, and there was no significant effect of gender or underlying diseases on MACE incidence following COP. The incidence of MACE after COP did not differ significantly in individuals aged 50 years and older."这四句话对应四个亚组分析，全部是"各亚组内部都显著、亚组之间没有做检验"的情形。以地区为例，中国 HR 1.99（1.85–2.14）、韩国 HR 2.16（1.87–2.50），两条置信区间大幅重叠，作者据此写"similar"，这个方向上尚可接受；但"gender 无影响"与"underlying diseases 无影响"两句更强，它们要求交互项不显著，而文中连交互项都没算。此外年龄亚组的样本量明显是从别的分析里抄来的（≥65 岁组写 251,594 例，等于全队列），"50 岁以上无差异"这一结论因而缺少可核对的数据。

### 把"没有检出差异"写成"没有影响"

`## Sex` 写作"The incidence of MACE was slightly higher in female COP patients compared to male COP patients, the difference lacked statistical significance. It suggested comparable cardiovascular risk between genders post-COP."这句话的前提是女性亚组的 HR 2.07 与男性 2.00 之差在统计上不可区分，而作者并未检验这一差值；即便检验了，"未检出差异"也只说明把握度不足，不能推出"风险相当"。同样的推理出现在"underlying diseases"与"age"两处。摘要把这三处"未检出"汇总成一句"no significant effect"，读者会把它读成"性别、基础病、年龄不影响 COP 后的心血管风险"，而这是一个远强于数据的命题。

### 心电图参数的合并结果与已知生理不符

`## Electrocardiogram parameter` 报告 Tp-e 在 COP 组比对照长 8.93 ms（1.38–16.47，p=0.02）、Tp-e/QTc 高 0.06（0.05–0.07，p<0.00001），而 QTc 无差异（点估计与区间自相矛盾，见第一遍）。Tp-e 与 Tp-e/QTc 的升高通常伴随 QTc 的改变，二者方向不一致本身就值得追问；更重要的是，这两项数据只来自两个土耳其研究（Eroglu 30/37、Temrel 166/68），共 304 人。以 304 人的两项研究得出"COP 影响特定心电图参数"的结论，并写进摘要的"COP exhibited an impact on specific ECG parameters"，其证据基础是全文最薄的一块。作者没有讨论心率、电解质（钾、钙、镁）、体温与采血时间对复极参数的影响，而这些在急性中毒患者中极易波动。

### "首次 meta 分析"与"updated overview"自相矛盾

摘要开头写"This study aims to provide an updated overview of the relationship between carbon monoxide poisoning (COP) and cardiovascular disease"，"updated"意味着此前已有综述或 meta 分析；Discussion 却写"it pioneers as the inaugural meta-analysis exploring the relationship between COP and cardiovascular diseases, a notably innovative subject"。同一篇文章对自身定位给出两种说法。判断"首次"需要检索策略支持——例如在检索式中加入 meta-analysis、systematic review 的文献类型限定，并说明检索到的既往综述如何处理。正文给出的检索词只有疾病与暴露相关词，没有方法学词，Table S1 又未随文提供，因此"首次"这一主张无法核实，也不应与"updated"并存。

### 无法核实（需补充材料）

各研究的数据来源是否为同一国家数据库；MACE 在各研究中的具体组成；各研究报告的是粗率还是调整后 HR，调整了哪些混杂；随访时长与事件数；是否做过剔除同源研究、剔除 NOS=6 研究后的敏感性分析；是否存在阴性对照结局的检验；心电图参数分析是否调整心率与电解质。以上均无法从正文核实。

DeepSeek
