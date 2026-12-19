# 石家庄市颗粒物短期暴露与精神障碍住院的生态学相关（*Scientific Reports*，2023）
证据基础：全文（*Scientific Reports*，2023；DOI: 10.1038/s41598-023-37279-7，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 日均值乘以天数得不到 10,709 例，说明零入院日被丢掉了

`## Data description` 写"From January 1st, 2014 to December 31st, 2019, a total of 10,709 patients met the ICD-10 diagnostic criteria for mental disorders in the two hospitals, with 32.99% being males and 54.51% being 45 years or younger"，Table 1 写"No. of daily admissions for mental disorders (n) 6.69 ± 13.98 1 2 3 6 163"（依次为均值、标准差、最小值、25 分位、中位数、75 分位、最大值）。2014 年 1 月 1 日到 2019 年 12 月 31 日共 2,191 天，10,709 除以 2,191 等于 4.89，而表中日均值是 6.69。反过来算，10,709 除以 6.69 等于 1,601 天；男性比例 32.99% 对应 3,533 人，除以日均 2.21 也是 1,598 天；年龄 ≤45 岁占 54.51% 对应 5,838 人，除以 3.65 同样落在 1,600 天附近。三个独立数字一致指向约 1,600 天，而不是 2,191 天。差额约 590 天，占整个观察期的 27%。这只有一种合理解释：日均值是在"有入院记录的日子"上算的，无入院的日期被从序列中删除。时间序列设计的核心是把每日计数（含 0）作为因变量，删除约四分之一的天数会同时改变分母、破坏自相关结构，并让暴露均值被系统性地抬高（被删掉的多是污染较轻、就诊也较少的日子）。

### 六个亚型的日均值相加超过总日均值

Table 1 的亚型日均值依次为精神分裂症 1.49、心境障碍 3.38、焦虑障碍 0.39、器质性精神障碍 0.66、其他精神障碍 1.35，五项相加等于 7.27，而总精神障碍的日均值为 6.69，高出 0.58/天（约 8.7%）。若存在同一患者同时带有两个诊断的情况，需要在方法中说明并给出合并规则；若不存在，则总量与分量至少有一处错误。Table 1 的分性别（2.21 加 4.49 等于 6.70）与分年龄（3.65 加 3.05 等于 6.70）都能对上，说明作者是按同一口径做的拆分，唯独亚型拆分对不上。这一处误差直接落在本文第二层结论上——"mood disorders and organic mental disorders"被报告为唯一有统计学意义的两个亚型，而它们的计数基础正是这张表。

### 15 个暴露窗口逐一计算后取最大值，显著性由选择过程本身制造

`## Statistical analyses` 写"we further introduced both single-day lags from 0 to 7 and moving average exposure of multiple days, including lag0–1, 0–2, 0–3, 0–4, 0–5, 0–6, 0–7"。也就是 8 个单日滞后加 7 个累积窗口，共 15 个暴露定义；再乘以 2 种污染物与 6 个结局，共 180 个估计。结果段报告的却是"its cumulative effect was greatest at lag01"与"the peak of the cumulative effect of PM10 was at lag05"，即以"效应最大"的窗口作为主结果。这不是预先设定的分析：在 15 个高度相关的窗口里挑出最大值，其置信区间必然过窄，P 值必然偏小。正文既没有对窗口数量做任何校正，也没有说明主窗口是在看到数据之前确定的。摘要中"significant short-time effects of PM2.5 on overall MDs at lag01 and PM10 at lag05"这句，本质上是把选择过程的产物写成了发现。

### 敏感性分析表里有一个置信区间装不下自己的点估计

Table 2 每个自由度对应一行，PM2.5 与 PM10 各一个估计。PM10 在 df=5 一行写作"1.43 (0.96, 1.09)"：点估计 1.43 不在区间 [0.96, 1.09] 之内，且区间宽度仅 0.13，而相邻的 df=4 行为"1.62 (1.17, 2.09)"、df=6 行为"1.47 (0.99, 1.95)"，宽度都在 0.9 左右。这一格不仅自相矛盾，还与它上下两行的精度相差近七倍，只能说明单元格内容与统计输出不对应。同表还有一个结构问题：正文说主模型用每年 7 个自由度，而 Table 2 报告的是 lag02 的估计，主结果却是 lag01（PM2.5）与 lag05（PM10），敏感性与主分析用的不是同一个暴露窗口，无法用来支持"models were stable"。

### 效应修饰的检验公式在正文里是空的，结论却称差异显著

`## Statistical analyses` 写"We further evaluated the statistical significance for the differences in estimates across strata by calculating 95% confidence intervals (CI) as (,where and are the estimates for two categories, and are their standard errors."括号里应有一个公式，文本中只剩一个左括号与一个逗号，公式与符号定义全部缺失。而摘要写"the effect modification by sex or age is statistically significant, with males and the elderly (≥ 45 years) having a stronger effect"。Table 3 给出的两个性别估计为男性 1.37（95% CI 0.24–2.52）与女性 0.90（0.23–1.57），两个区间大幅重叠；年龄组为 <45 岁 0.92（0.14–1.70）与 ≥45 岁 1.21（0.37–2.06），同样重叠。按常规的交互检验，区间重叠通常意味着差异不显著。作者既没有给出交互项 P 值，也没有给出公式，却把"效应修饰显著"写进了摘要。

### 双污染物模型让 PM10 的效应翻了四倍，却被称作稳健

Table 4 显示 PM10 单污染物模型在 lag05 的 ER 为 1.01%（95% CI 0.32–1.71%），而 PM10 加 CO 的双污染物模型在同一窗口为 4.05%（3.16–4.93%），PM10 加 O3 为 3.36%（2.64–4.07%）。同一个暴露、同一个结局、同一个窗口，仅加入一个共污染物，效应量增大到四倍，这通常意味着共污染物与 PM10 高度共线、或模型对共线性格外敏感。正文对此只写"the two-pollutant model exhibited a slightly improved influence"，并把 Table 4 当作敏感性分析"confirmed that our models were stable"的一部分。文中没有任何一对污染物的相关系数，也没有报告加入共污染物后 PM10 自身的方差膨胀情况。

### 因变量是"入院次数"而非"患者数"，重复入院未处理

`## Data collection` 写"the patients admitted to the hospital due to mental disorders were pulled from the hospital information system every day"，全部计数以"入院"为单位。精神障碍患者在 6 年间多次入院十分常见（心境障碍、精神分裂症的复发再入院），同一人在不同日期被重复计数，观测之间不再独立。方法部分没有任何关于去重、按患者标识合并或把重复入院作为随机效应的说明，也没有报告人均入院次数。时间序列模型假定每日计数近似独立同分布（在控制时间趋势后），重复测量破坏这一假定，会使标准误被低估。

### 结局把痴呆与谵妄并入"精神障碍"，与心境障碍同等对待

Table 1 的脚注写"Organic mental disorders include Alzheimer's disease, vascular dementia, delirium, etc."，而总结局是把器质性精神障碍、精神分裂症、心境障碍、焦虑障碍与其他精神障碍相加。把阿尔茨海默病、血管性痴呆与谵妄放进同一个"精神障碍"总量，再与心境障碍并列比较，等于把神经退行性疾病、急性意识障碍与情感障碍混为一谈。这不仅是分类问题：器质性精神障碍的入院往往由躯体疾病（感染、电解质紊乱）触发，而这些因素与季节、气温、流感流行同步变化，恰恰是模型里没有控制的。本文据此得出"PM 对器质性精神障碍的累积效应显著"，无法与"冬季感染导致谵妄入院增加"这一更简单的解释分开。

### 无法核实（需补充材料）

两个医院覆盖的人口占石家庄常住人口的比例，以及研究期间是否有院区搬迁、床位或精神科医师数量变化；每日入院计数中零值日的具体天数；亚型日均值相加超出总量的原因与合并规则；重复入院的比例与人均入院次数；入院记录的 ICD-10 编码层级（三位码还是四位码）与编码员一致性；污染物与气象数据的缺失日及其插补方式；模型中族的设定（quasi-Poisson 或负二项）与离散参数；是否控制法定节假日与流感流行；双污染物模型中各污染物之间的相关系数；效应修饰检验的公式与交互项 P 值。以上均未提供，本批判无法核实。

DeepSeek
