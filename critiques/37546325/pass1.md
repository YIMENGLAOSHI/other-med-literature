# 夜班工作对早年经历地震应激成人代谢综合征的影响（*Frontiers in Public Health*，2023）
证据基础：全文（*Frontiers in Public Health*，2023；DOI: 10.3389/fpubh.2023.1139113，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 三组的年龄差就是暴露本身，而模型里没有年龄

`## Subjects` 用出生日期定义三个组：婴儿期暴露组出生于 1975 年 7 月 29 日至 1976 年 4 月 28 日（地震时 3 至 12 个月），产前暴露组出生于 1976 年 7 月 29 日至 1977 年 4 月 28 日（地震时在宫内），对照组出生于 1977 年 7 月 29 日至 1978 年 4 月 28 日。三个窗口首尾相接，宽度都是九个月，因此组别与出生队列是一一对应的：对照组必然最年轻，婴儿期暴露组必然最年长。表 1 的年龄为 37.5 ± 1.1、39.5 ± 0.5、38.5 ± 0.9，检验值 372.696，P < 0.001——三个均值相差 2 岁，标准差不足 1.2 岁，这正是出生窗口把组内变异压平的结果。

这一点在结果里的对应关系很清楚：MetS 患病率依次为 17.8%、21.3%、26.4%，两个暴露组都高于对照组，而两个暴露组都比对照组年长 1 至 2 岁。年龄是 MetS 最强的风险因素之一，腰围、血压、血糖三条判据都随年龄上升。然而 `## Statistical analyses` 与表 3 的协变量是「gender, smoking and alcohol status, sleep duration, sleep disorder，working shift and earthquake exposure」，没有年龄。`## Limitations` 只写「we corrected for sex as a confounding factor in multifactorial logistic regression (Table 3)」，对年龄一字未提。在一项暴露由出生年份决定的研究里，不校正年龄等于把队列效应写进暴露的系数；而婴儿期暴露组在调整模型中的 OR 只有 1.278（0.843–1.937，p = 0.247），一旦纳入年龄，很难想象它还会保持方向。

与年龄并列的问题还有一处归类空档：出生于 1977 年 4 月 29 日至 1977 年 7 月 28 日的人，既不在产前暴露窗内，也不在对照组的窗口内（对照组写「born between July 29, 1977 and April 28, 1978 or one to 1.9 years after the earthquake」），全文没有说明这批人如何处置。

### 白班被定义成十六小时，而夜班暴露没有任何剂量信息

`## Subjects` 写「The workers change shifts at 8:00 am and midnight; hence, participants were classified into the day shift (from 8:00 am to 24:00) and the night shift (from 24:00 to 8:00 am the next day)」。按此定义，白班是连续十六小时，夜班是八小时，两者时长不等；而矿业集团的常见排班是三八制或四六制轮班，不会出现十六小时连续班。这个定义本身可能只是把「是否上夜班」粗略二分，但文字把它写成了具体时段，读者无从判断实际执行的是哪一种。

更关键的是剂量。全文没有报告夜班年限、每月夜班数、是否固定夜班还是轮转、研究时点前最后一次夜班距今多久。夜班对代谢的影响是剂量依赖的，一个刚上夜班半年的人与一个上了二十年夜班的人被并入同一组，效应会被稀释；反过来，若两组在夜班年限上本来就有差异，比较也不成立。`## Introduction` 引用的既有研究讲的是「permanent night shift」与「permanent day work」的对比，而本文的分组并没有说明是否为固定班。这一整块信息的缺失，使「夜班」这个自变量实际处于未定义状态。

### 全文的核心结论不来自多因素模型，而来自一张未校正的 2×2 表

摘要 Conclusions 的第一句是「The risk of MetS is significantly higher in night shift workers exposed to earthquake stress during infancy than day shift workers」，摘要 Results 里对应的证据是「χ2 = 8.053, p = 0.005」。这个数字出自表 2，即按地震暴露分组后再按班次二分的三张 2×2 表。以表中计数复算（婴儿期组白班 133 人 25 例、夜班 59 人 27 例）可得 χ² 约 8.05，与报告值吻合，算术没有问题。但表 2 是纯粹的粗率比较：没有校正任何变量，没有交互作用检验，也没有说明这三次比较是否做了多重性处理。

与此同时，表 3 的多因素模型中根本没有 working shift 这一行。`## Multivariate logistic regression analysis of MetS risk factors` 之后的一句写「Factors that including gender, smoking and alcohol status, sleep duration, sleep disorder，working shift and earthquake exposure were used as independent variables」，即作者声明班次进入了模型，但表 3 只列出性别、吸烟两项、地震暴露两项、睡眠时长两项，酒精、睡眠障碍与班次三组变量全部不见。结果是：全文最重要的一句话（婴儿期暴露 + 夜班风险最高）所依据的是未经校正的单格比较，而被声称为校正后的模型既没有包含班次，也没有包含班次与暴露的交互项。要支撑「夜班放大了婴儿期暴露的效应」，正确做法是在模型中放入 night shift × exposure 的交互项并报告其似然比检验，本文没有做。

顺带可以算一下这个交互项背后的事件密度：婴儿期暴露组的夜班亚组共 86 人、27 例 MetS，是全表唯一达到显著的格子。三个暴露组各分白夜两班，共六次比较，未做 Bonferroni 或其他校正；按六次比较校正后，0.005 会变成 0.03 左右，仍在边缘。这一点作者没有讨论。

### 表 3 缺参照行、缺截距、缺模型信息，且把两个方向都升高的睡眠时长只报一半

表 3 的睡眠时长部分只有「<7 h」（B = 0.494，p = 0.015，OR 1.638，95% CI 1.101–2.437）与「>7 h」（B = 0.421，p = 0.053，OR 1.523，95% CI 0.994–2.334）两行，参照组「7 h」（表 1 中占 36.3%、39.8%、33.0%）在表中不出现，读者只能靠推理知道参照是 7 小时。这两行的形态值得注意：<7 h 与 >7 h 的 OR 都大于 1，即呈 U 形，两端都高于 7 小时；但摘要与结论只写「participants who sleep fewer than 7 h per night ... had a higher risk」，对 >7 h 的 1.523（p = 0.053）不提。这不是错误，是选择性呈现：同一模型里方向相同、量级相近的另一个点估计被省略，读者会误以为只有短睡眠有害。

表 3 还缺三样东西：截距（常数项）、样本量与事件数、拟合优度。性别行的版式是「Gender Male Female −0.999 0.042 0.368 (0.140, 0.965)」，两个类别并列却只给一组系数，参照类别只能靠 OR 小于 1 反推（若参照为男性，则女性的 OR 为 0.368）。摘要据此写「male participants had a higher risk develop MetS than female participants」，方向没错，但表内没有任何一处写明参照是男性。对一篇把「性别是保护因素」写进讨论的论文，这一处含糊会让读者无法独立核对。

### 结局定义里有一条判据无法执行，术语上又把患病率写成发病率

MetS 的判据第 2 条写「fasting blood glucose ≥6.1 mmol/L or blood glucose ≥7.8 mmol/L 2 h after glucose load and/or diagnosed treated with diabetes」，而 `## Biochemical measurements` 只有空腹静脉血、EDTA 抗凝、3000 g 离心 10 分钟、氧化酶法测总胆固醇与甘油三酯，没有口服葡萄糖耐量试验。因此「2 小时血糖」这条判据在本研究中不可执行，实际起作用的是空腹血糖与自报糖尿病史两项。第 5 条 HDL-C 用「<1.04 mmol/L」，第 4 条 TG 用「≥1.70 mmol/L」，与国内 2017 版指南一致，这部分没有问题。

术语上，标题与摘要用 incidence（「The incidence of MetS was greatly higher」「MetS incidence in earthquake exposure groups」），但数据来自 2014 至 2015 年的一次横断面调查，没有随访，`## Results` 中的 187 例（21.5%）是时点患病数。把 prevalence 写成 incidence 会改变读者对效应量的理解，也影响到「risk」这个词能否成立：横断面数据给出的是患病比值，不是发病风险。

### 抽样分母缺失，且两侧排除都发生在「已完成问卷」之后

`## Results` 写「Employees of the Kailuan Mining Group were scanned; 928 individuals satisfied the inclusion standards and agreed to take part in the research, and 58 additional individuals were excluded after the participants completed the questionnaire and the PSQI」。这里有两个问题。第一，「were scanned」后面没有人数，从接触、邀请到同意这一层的应答率无法计算，而 928 人最终只剩 870 人，被排除者占 6.3%，看似不多，但真正影响代表性的是那 928 之前的分母。第二，58 人的分项相加正确（10 + 17 + 31 = 58），但这三类的性质完全不同：10 人缺睡眠与地震暴露数据、17 人母亲孕期有其他应激、31 人拒绝采血。拒绝采血者可能与代谢状况相关（越担心自身健康的人越可能配合检查，反之亦然），而这 31 人是在完成问卷与 PSQI 之后退出的，意味着他们的问卷数据已存在却被整体剔除，作者没有做任何敏感性分析。

### 无法核实（需补充材料）

被接触、被邀请的总人数与应答率；出生于 1977 年 4 月 29 日至 7 月 28 日者的组别归属；夜班年限、每月夜班数、固定夜班还是轮转；白班十六小时这一描述的实际情况；working shift、alcohol、sleep disorder 三组变量是否进入模型及为何不在表 3；night shift × exposure 交互项；模型的事件数、截距与拟合优度；是否做过口服葡萄糖耐量试验；CTQ 与 LES 是否进入任何分析；母亲孕期疾病的核实方式；31 名拒采血者的问卷数据去向；伦理批号覆盖的调查年度。以上均无法从正文核实。

DeepSeek
