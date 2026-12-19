# 心脏运动对乳腺癌放疗中心脏与左心室心肌剂量的影响（*Frontiers in Oncology*，2025）
证据基础：全文（*Frontiers in Oncology*，2025；DOI: 10.3389/fonc.2025.1503131，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 250 份 CBCT 被当成 250 个独立观测

正文写"each patient undergoing 25 CBCT scans, totaling 250 CBCT datasets"，统计节又写"The setup errors and dosimetric parameters from 250 CBCT datasets across 10 patients were statistically processed using SPSS version 26.0"，随后用 Pearson 相关把这些"数据集"与剂量指标逐对求 r。问题在于这 250 个点并非 250 个独立个体：每例患者贡献 25 个点，其心脏形态、体位固定、勾画习惯、呼吸训练水平在同一患者内部高度自相关，真正的独立分析单元只有 10 个。把纵向重复测量当横断面样本做相关，等于人为把分母放大 25 倍，r 的标准误被系统性低估，任何"r=0.42、r=0.67"的显著性判断都建立在错误的分母之上。若要保留全部 250 次观测，至少应使用线性混合效应模型或广义估计方程，把患者设为随机截距；文中没有任何此类处理，也没有说明为何不按患者聚合。

### 结果节没有出现一个 P 值，却通篇用"相关"下结论

"P-values <0.05 were considered statistically significant"是统计节唯一的显著性表述，可 Results 全节从头到尾只有 r，没有 P、没有 95% 置信区间、也没有自由度。摘要据此写"Heart volume was negatively correlated with the heart V 5 and D mean and positively correlated with V 30 and D max"，把 r=−0.35、r=−0.17、r=0.13、r=0.37 四个量级差别很大的系数用同一句式并列。读者无法判断哪些通过了作者自己设定的 0.05，也无法判断在 10 个独立单元下 r=0.13 是否可能只是噪声。这不是排版遗漏，而是把"存在相关"当成了默认事实：没有 P 值，摘要里"correlated"三个字就没有统计学依据。

### 同一个关系在正文里出现两个互相排斥的 r

Results 写"These changes showed moderate positive correlations with dose changes in the cardiac V 15, V 20, V 30, D mean, and D max (r = 0.39, 0.41, 0.42, 0.40, and 0.35, respectively)"，同一节稍后又写"The change in heart volume exhibited very weak correlations with the heart V 30 (r = 0.186)"。同一条"心脏体积变化—心脏 V30 剂量变化"的关系，一处 r=0.42，一处 r=0.186，相差一倍以上，且一处称 moderate、一处称 very weak。紧接着"Weakly correlated with changes in the cardiac V 5 (r = 0.28)"，于是 0.28 被叫作 weak，0.39 被叫作 moderate，而 0.33 在 X 方向段落里又叫"a moderate positive correlation"。这些标签没有统一阈值，正文也没有说明 0.42 与 0.186 分别对应哪一组变量（绝对剂量还是剂量变化）。在 r 值本身已被伪重复污染的前提下，再叠加这种内部矛盾，读者无法确认任何一个具体系数的可信度。

### 剂量在 CBCT 上重算，密度校正与配准不确定度未交代

正文写"the heart and the LAD were recontoured on the CBCT scans and the OAR doses recalculated to account for positional variations"，却没有一句交代 CBCT 的 CT 值如何处理。锥形束 CT 受散射线、伪影与探测器响应影响，HU 与治疗计划 CT 并不等价；若不做密度校正（HU-密度曲线映射、或按组织类型批量赋密度），Acuros XB 在 3 mm 网格上重算出的绝对剂量会带系统偏差，而这种偏差会与"心脏位移导致剂量变化"的效应混在一起，无法分离。作者只把"the blurriness of the CBCT images, which potentially affected registration and delineation"写进局限，既没给校正方法，也没给不确定度估计，更没做"同一份 CBCT 用两种密度处理"的敏感性比较。剂量差异的分母因此无法复现。

### 外扩公式套的是摆位误差框架，被测量的却是心脏自身运动

正文写"Using McKenzie's expansion margin formula (M = 1.3Σ + 0.5σ)"，其中 Σ 定义为每例 25 次治疗的平均位移、σ 为该例位移的标准差，再取 10 例之间这些量的标准差。这套定义源自分次间摆位偏差的误差分解，时间尺度是天；而本文声称要补偿的是心脏本身在 DIBH 期间的形态与位置改变，时间尺度是心动周期（秒级）与呼吸残留（十秒级）。用分次间散度算出的 1.33/4.10/2.42 mm 与 3.13/1.79/5.43 mm，只能解释为"分次间心脏位置波动的等效外扩"，不能覆盖 beam-on 期间的心跳位移——而 LAD 紧贴心包、随心动周期摆动，恰恰是分次内位移最显著的结构。结论却把它写成对"the periodic motion of the heart"的补偿，概念上偷换了一层。

### 勾画与配准全部由临床医师手工完成，无观察者间一致性数据

"the treating physician contoured the heart and the LAD on the deep inhalation breath-holding CBCT scan images acquired for each fraction"，250 份 CBCT 的心脏与 LAD 均由临床医师逐份勾画，配准则由 MIM 做刚性配准并"manual adjustments made when needed"。LAD 直径仅数毫米，在模糊的 CBCT 上勾画的可重复性极低；刚性配准以锁骨、肋骨与皮肤轮廓为准，而心脏相对骨性标志本身就在移动。任何勾画与配准的随机误差都会直接进入 ΔX/ΔY/ΔZ 与剂量差，而文中既无重复勾画的一致性分析（如 Dice、平均表面距离），也无第二位观察者复核。于是"心脏位移"这一自变量中混杂了多少测量误差，无法评估。

### 无法核实（需补充材料）

10 例患者的筛选来源与连续入组情况；每例 25 次 CBCT 是否对应 25 次分割、有无缺失次数；CBCT 剂量重算的密度校正方法与验证；心脏与 LAD 勾画的观察者间一致性；Pearson 相关的 P 值与 95% 置信区间；V30 的 r=0.42 与 r=0.186 分别对应哪一对变量；按患者聚合或混合模型的结果；全部剂量指标的绝对值（D mean、V5、V30 的均值与范围）；分次内（4D-CT 或 cine-MRI）心脏位移数据——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
