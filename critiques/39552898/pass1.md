# HALP 评分与 III 期肺鳞癌根治性放疗患者预后的相关性（*Journal of Thoracic Disease*，2024）
证据基础：全文（*Journal of Thoracic Disease*，2024；DOI: 10.21037/jtd-24-1513，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 界值在同一篇论文里有两个数：24.3 与 23.2

摘要写"the cutoff value for the HALP score was 24.3"，Table 1 的分组也一律标为"<24.3"与"≥24.3"，但 Discussion 中写"Our study was a retrospective analysis of 206 patients with stage III LUSC who received radical radiotherapy, and a HALP score cutoff value of 23.2 was used."24.3 与 23.2 相差 1.1 分，足以把一批患者在高、低组之间搬动；而 79 例与 127 例的分组比例、全部 KM 曲线与 Cox 模型都建立在界值之上。文中没有说明 23.2 是笔误、还是另一个时间点（例如 PFS 与 OS 各用一个界值）的结果。`Optimal truncation value for continuous variables` 一节写"the cutoff values for OS and PFS of the HALP score, PNI, and SII were 24.3, 45.2, and 865.4"，三个数字对应三个指标，看不出 OS 与 PFS 是否各有独立界值；若各有一个，应当报告六个数字而非三个。

### X-tile 在同一队列里找界值再在同一队列里做生存分析

X-tile 的原理是穷举所有切点、取 log-rank 卡方最大者，本质是一次未校正的多重比较。本文用它在这 206 例中选出 HALP、PNI、SII 各自的界值（Figures 1、2 共六幅图），随后用同一批 206 例报告 P<0.001、P=0.002 的组间差异，并在同一批数据上拟合 Cox 模型。这种做法会系统性高估效应：切点搜索本身已经消耗了自由度，未在独立队列复核，也没有对"切点搜索"做任何校正（如报告 optimism-corrected 的 C 指数或 bootstrap 校正的 HR）。PNI 的界值 45.2 与该指标的中位数 45.22 几乎重合，SII 的 865.4 也贴近中位数 805.63，说明 X-tile 实际可能只是回到了中位数附近，那么所谓"最优截断"并未带来额外信息，反而使 P 值失去意义。

### 化疗例数在两处对不上

Methods 的 `Chemotherapy regimens` 写"Among the whole group, 155 patients received chemotherapy, 74 of whom were treated with synchronous chemotherapy and 81 with sequential chemotherapy"，74 加 81 正好 155。但 Table 1 的"Concurrent chemotherapy"一行是 No 50（24.3%）、Yes 156（75.7%）。同一篇论文里，接受化疗者一处是 155、一处是 156；接受同步化疗者一处是 74、一处是 156。这不是四舍五入的差别：同步化疗在 Table 2、Table 3 中都是显著的预后因素（OS 的 HR=0.589，P=0.001；多因素 0.705，P=0.03），分组人数错一倍，这个 HR 就无法解释。

### Table 1 的 SII 一行纵横都不闭合

Table 1 的 SII 行写着"≤865.4 111（53.9）22（27.8）99（78.0）"与">865.4 95（46.1）57（72.2）28（22.0）"。按行看，22 加 99 等于 121，57 加 28 等于 85，两行合计 206；按列看，低 HALP 组应为 79 例、高 HALP 组应为 127 例，而 22+57=79 恰好对、99+28=127 恰好对。也就是说，两个分组列的数字彼此吻合，出错的只是"Total number"一列的 111 与 95——正确值应为 121 与 85。表内同一行的合计与分组数互相矛盾，而 SII 又是 Table 2 中的显著变量（OS 的 HR=1.458，P=0.009），读者无法判断哪个数是实际统计用的。

### 单因素表的置信区间出现不可能值

Table 2 的 N 分期 N3 行，OS 一栏写"1.929 (1.217–1.827)"，点估计 1.929 落在了置信区间 1.217–1.827 之外，区间上界比点估计还小，这在数学上不可能出现。同表 PFS 一栏的 N3 是"1.822 (1.151–2.885)"，形态正常，说明 OS 那一个区间至少有一位数字错了。N 分期在本文是重要的分层变量（N3 占 77 例，37.4%），其 HR 与区间被写进摘要之外的结论链条；一个不可能区间意味着这张表至少有一处未经核对。同一张表还把单因素分析的表头写成"aHR (95% CI)"，aHR 是校正后 HR 的缩写，单因素未校正，标签本身就用错了。

### 多因素模型里放进了结构共线的两个指标

HALP 的定义是"hemoglobin (g/L) × albumin (g/L) × lymphocyte (109/L)/platelet (109/L)"，PNI 的定义是"serum albumin value (g/L) + 5 × total peripheral blood lymphocytes (109/L)"，两者共用白蛋白与淋巴细胞两个分量，而 Table 3、Table 4 把 HALP 与 PNI 同时放进同一个模型（OS：HALP 1.538，PNI 2.010；PFS：HALP 1.399，PNI 1.966）。这种结构共线会使两个 HR 互相拉扯、方差膨胀，而作者既未报告共线性诊断（VIF 或相关矩阵），也未做"只放 HALP"或"只放 PNI"的敏感性模型。于是"低 HALP 是独立危险因素"这一结论无法与"低 PNI 是独立危险因素"分开——两者可能只是同一个营养-免疫状态的两种算法。

### 随访时间与删失的处理不足以支撑 3 年率的解释

`Survival analysis` 写"All patients were followed up until October 31, 2022; two cases were lost to follow-up, The median follow-up time was 18.5 months, ranging from 2 months to 138 month"，随后报告 1、2、3 年 OS 率分别为 65.3%、36.1%、20.2%，3 年 PFS 率为 17.7%。问题在于入组截止到 2020 年 12 月，而随访截止到 2022 年 10 月，最后一批患者的可能随访时间不足 23 个月，因此 3 年率必然建立在部分患者尚未到达该时点的基础上，属于重删失区间的估计。作者没有报告反向 Kaplan-Meier 的中位随访时间，也没有给出各时点的风险人数，读者无法判断 3 年这一列的估计是否稳定。中位随访 18.5 个月与 3 年率并列出现，是本文生存报告里最容易误导的一处。

### 无法核实（需补充材料）

HALP 界值究竟取 24.3 还是 23.2、OS 与 PFS 是否各有界值；接受化疗与同步化疗的实际例数（155/156、74/156）；SII 行的正确合计（111/95 或 121/85）；N3 的 OS 置信区间正确值；共线性诊断与仅含单一指标的敏感性模型；X-tile 切点搜索的校正方法；失访 2 例的处理；2011 至 2020 年跨分期版本（AJCC 第 7 版到第 8 版）的重新分期规则——正文均未提供，本批判无法核实。

DeepSeek
