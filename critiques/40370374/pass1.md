# 大气一氧化碳与精神及行为障碍住院量的关系：石家庄纵向研究（*Frontiers in Psychology*，2025）
证据基础：全文（*Frontiers in Psychology*，2025；DOI: 10.3389/fpsyg.2025.1573556，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 头号效应量的置信区间横跨无效线，却被称为「显著」

正文中（未标小节名）报告男性亚组的原句是「CO was significantly associated with hospitalization for psychiatric and behavioral disorders (OR, 1.336; 95% CI, 0.041–1.972)」。这个区间下界 0.041、上界 1.972，若按 OR 解读，它包含 1，即包含「无关联」；若按作者自己的口径「every 10 μg/m3 increase in CO」的 change rate 解读，它包含 0，同样包含无效应。无论按哪一种解读，这个区间都不能支撑 significant 一词。更基础的问题是量纲：同一篇论文里，主模型定义的是「logE(Yt) = βzt + …」的对数线性系数，结果段落却用 OR 表述，表 2 的表头又写「ER (95%CI)」（excess risk），三套量纲混用而没有一处换算说明。一个下界 0.041 的 OR 在流行病学上没有对应的现实情形——它意味着一氧化碳升高反而把住院风险降到原来的二十五分之一——这更像是模型输出被误抄或误换算，而不是一个可信的估计。全文其他亚组（女、<45 岁、≥45 岁、暖季、冷季）都只以图 3、图 4、图 5 呈现，正文没有给出任何一个亚组的点估计与区间，读者无法自行核对哪些区间跨过了无效线。

### 双污染物模型的五个估计里有四个跨过无效线

表 2 给出五个双污染物模型：CO–PM2.5 为 0.520（−0.102, 1.146）、CO–PM10 为 0.526（−0.001, 1.056）、CO–SO2 为 1.694（1.307, 2.083）、CO–NO2 为 1.290（0.952, 1.630）、CO–O3 为 0.347（−0.189, 0.885）。五个里只有校正 SO2 的那一个区间不含 0；校正 PM2.5、PM10、NO2、O3 之后，CO 的估计都不再显著。正文却写「after adjustment for nitric oxide and sulfur dioxide, the correlation of CO level with hospitalization number was still statistically significant」，摘要进一步写「A two-pollutant model confirmed CO as a major factor affecting hospitalizations, independent of other pollutants like nitric oxide and sulfur dioxide」。表 2 里 NO2 那一行的区间是 0.952–1.630，跨过 0；也就是说，正文与摘要所声称的「独立于 NO2」恰恰是表中唯一被明确否定的方向之一。这一段是本篇最需要作者出面澄清的地方：要么表 2 的数字抄错，要么正文的结论抄错，两者不能同时成立。

### 亚组之间没有做交互检验，季节还被定义了两次

正文中（未标小节名）写「We further tested the statistical significance of the differences between estimates of formation effects by calculating 95% confidence intervals using the following equation」，紧接着的公式在文本里只剩「Where and are the two class estimates, and are their respective standard errors」——两个待比较的估计与两个标准误的名称全部缺失，而且全文没有任何一处给出这个检验的结果。于是「男性比女性敏感」「≥45 岁比 <45 岁敏感」「暖季比冷季强」这三条结论，实际依据只是「一组显著、另一组不显著」的目视比较，这正是流行病学里被反复批评的「以显著性差别代替差别显著性」。季节的定义还前后不一致：一处写「cold [October to April] and warm [May to September]」，另一处写「warm: April to September, cold: October and January to April」，四月同时被划进两个季节，而亚组结果（图 5）恰恰依赖这条分界线。

### 滞后期的选择是搜索出来的，却没有报告搜索准则

模型部分写「we further introduced single-day lag 0–7 and multi-day moving average exposure, including lag0-1, 0–2, 0–3, 0–4, 0–5, 0–6」，随后只报告「lagging for 2 days (i.e., lag02) being the maximum estimated value」。在十余个滞后结构中挑「估计值最大」的那一个作为主结果，是把多重比较当成模型选择：被选中的 lag02 估计天然偏高，其置信区间也没有为「从十余个候选中择优」这件事做任何校正。全文没有给 AIC、没有给残差自相关检验（时间序列模型必须看的 PACF）、没有给准泊松模型的离散参数，也没有说明 7 df/年 的时间平滑项与 6 df 的温度平滑项是如何确定的——这三个自由度直接决定 CO 系数的大小，是这类研究里最敏感的参数。

### 表 1 的性别分层与总数互相矛盾

表 1 的日入院例数分布为：合计 25/50/75 百分位是 2、3、6；男性是 0、0、2；女性是 1、3、5。若男性每日入院数的中位数是 0、75 百分位只有 2，而女性的中位数是 3、75 百分位是 5，那么七年累计下来女性必然远多于男性。但正文写「The majority was male (n = 10,083)」，男性约占 63%。两处不可能同时为真。同一张表还把 CO 的 45.4 μg/m3 标在 MEDIAN 列，正文却写成「The daily average concentration of CO was 45.4 μg/m3」——中位数被称作平均值，而均值、标准差、最大值、超标天数一概没有。对一个以日均浓度为自变量的时间序列模型，暴露分布的尾部（重污染日）才是效应估计的主要来源，只给三个百分位数不足以判断暴露是否足以支撑剂量反应。

### 动物实验的样本量与表格数字都不支持所报告的比较

小鼠四组各 n=6，CO 暴露为「3,000 ppm CO environment for 40 min」。表 4 的开野实验数据里，运动时间与不动时间的标准差完全相同：对照组 286.82±9.98 与 13.18±9.98，Control+PD98059 组 284.82±8.81 与 15.18±8.81，CO 组 228.55±20.58 与 71.454±20.58，CO+PD98059 组 255.51±6.07 与 44.49±6.07；且每一组两者相加恰为 300 秒。这说明不动时间是由 300 秒减去运动时间派生而来，不是独立测量，因此「不动时间增加反映焦虑」这一推断没有独立数据支撑，只是同一段录像的另一种除法。CO 组的不动时间还写作 71.454 秒这样三位小数的数值，与其余两位小数不一致，提示表格由不同来源拼接。n=6 的组间比较使用非参数检验，正文没有给出任何一组的具体检验名称、统计量与 P 值，只在图注里给星号。

### 无法核实（需补充材料）

本文抽取文本除 `## Abbreviations` 与 `## References` 外没有保留任何小节标题，故上述内容只能按原句与表号定位。以下信息正文缺失而决定结论成立与否：各亚组的点估计与 95% 置信区间；交互检验的公式与结果；滞后结构的选择准则与全部滞后估计；准泊松离散参数、残差自相关检验、平滑项自由度的敏感性分析；CO 日浓度的均值、标准差与分布尾部；重复入院患者的去重规则（同一人多次入院是否计为多次事件）；七年间医院精神科床位与收治政策是否变化；血 MAPK3 检测的抑郁患者与健康对照人数、年龄性别构成与用药情况；动物实验的行为学统计方法与个体数据。以上均无法从正文核实。

DeepSeek
