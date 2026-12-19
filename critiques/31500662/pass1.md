# 显著影响蛹期辐照蚊虫剂量-反应的关键因素鉴定（*Parasites & Vectors*，2019）
证据基础：全文（*Parasites & Vectors*，2019；DOI: 10.1186/s13071-019-3698-y）

## 第一遍：研究方法与统计

### 五个因素各做一个小实验，重复数从二到四不等
作者在背景末尾自陈 "The experimental methods change between experiments as new information regarding certain parameters became available... It is for this reason that the sample sizes and number of repetitions, or selected doses vary in the different experiments"。落到具体数字：地理来源实验每株 50 只雄蛹、3 次重复；年龄实验每组仅 2 次重复（对照 3 次）；体型实验 4 组各 30 只、4 次重复；湿/干实验每处理 100 只、3 次重复；低氧实验 4 次生物学重复（按蚊 3 次）各含 3 次技术重复。五个因素由五套不同规模的设计承担，彼此之间没有共同的对照批次，因此无法评估因素间的交互（例如年龄与湿度的联合效应），也无法把各因素的效应量放在同一尺度上比较。

### 年龄实验的统计单元是卵，标准误被写成 0.00
Table 1 的 n 是卵数（对照 1942、其余 507 至 1262），SE 一列在五个辐照组全部写作 0.00，而 "IS" 一列却给到小数点后两位并标注了 a 至 e 的上标字母。若统计单元是每次重复的孵化率（每组 2 次重复），SE 不可能在小数点后两位上恒为零；若统计单元是单枚卵，则 507 至 1262 枚卵来自同一批 40 至 50 只雄蛹与同笼雌虫，彼此不独立，属典型的伪重复。两种解释都指向同一处缺失：作者没有交代混合模型中随机效应的层级，也没有交代卵数是否作为二项分母进入模型。

### F 值与相关系数的写法都超出了数值本身的含义
正文写 "The radiosensitivity was significantly impacted by pupal age (F(5, 7) = 34218, P < 0.0001)"。以 Table 1 的 13 个观测（对照 3 加五组各 2）计，误差自由度为 7，与括号中的 7 相符；但 F 达到 34 218，意味着组内方差几乎为零，这与 SE 全部为 0.00 相互印证——要么模型把远小于报告精度的噪声当成了残差，要么原始值在分析前已被四舍五入。同一段把相关系数写成 "R2 = − 0.9513; youngest age per group: R2 = − 0.9593; oldest age per group: R2 = − 0.8983"，决定系数不可能为负，这三个数实际是 r 而非 R²。同一段还并列 "using median age per group"、"youngest age per group"、"oldest age per group" 三种取值方式，等于对同一批数据做三次相关再挑最好的一次报告，却未说明为何需要三种口径。

### 成对比较的 P 值个数与比较次数对不上
年龄实验写 "old pupae (45–50 h) were more resistant ... [P < 0.05 for all comparisons (P < 0.0001, P = 0.0082, 0.00057 and 0.00022, P < 0.0001]"，方括号未闭合，括号内列出五个数值却只对应四次比较；紧接着 "Pupae older than 26 h were also more resistant than that of age below 24 h (P = 0.0018 and 0.0061)" 又给出两个值。地理来源实验写 "P > .05, for all comparisons (P = 0.1873, 0.4215, and 0.3919)"，四株埃及伊蚊两两比较有六对，只报了三个 P 值。这些不是排版小节，而是读者无法据以复算的部分。更根本的是精度不一致：同一批成对比较里出现 P < 0.0001、P = 0.0082、0.00057 与 0.00022 四种写法，读者无法判断这些值是 Tukey 校正前还是校正后。按 Methods 所述，年龄组的成对比较应经 Tukey，校正后的最小可达 P 值随组数增加而抬高，与 0.00022 这类数值并不必然矛盾，但仍需与原始输出对应。

### 湿/干实验报告的检验与声明的模型不一致
统计一节写 "A Gaussian linear mixed-effects model fit by maximum likelihood, with pupal size as fixed effect and repetitions as a random effect was used ... The same analysis was used to test the effects of sample preparation and ambient conditions during exposure on induced sterility"。但结果段给出的是 "t(104) = − 2.87, P = 0.0049"。3 次重复、每处理 100 只蛹的设计，其重复层面的自由度应为 4，104 这一数值只能来自把单只雄虫或单枚卵当作独立观测。声明用混合模型、报告却用 t 检验，读者无法判断哪一个才是最终分析。同类问题还有体型实验：声明用线性混合模型（"with pupal size as fixed effect and repetitions as a random effect"），结果只给 "P = 0.94"，未给固定效应估计值、标准误与自由度。若混合模型确为最终分析，应报告各处理的固定效应系数与置信区间，这比一个 P 值更能说明没有差异这一结论的可靠程度。

### 低氧环境是推定出来的，摘要与正文对氧水平的说法还不一致
样品制备写 "male pupae were counted into batches of 160 and were placed in 1.5 ml Eppendorf tubes containing water... The Eppendorf tubes were closed 30 min prior to irradiation treatment to establish hypoxia (low oxygen environment) by allowing depletion of oxygen by respiration through the cuticles"。全文没有溶氧电极读数、没有顶空氧分压测量，也没有用氮气置换的阳性对照。摘要写 "submerged in water (low O2 (< 5 %)]"，正文写 "water, which is known to have an O2 level of 8% and lower at temperatures over 25 °C"，讨论又写 "a starting DO (dissolved oxygen) level of ~ 8%"。三处给出三个不同的氧水平，而"缺氧"正是本文的核心自变量。此外，160 只蛹挤在 1.5 mL 管内构成高密度、低氧、高氨的微环境，蛹在其中的存活率与羽化率未报告，处理本身的非辐射损伤无法与氧效应分开。若在辐照后立即统计各处理的存活率与羽化率，氧效应与操作损伤至少可以被部分区分。

### 无法核实（需补充材料）

- 年龄实验的统计单元（重复还是单卵）与混合模型的随机效应结构；
- Table 1 中 SE 恒为 0.00 的成因与原始孵化率小数位；
- F(5,7) = 34218 所对应的方差分析表；
- 年龄实验四个比较之外缺失的那个 P 值；
- 地理来源实验六对比较中未报告的三对；
- 湿/干实验 t 检验的 104 个自由度来源；
- 1.5 mL 管内顶空与溶氧的实测值；
- 各实验批次的水温、湿度与蛹龄实测分布；
- 各处理的亲本蛹数、孵化卵数与未孵化卵的漂白判读一致性；
- 剂量学胶片在湿处理容器内外的实际读数。

DeepSeek
