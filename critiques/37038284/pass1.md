# 老年精神分裂症患者事件相关电位 P300 的临床特征及危险因素（*Brain and Behavior*，2023）
证据基础：全文（*Brain and Behavior*，2023；DOI: 10.1002/brb3.2966，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 总数 138 与三个分组人数之和 308 无法同时成立

摘要 Methods 的开头是「A total of 138 elderly schizophrenic patients from January 2020 to December 2021 in the First Hospital of Hebei Medical University were enrolled in this retrospective analysis. Based on the violence risk assessment, 61, 102, and 145 patients were divided into high‐risk, medium‐risk, and low‐risk groups, respectively.」三组相加为 308。`## Subjects` 一节把同一句话又写了一遍（「Totally, 61, 102, and 145 patients were divided into high‐risk, medium‐risk group, and low‐risk groups」），表 1 与表 2 的表头也分别写「High‐risk group (n = 61)」「Medium‐risk group (n = 102)」「Low‐risk group (n = 145)」。全篇没有任何一处解释 138 与 308 的关系，也没有流程图或筛选过程说明这 138 人如何变成 308 人。对一篇全部结论都建立在组间比较上的论文，总样本量是唯一不能含糊的数字：如果以 308 为准，摘要的 138 是错的；如果以 138 为准，三组的 n 全部是错的，表 2 的 F 值、表 3 与表 4 的 OR 也就全部失去分母。这一处不澄清，后文任何统计量都无从核对。

### 名为回顾性研究，P300 却是入院后前瞻测量的

`## METHODS AND MATERIALS` 的首句写「This study was designed as a retrospective study」。但 `## Detection and analysis of auditory P300` 明确写「Auditory P300 was measured within 3 days after admission」，并且「It was performed for all patients every 3 days and five times in total」；`## Assessment of BVC` 写「The subjects were evaluated by two professional psychiatrists trained in the scale, twice a day for three consecutive days」。也就是说，脑电与量表都是研究期内现场采集的，不是从病历里调取的。这与「回顾性」的定义直接冲突。更实际的问题是时序：P300 在入院后 3 天内测，BVC 在连续 3 天内评 6 次，两者的窗口重叠，读者无法知道脑电是在暴力行为之前、之中还是之后记录的。一篇要论证「P300 可用于预测暴力」的论文，如果暴露测量与结局测量在同一窗口内且先后不明，预测的时间逻辑就不成立。

同一处还有两个未交代的汇集规则。第一，BVC 评了 6 次，`## Subjects` 说「The total points of each patient were evaluated by two independent doctors two times per day for 3 days」，但分组用的是哪一次、是 6 次的最高分、均分还是首次评分，全文没有说。第二，P300 测了 5 次（每 3 天一次），表 2 每组只有一个潜伏期与一个波幅，是 5 次的均值、首次值还是最优值，也没有说。这两项汇集规则直接决定分组与结局的稳定性：若用最高分分组，高暴力风险组的划分会系统性地偏向「曾经闹过一次」的患者；若用首次 P300，则测量噪声未做平均。重复测量本来可以用 ICC 或混合模型把个体内变异分离出来，本文把 5 次压成 1 个数，等于丢弃了唯一可估计测量误差的信息。

### 用 BVC 分组，再用 BVC 定义的结局做回归，构成循环

结局变量在全文从未被定义。摘要只写「risk factors of severe violence」，`## Statistical analyses` 写「Univariate logistic regression analysis was used to analyze risk factors for severe violence of elderly schizophrenics」，表 3 与表 4 的标题都写「severe violence」，但没有任何一句说明「severe violence」的判定标准、观察期与数据来源。而分组标准是清楚的：`## Subjects` 写「Patients with total points of 0 were divided into the low‐risk group, the ones with 1–2 points were divided into the medium‐risk group, and the ones with 3–6 points were divided into the high‐risk group」。

把这两处并置，最合理的读法是：因变量就是「是否属于 high‐risk 组（BVC 3–6 分）」。若如此，回归所做的就是从若干同期测量的变量去预测一个由 BVC 条目直接构成的分类，而 BVC 的六个条目中包含「verbal threat」「wounding behavior」「destructive behavior」——这些行为本身与「既往暴力史」和「被害妄想」高度共线。这不是预测，是同期相关，且相关的一部分来自构念重叠。作者没有说明因变量是 BVC 分组还是病历记录的实际暴力事件，也没有说明观察期长度，读者无法判断模型在预测什么。

### 表 1 的年龄行在算术上不可能，另有三处硬伤

表 1 年龄行写「67.92 ± 8.63」「69.96 ± 8.73」「71.87 ± 8.71」，检验值 0.096，P = .909。以表中人数（61、102、145）与这三个均值、标准差复算，组间平方和约 707，组内均方约 76，F 约为 4.7，对应 P 约 0.01。报告的 0.096 与 .909 对应的是一种「组间几乎无变异」的情形，与三个均值相差近 4 岁、每组标准差 8.7 岁的描述不相容。要么 F 值贴错，要么均值与标准差不是同一批数据算出的。

同一行还有第二处矛盾：`## Subjects` 给出三组的年龄全距分别是 61–75、62–79、62–84 岁，而对应的标准差是 8.63、8.73、8.71。对 n = 61 的样本，标准差 8.63 意味着约三分之二的观测落在均值 ±8.6 岁之内，即 59.3–76.6 岁，而文中给出的全距只有 61–75 岁，比 ±1 个标准差还窄。这种「全距小于一个标准差」的分布对 61 人的样本在统计上几乎不可能出现。此外纳入标准写年龄 60–86 岁，而三组的全距上限分别是 75、79、84，没有一组触及 86 岁。

第三处：婚姻状况行写作「0.526 2.971」，把 χ² 与 P 的位置对调了（2.971 不可能是 P 值）。第四处：自愿住院行写「13 (28.43)」，而 13/102 = 12.75%，两者相差一倍以上；同一行的另两组 7/61 = 11.48%、64/145 = 44.14% 都与百分比吻合，只有中间一组对不上。既往暴力史行写「54 (52.943)」，保留了三位小数，与全表两位小数的体例不一致。

还有一处检验口径不一致：既往暴力史行的 χ² 报告为 10.832，但以表中三个计数（49、54、64，合计 167，N = 308）做标准 2×3 卡方复算得约 22.8；而妄想被害行报告 38.648，用同样方法复算得 38.6，完全吻合。同一张表里两行用了不同的检验构造，读者无法知道哪一行的 P 值可信。

### 表 3 每一行的 β、OR、Wald 与 P 互相打架

表 3 六行里至少有三行在内部不可能成立。以「Regular medication」这一行为例：β = 1.421，Wald χ² = 5.611，P = .913，OR = 4.013（95% CI 1.282–12.098）。置信区间不含 1 的变量不可能有 P = .913；Wald 5.611 对应的 P 约为 .018，也不是 .913。「Voluntary hospitalization」这一行：Wald χ² = 1.867，对应 P 约 .172，表中写 .581。「Delusions of persecution」这一行：β = −1.628，换算 Exp(B) 应为 0.196，表中写 0.118；Wald χ² = 0.437 对应的 P 约 .51，表中写 < .001。反过来，β 与 Exp(B) 的关系在「P300 latency」行也不成立：β = 1.259 应对应 3.52，表中是 3.201。

更严重的是方向。表 1 显示既往暴力史在高危组占 80.33%、低危组 44.14%，妄想被害在高危组 63.93%、低危组 19.31%——两者都是高危组更高。但表 3 给这两项的 OR 分别是 0.609 与 0.118，表 4 给的是 0.119 与 0.412，全部小于 1，即「有既往暴力史、有被害妄想的人发生严重暴力的比值更低」。这与描述性数据的方向相反，与摘要「were independent influencing factors of severe violence」的表述也相反。除非作者把因变量的 0/1 编码反了（例如以低危组为事件），而全文没有交代编码方向。在编码方向未说明的情况下，读者无法判断这四个 OR 是危险因素还是保护因素。

### 单因素被称作「独立」，多因素里看不到被校正的变量

摘要 Results 写「Univariate logistic regression analysis showed that previous history of violence, delusion of persecution, P300 latency, and amplitude were independent influencing factors of severe violence」。单因素回归在定义上无法产出「独立」因子。`## Multivariate logistic regression analysis of severe violence in elderly schizophrenics` 一节写「After adjusting for age, gender, and other confounding factors, previous history of violence, delusion of persecution, and P300 latency and amplitude were used as independent variables」，但表 4 只有这四行，没有年龄、性别，也没有「other confounding factors」中的任何一个。被校正的变量既不在表里，也不在正文里，校正这件事只存在于一句声明中。

模型的参数密度也需要算一遍：因变量若是高危组（n = 61）对中低危组，事件数最多 61；表 4 有 4 个自变量加常数，约 15 例事件/参数，勉强够用；但若把 308 人全部投入而事件定义不清，则无法估计。全文没有报告模型的拟合优度、Hosmer–Lemeshow、AUC 或任何判别指标，而结论却要把它用于「预测」。

### 三组比较的事后检验与多重性

`## Statistical analyses` 写「All data were tested for normality and homogeneity of variance」，随后「One‐way ANOVA or nonparametric Kruskal–Wallis H test was used for comparisons of measurement data among the three groups」。表 2 报告的是 F 值（3.505 与 6.315），说明走的是参数路径。三组 ANOVA 显著之后需要事后两两比较，正文用了「p < .05」逐对描述（高危对低危、高危对中危、中危对低危），但 `## Statistical analyses` 没有提任何事后检验方法（LSD、Tukey、Bonferroni 都没有），也没有报告多重比较校正。两个结局（潜伏期、波幅）各三次比较，共六次，未校正。表 2 的脚注只有一句「p < .05 when compared with the low‐risk group」，上标只标了高危组，而正文同时声称「There was no difference in P300 latency between the high‐risk and medium‐risk groups」与「between the medium‐risk and low‐risk groups」——这两个「无差异」的结论没有任何数字支撑，读者不知道比较的 P 值是多少。

### 无法核实（需补充材料）

138 与 308 的关系，以及被排除者的数量与原因；「severe violence」的操作定义、观察期与数据来源；因变量的 0/1 编码方向；BVC 六次评分如何汇集成组别；P300 五次测量如何汇集成一个值；事后检验方法与多重比较校正；表 1 年龄行 F 值与 P 值的来源；自愿住院行 13 与 28.43% 何者为准；妄想被害行 χ² 与既往暴力史行 χ² 的检验构造；表 4 中被校正的变量清单；模型的拟合优度与判别力；听力筛查方法；患者服药状态（入组标准要求停药 2 周，而表 1 报告 27.87%–67.59% 规律服药）；伦理批号。以上均无法从正文核实。

DeepSeek
