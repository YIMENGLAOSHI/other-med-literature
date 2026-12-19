# 糖皮质激素治疗对低血压心力衰竭住院患者指南导向药物治疗滴定的影响（*International Journal of General Medicine*，2021）
证据基础：全文（*International Journal of General Medicine*，2021；DOI: 10.2147/IJGM.S341153，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 单臂前后对照，作者自己在局限里承认了

`Patients and methods` 写这是一项"retrospective, single-arm, before‐after study"，纳入 2006 年 1 月至 2019 年 12 月在本院住院、NYHA Ⅳ级、左室射血分数（LVEF）<40%、收缩压<110 mmHg 的连续心衰患者 144 例。全部患者都接受糖皮质激素（口服 2 周后逐步减量）并按院内流程滴定 β 受体阻滞剂与 ACEI/ARB/ARNI。

没有对照组意味着：第 7、14、28 天的剂量上升、心率下降、血压回升、LVEF 改善与利尿反应增强，全部只能归因于"时间 + 常规治疗 + 糖皮质激素"的混合。作者在 `Limitations` 里写"this was a single‐arm study without a control group, so the causal relationship between glucocorticoid treatment and the improvement of GDMT titration cannot be established"，这句话是准确的，但它与摘要结论"Glucocorticoid treatment is safe, effective and feasible"并置时，读者会不知道应当相信哪一句。

### 主要终点是"到靶剂量"，可靶剂量从未定义

`Patients and methods` 写"the primary endpoint was the proportion of patients who achieved target doses of neurohumoral blockers at day 28"，`Results` 报告的是 β 受体阻滞剂与 ACEI/ARB 的等效剂量中位数（β 受体阻滞剂 71.25→100 mg/d，卡托普利等效剂量 0→12.5 mg/d）。两处对不上：一个是"达到靶剂量的比例"，一个是"剂量中位数"。

更关键的是，全文没有给出任何靶剂量的数值。没有靶剂量，"达到靶剂量的比例"就无法计算，读者也无法判断中位 100 mg/d 的美托洛尔酒石酸盐离靶剂量还有多远。对一个以滴定为核心结局的研究，这是最基础的定义缺失。

### 非正态的重复测量用了 Mann–Whitney U

`Statistical analysis` 写"Continuous variables that were normally distributed were analyzed using the repeated measures ANOVA, and the comparison between groups was performed using the t‐test. Data that were not normally distributed were analyzed by the Mann–Whitney U test"。

Mann–Whitney U 检验比较的是两组独立样本，而本文的多数比较是同一批患者的第 0、7、14、28 天——这是重复测量。对非正态的重复数据，应当用 Friedman 检验或 Wilcoxon 符号秩检验（配对），而不是 Mann–Whitney。作者在同一句里把"重复测量"与"两组独立比较"混在了一起。

重复测量方差分析还要求球形性，本文没有报告 Mauchly 检验或 Greenhouse–Geisser 校正；Figure 1 的九个面板、Figure 2 的多个时间点，每个时间点都做了组间比较，也没有任何多重比较校正。正态性检验用了哪一种（Shapiro–Wilk 还是 Kolmogorov–Smirnov）同样未写。

### 按收缩压分三层，却没有交互检验

`Results` 把患者按入院收缩压分为<90、90–100、>100 mmHg 三组，比较基线与第 28 天的 β 受体阻滞剂剂量、ACEI/ARB 剂量与肌酐。三组的剂量分别为 25.64（25–26.79）、25.62（24.95–26.29）与 26.45（25.75–27.15）mg/d，P<0.001；肌酐为 0.89（0.62–1.16）、1.02（0.81–1.23）与 1.08（0.72–1.44）mg/dL，P=0.033。

用单因素方差分析与 Kruskal–Wallis 检验比较三层，只能说明"三层之间至少有一层不同"，不能说明"效应随血压分层而变化"。后一个命题需要交互项（分层×时间），本文没有。三组的剂量差异只有约 1 mg/d，而 P<0.001——在 144 例、三层且每层十几到几十例的样本里，这样的 P 值更像是极小的标准误造成的统计显著，而不是临床差异。

### 利尿反应的分母是当日剂量，还是"等效 40 mg 呋塞米"

`Results` 报告利尿反应由 776.7 mL/40 mg 升至 4000 mL/40 mg。这个指标的分母写作"40 mg 呋塞米"，但全文没有说明：是每次给药 40 mg 对应的尿量，还是把当日总剂量折算成 40 mg 后的尿量；"或等效"（or equivalent）对应的托拉塞米、布美他尼换算系数是多少。

分母不固定，指标就会随用药方案变化：如果第 28 天患者从静脉呋塞米改为口服，生物利用度下降，同样的剂量对应的尿量会减少，而实际利尿效果可能并未下降。本文报告的是 5 倍增长，这一幅度在任何换算口径下都需要解释清楚，否则无法判断它是药理反应、容量状态改变，还是单位换算造成的。

### 出院标准与"28 天"这一终点之间的关系

主要终点定在第 28 天，而患者是住院期间开始滴定的。全文没有给出平均住院日、出院时的剂量与出院后的随访方式（门诊、电话还是再入院）。若多数患者在出院时已停用激素、且出院后滴定由门诊医生按各自习惯推进，那么第 28 天的剂量就更多反映门诊管理而非住院期间的激素治疗。

这一点在单臂研究里尤其重要：没有对照组时，作者需要尽可能说清"从入组到第 28 天"这条路径上每一个可能影响剂量的节点。文中把这一段时间当作一个黑箱，只给出起点与终点的两个数字。

### 无法核实（需补充材料）

靶剂量的具体数值与达标比例；糖皮质激素的种类、剂量与减量方案；β 受体阻滞剂的等效换算系数（美托洛尔酒石酸盐与琥珀酸盐、卡维地洛、比索洛尔之间）；ACEI、ARB 与 ARNI 如何折算成"卡托普利等效剂量"；利尿反应的分母（40 mg 呋塞米"或等效"的换算）；第 0、7、14、28 天各指标的完整数值与缺失例数；正态性检验方法；球形性检验与校正；三层比较的事后检验与校正；入组筛查总人数——正文均未提供，本批判无法核实。

DeepSeek
