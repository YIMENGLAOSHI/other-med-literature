# 显著影响蛹期辐照蚊虫剂量-反应的关键因素鉴定（*Parasites & Vectors*，2019）
证据基础：全文（*Parasites & Vectors*，2019；DOI: 10.1186/s13071-019-3698-y）

## 第二遍：证据强度、偏倚与结论边界

### 湿处理与低氧处理的剂量学在容器之外完成，几何与衰减差异未被排除
剂量学一节写 "Three films of either HD film (for doses > 60 Gy) or MD film (for < 60 Gy) were packed in aluminium envelopes (to avoid getting wet) and placed directly above and below the pupae samples"。低氧组 160 只蛹装在 1.5 mL Eppendorf 管内，常氧组放在 100 × 15 mm 培养皿中央直径 2 cm 的环内；两种容器的壁材、壁厚、水层与样品几何都不同。作者用 PMMA 罐体把罐内 DUR 从 1.8 改善到约 1.3、再把样品固定在中央位置压到 1.1 以下——这套论证只对培养皿成立。1.5 mL 管内的水层会改变光子通量与散射条件，而剂量计装在管外铝袋中，恰恰测不到管内的实际剂量。于是"湿处理/低氧使诱导不育下降"这一结论，与"湿处理组实际接受剂量更低"无法区分。

### 三种蚊各用一个不同的诊断剂量，倍数不能横向比较
低氧实验的剂量分别是 "70, 35 and 95 Gy for Ae. aegypti, Ae. albopictus and An. arabiensis"，选择原则是"预期诱导低于 100% 不育"。由此得到的残余生育力倍数 3.8、2.3、3.0 分别落在 70、35、95 Gy 三个不同剂量点上，而剂量-反应曲线在接近完全不育的区段是非线性的：剂量越高，同样的氧效应在绝对不育率上越被天花板效应压缩。作者在讨论中写 "This was most pronounced in Ae. albopictus following exposure at 35 Gy with more than a 30% reduction, followed by An. arabiensis and Ae. aegypti with a 5 and 6.6% reduction"，把一个低剂量组的相对变化与两个高剂量组的相对变化并排排序，读者容易误读为物种间敏感性差异。若要比较物种，正确做法是在各自的剂量-反应曲线上取诱导不育相同的区段（例如都在 90% 附近），再比较达到该水平所需的剂量。

### 承载最强结论的那一组，作者自己承认对照孵化率异常低
Ae. albopictus 的对照孵化率在 Table 3 中最低，正文也写 "Control hatch rates averaged 85%, 67% and 70%"，并在讨论中直说 "The large difference seen in Ae. albopictus may be due to the overall low hatch rate in this particular cohort. The strain is usually reported to have a hatch rate of over 75%"、"The reduced hatch in controls versus the high fertility in treatment groups may be due to poor storage condition of the eggs, or due to ad hoc diapausing behaviour of the females"。诱导不育是以对照孵化率作分母的比值（RF = HRtx/HRc × 100），分母偏低会系统性抬高该组的诱导不育估计，也会放大处理间差值。既然作者已怀疑该批卵的储存或滞育异常，2.3 倍这一数字就不该与另两个物种并列作为核心结果。作者的处理是把它写进讨论的一句解释，而不是在结果中降级或重做；以诱导不育为终点时，分母的可靠性决定结论的可靠性，这在方法学论文中尤其不能含糊。

### 地理来源实验的蛹龄窗口，恰好等于后来被证明有影响的年龄跨度
该实验写 "Pupae were collected on the sixth day at either 09:00 h, 12:00 h or 15:00 h to obtain > 40-h-old pupae by the time of irradiation"，即同一实验内蛹龄的采集时刻相差 6 h。而年龄实验证明 40 Gy 下 45–50 h 组与 26–42 h 组、20–24 组的诱导不育分别有显著差异（IS 从 93.45% 到 98.93%）。用存在 6 h 蛹龄差异的样品去论证"地理来源不影响敏感性"，等于把一个已知有效的因素放进了误差项；四个虫株的孵化与发育速度若不同，蛹龄差异还会与来源共变。实验没有报告各株在辐照时刻的实际蛹龄分布。补救并不复杂：记录各株从产卵到化蛹的小时数，把蛹龄作为协变量放进模型，或统一在化蛹后固定小时数取材。

### 只有不育率与寿命，没有交配竞争力，SIT 层面的推论越界
终点是孵化率、诱导不育率与雄虫寿命（Table 2 的 50%/90%/100% 减员天数、log-rank 且 Bonferroni 校正至 P < 0.0033）。全文没有测交配竞争力、精子竞争、多次交配后的再交配率、飞行能力或野外寿命，也没有测辐照后雄虫的求偶行为。作者在讨论中承认 "the resulting male adult competiveneness was not included in this study"，但结论仍写 "This demonstrates the need for further clarification in larger-scale trials for the development of standardized methods"，并把结果直接联系到广州 Wolbaki 设施 25 万只规模的湿法辐照。以"孵化率下降"这一单一终点支撑"SIT 操作规范需重估"，跨度偏大。对 SIT 而言，决定野外效果的是不育雄虫的交配竞争力与寿命的乘积，本文只测了后者，且只在一个剂量（40 Gy）下测。

### 结论边界
本文能支持的最小命题是：在 Gammacell 220（Co-60，剂量率 1.478 至 1.296 Gy/s）与文中剂量学条件下，埃及伊蚊蛹的诱导不育率随蛹龄增加而下降（40 Gy，45–50 h 组 93.45% 对 10–24 h 组 98.93%），蛹体大小（< 0.900 mm 对 > 1.100 mm，30 Gy）在 P = 0.94 下未见差异，四个地理来源的埃及伊蚊与两个来源的白纹伊蚊在同一剂量下未见差异，且浸水或密闭管内处理会降低诱导不育。它不能支持的是：给出任何物种的推荐辐照剂量；把三个物种的倍数变化解释为敏感性差异；把"缺氧有辐射保护作用"当作已被测量的机制——氧水平从未被直接测定。

### 无法核实（需补充材料）

- 1.5 mL 管内顶空与溶氧的实测值（全文无电极读数）；
- 湿处理与常氧处理的实际吸收剂量（剂量计在容器外）；
- 各虫株在辐照时刻的实测蛹龄分布；
- 白纹伊蚊该批卵的储存条件与滞育比例；
- 三个诊断剂量对应的完整剂量-反应曲线；
- 辐照后雄虫的交配竞争力与精子竞争数据；
- 各处理组的亲本数量、孵化卵数与未孵化卵判读的一致性；
- 剂量率随源衰变的逐实验校正记录；
- Table 2、Table 3 的原始数值表；
- 各实验的批次间温度与湿度记录。

DeepSeek
