# 焦虑与抑郁症状对老年美国人跌倒相关结局的预测：一项纵向研究（*BMC Geriatrics*，2022）
证据基础：全文（*BMC Geriatrics*，2022;22:749；DOI: 10.1186/s12877-022-03406-8）

## 第一遍：研究方法与统计

### 结局是有序且嵌套的，却按无序类别建模

跌倒担忧被构造成三级变量："No fear of falling (coded 0), had fear of falling but not activity restrictions (coded 1) and had fear of falling-related activity restrictions (coded 2)"，而第三级的前提是第二级——测量上先问 "did you worry about falling down?"，答"是"才追问 "did this worry ever limit your activities?"。这是典型的嵌套有序结构，用 "multinominal logistic regression"（原文拼写如此）把它当成三个互不相关的类别，等于放弃了顺序信息：模型分别估计"恐惧 vs 无恐惧"与"限制 vs 无恐惧"两组系数，而"限制 vs 恐惧"这一层的信息没有被利用。对有序结局，比例优势模型只用一个系数描述整个梯度，效能更高、解释更简洁；作者既没有做比例优势检验来说明为何不用，也没有报告任何模型拟合指标（偏差、AIC）或平行线检验。三类结局、两个预测变量、三套模型，最后给出的是四个 RRR，读者无法判断这些系数是否来自一个拟合良好的模型。

### 量表计分被改写，切点非标准，且引用对不上

GAD-2 与 PHQ-2 的条目原本按 0–3 计分，本文改为 "1=not at all ... 4=nearly every day"，总分 "ranges from two to eight"，切点为 "five or higher"。这一改写使切点失去了原始量表的效度依据：GAD-2 的常用界值是 3 分（0–6 计分），相当于本文体系的 4 分；PHQ-2 的常用界值是 3 分（0–6 计分），本文用 5 分（2–8 计分）相当于更严格的阈值。Methods 为 GAD-2 切点引 "[32]"，为 PHQ-2 切点引 "[33]"，而参考文献 32 是 Kroenke 等关于 PHQ-2 效度的研究、33 是 Bahat Öztürk 等关于跌倒恐惧患病率的研究——两条引用都没有支持其所标注的切点。全文没有做替代切点（如 4 分）或连续评分的敏感性分析，因此"焦虑症状"这一暴露的界定完全依赖于一个未经本地验证的阈值。

### 三组基线比较用了只适用于两组的检验

Statistical analyses 写 "We used two-sample t-tests to estimate the distribution of age, ADLs, and IADLs across the fall worry levels"。Table 1 是把样本分成三组（无恐惧 4513 例、恐惧无限制 1215 例、限制 648 例）后逐一比较，年龄的 P 值为 ".005"，ADL 与 IADL 也有对应 P 值。三组均值比较应使用单因素方差分析或非参数检验，两样本 t 检验在此不成立，且没有说明做了哪两两比较、是否校正。Table 1 的分类变量用卡方检验是合适的，但表中除年龄外均未标注所用检验，读者无法分辨哪个 P 值来自 t 检验、哪个来自卡方。

### 缺失数据被明确放弃处理，却没有交代影响

Methods 写 "Due to the small proportion of missing data and the large sample size, we did not use any techniques to handle the missing data"，而 Table 1 的标题是 "Baseline characteristics of participants stratified by fall worry levels at T1 (N = 6202 ~ 6376)"，即各变量的可用例数在 6202 到 6376 之间浮动，最多缺 174 例。文中没有给出每个变量的缺失比例、没有比较缺失者与完整者的基线差异、也没有说明多变量模型实际纳入的 n。协变量里 ADL、IADL、痴呆、平衡问题恰恰是最容易缺失、也最可能与结局相关的变量；若缺失与暴露或结局相关，完整病例分析会产生偏倚，而"比例小"这一理由需要数字支持。

### 复杂抽样设计在分析中被完全忽略

NHATS 是 "a nationally representative sample of Medicare beneficiaries aged 65 and older"，采用多阶段分层整群抽样，并在 "the sample was replenished in 2015"。但 Statistical analyses 只写 "All analyses were conducted using Stata/SE 15.0"，没有提抽样权重、分层变量或初级抽样单元，也没有说明是否使用 svy 命令。在未加权的情况下，点估计反映的是受访者构成而非目标人群；更直接的影响是标准误——忽略设计效应通常会低估方差，使 95% 置信区间偏窄。摘要与讨论反复使用 "nationally representative" 与 "generalizable"，而支撑这一表述的加权分析并不存在。

### 失访与死亡没有被当作竞争事件

样本定义为 "a total of 6397 participants completed the interviews in both waves"，再排除 21 例结局缺失后得 6376。这意味着分析对象是"两波都活下来且都完成访谈"的人。wave 5 的全部受访者人数、两波之间死亡、拒访、搬入养老机构或由代理完成的比例，文中都没有报告；唯一提到代理的是敏感性分析 "excluding samples who were interviewed by proxy (n = 439)"。焦虑与抑郁症状本身与死亡和机构化风险相关，把它们从分母中静默剔除，属于典型的幸存者选择：若症状重者更早退出，观察到的关联会被压低；若退出者恰是结局最差者，则相反。正确做法是报告流失流程图、比较流失者与留存者，并用逆概率加权或竞争风险模型处理。

### 模型设定把"变化"写成了"风险"

Model 1 明确 "adjusted for fall worry level at T1"，即基线结局已进入模型；此时 T2 结局的系数描述的是"在基线状态相同的人中，T1 焦虑者发生状态转移的相对风险"，而不是摘要所写的 "a 1.33 times higher risk of fear of falling"。摘要与结论都没有提示读者这一层条件化。此外，焦虑与抑郁同时入模时未报告两者的相关系数或共线性诊断，也未检验交互项；Table 1 显示女性在恐惧组占比明显更高（67.2% 与 67.0% 对 54.4%），而全文没有按性别分层或做性别交互，这一点在讨论"筛查女性老年人"时会直接影响解释。

### 无法核实（需补充材料）

wave 5 全部受访者人数与两波间的死亡/拒访/机构化人数；各协变量的缺失比例与完整病例模型的 n；是否使用抽样权重与设计变量；GAD-2/PHQ-2 切点的本地验证；焦虑与抑郁的相关系数与共线性诊断；性别交互检验；模型的拟合与校准指标——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
