# 川崎病中的未成熟血小板与阿司匹林抗血小板治疗反应（*Drug Design, Development and Therapy*，2018）
证据基础：全文（*Drug Design, Development and Therapy*，2018；DOI: 10.2147/dddt.s163705，PMC 正文 HTML）

## 第一遍：研究方法与统计

### IVIG 无应答者被整体排除，而这正是 CAL 风险最高的一群人

「Study population」一节写「All IVIG non-responders were excluded from the research」。静脉注射免疫球蛋白（IVIG）无应答是川崎病冠状动脉病变最强的临床预测因素，这一点在本文引言里也已经点明（「up to 25% of Kawasaki disease patients will develop CAL if not given treatment with intravenous immunoglobulin (IVIG) and aspirin」）。把无应答者全部剔除，等于在入组阶段就切掉了"CAL 高危"这一端，剩下的 44 例是"对 IVIG 有反应、但仍然出现了冠脉病变"的一小群人。这类人群的生物学特征与整体川崎病人群不同：他们的 CAL 更可能来自持续的血管炎症而非治疗失败。因此本文报告的 11-DH-TXB2、sCD40L、sP-selectin 与 IPF 在 CAL 与 NCAL 之间的差异，只能描述这个被筛选过的亚群，不能作为"川崎病患者 CAL 的预测标志物"。摘要与结论的措辞（「can be considered a risk factor and experimental biomarker for CAL in Kawasaki disease patients」）没有任何这一限定。文中也没有给出被排除的无应答者人数，读者无法判断这一筛选的规模。

### "冠脉损害程度"这一有序变量，最高两档各只有 2 例

Figure 5 的图注写「The Kawasaki disease patients were divided into four subgroups according to the degree of coronary artery damage: NCAL (n=23); CAL (n=17); SCAA (n=2); MCAA (n=2)」。也就是说，用于相关分析的"损害程度"是一个四水平有序变量，其中小动脉瘤 2 例、中等动脉瘤 2 例，大动脉瘤一档在这一批里没有病例（正文虽然定义了「large coronary artery aneurysm (>8.0 mm)」的分级，却没有对应的人数）。在此基础上报告「r=0.382, P<0.01」「r=0.541, P<0.01」「r=0.551, P<0.01」「r=0.447, P<0.01」「r=0.508, P<0.01」，实际上是用 44 个观测点拟合一条穿过四个等级、而顶端两级各由 2 个点决定的直线。这样的相关系数对两个动脉瘤病例的取值极为敏感：任意一例的分级改变或测量误差，都足以让 r 与 P 明显移动。本文既没有给出相关分析的散点图数值，也没有做等级相关（Spearman）或 ordinal 回归的敏感性分析，直接把 Pearson 型 r 当作"剂量—反应"关系呈现。

### 相邻两句里，CAL 组"治疗后"的 IPF% 是两个不同的数

「The variation of IPF#, H-IPF, and IPF% …」一节的最后两句是：「Additionally, there was no significant difference in IPF% between the CAL group after aspirin treatment compared to before aspirin treatment (1.85±0.89 vs 2.14±1.06) (Figure 3H)」，紧接着「The levels of IPF#, H-IPF, and IPF% were significantly higher in the CAL group than in the NCAL group after aspirin treatment (6.74±2.85 vs 4.88±1.94, 0.48±0.34 vs 0.34±0.22, and 1.85±0.89 vs 1.14±0.52)」。前一句把 CAL 组"治疗后"写成 1.85±0.89、"治疗前"写成 2.14±1.06；后一句又把 CAL 组"治疗后"的 IPF% 写成 1.85±0.89。而同一节前文明确给出 CAL 组治疗前的 IPF% 是 1.85±0.89（「The IPF% of the CAL group and the NCAL group were significantly higher than that of the healthy control group (1.85±0.89 vs 1.89±0.74 and 1.04±0.42)」）。三处并置，1.85±0.89 既是"治疗前"又是"治疗后"，2.14±1.06 则无处安放。这两句支撑的正是全文的核心论点之一——CAL 组的 IPF 不能被阿司匹林降低——而它的两个数字互相矛盾。

### Table 2 首个数据行的点估计与置信区间不可能同时成立

Table 2 的列头是「Variables R SE 95% CI P-value」，首个数据行「11-DH-TXB2 (ng/mL) 0.039 0.113 0.178, 0.629 0.013」：点估计 0.039、标准误 0.113，而 95% 置信区间写的是 0.178 到 0.629。一个点估计为 0.039、标准误为 0.113 的统计量，其置信区间必然跨越 0（约 −0.18 至 0.26），不可能整体位于 0.178 以上。也就是说，这一行的 R、SE 与 CI 三者互不相容。同一张表还有第二处内在矛盾：正文写「there was no obvious correlation between the IPF% and the degree of coronary artery damage (r=0.31, P=0.54)」，而 Table 2 列出的 IPF% 是「0.445 0.174 0.043, 0.738 0.004」——P=0.004，显著。同一篇文章里，IPF% 与冠脉损害的关系一处被判为"无相关、P=0.54"，一处被判为"显著、P=0.004"，读者无法判断哪个是结果。表格的列名也值得推敲：如果这是"multivariate regression"，列头应当是回归系数（β）而不是 R（相关系数），且多元回归的每个自变量不可能各自带一个单变量意义上的 95% CI 与 P 值而不报告模型整体与共线性诊断。

### 方法说用 Wilcoxon 与配对 t 检验，Table 1 却写 one-way ANOVA

「Statistical analyses」一节只列了三种检验：连续变量用「Wilcoxon rank sum test」、分类变量用「Pearson χ2 test」、阿司匹林治疗前后「the percentage of IPF」用「Paired t-tests」。而 Table 1 的脚注写「P-value was calculated by one-way ANOVA test」——三组（HC、NCAL、CAL）的年龄、MPV、PDW、PCT 用的是单因素方差分析，方法段从未提及。更实际的问题是配对比较的覆盖范围：结果一节对 IPF#、H-IPF、IPF% 三个指标都做了治疗前后比较（Figure 3A、B、D、E、G、H），对 11-DH-TXB2、sCD40L、sP-selectin 也做了（Figure 4），而方法段只承认"IPF 的百分比"做了配对 t 检验。三个 IPF 指标、三个血浆标志物共六组配对比较，方法上只交代了一组，读者无法知道其余五组用了什么检验、是否校正了多重比较。在 44 例、六个指标、多个时间点与三个组别的组合下，未校正的多重比较会把偶发的 P<0.05 呈现为发现。

### 无法核实（需补充材料）

被排除的 IVIG 无应答者人数与其 CAL 发生率；CAL 的超声判读方式（判读者人数、是否盲法、是否重复测量）；44 例的入组连续性与筛查总数；三个 IPF 指标与三个血浆标志物各自的检验方法与多重校正；Table 2 的模型类型、自变量集合、共线性诊断与模型整体统计量；Figure 5 相关分析中各等级的具体人数与散点数值；年龄是否作为协变量进入回归；阿司匹林依从性与血清水杨酸浓度。以上正文与表格均未提供，本批判无法核实。

DeepSeek
