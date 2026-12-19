# 尸检确诊个体的胸主动脉夹层特征：一项尸检研究（*Frontiers in cardiovascular medicine*，2022）
证据基础：全文（*Frontiers in cardiovascular medicine*，2022；DOI: 10.3389/fcvm.2022.973530，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 配对设计做完了，统计却按独立样本算

`Methods` 写对照组是"each decedent from the TAD group was sex- and age-matched (same sex, with an age difference of no more than 3 years, with a death time difference of no more than 2 years) with three separate cases"，1:3 配对，共 600 例。设计阶段下了三道匹配条件（同性别、年龄差不超过 3 岁、死亡时间差不超过 2 年），但同一节接着写"Continuous variables were presented as mean ± SEM or median (interquartile range) and analyzed using the unpaired Student's t-test or Mann–Whitney U-test"。三条件匹配，零配对分析。

后果不是"稍微保守一点"。死亡时间匹配原本是为了控制自溶与固定时长——心脏重量与瓣环周长都随死后间隔与固定程度漂移，这个混杂一旦在分析阶段被丢掉，残差里就混进了 PMI 差异。Table 4 的"heart weight 450 (400, 500) vs 360 (300, 410) g"与"TLV 1.4 (1.2, 1.5) vs 1.2 (1.1, 1.4) cm"，以及 Table 5 全部十行 P 值，都建立在这个口径上。全文没有一个多变量模型，没有任何一处对年龄、性别、心重、高血压做调整——而心重本身既是结局变量，又与年龄和高血压强相关。

### 高血压患病率的分母只剩 58 例

摘要写"less accompanied hypertension (<50%)"，`Results` 写"only 55.17% (32 in 58 available cases) of TAD deceased had a history of hypertension"。两处已经互相打架：55.17% 大于 50%。但真正的问题在分母。Table 6 的两条脚注分别是"Only 58 cases with available record of hypertension."与"Only 119 cases with available records of blood pressure."。200 例里，有高血压病史记录的 58 例（29%），有血压记录的 119 例（59.5%）。

也就是说，"低高血压患病率"这一与"早发"并列的核心结论，其信息基础只覆盖不到三分之一的样本。剩下 142 例不是"没有高血压"，是"记录里查不到"。而缺失不是随机的：能留下病史的人，必然到过医院；本文自己写三十余人"have not been able to get to the hospital"，这批人在解剖记录里几乎不可能带一份既往史。于是"高血压患病率低"与"就诊率低"是同一个事实的两种说法，被作者拆成病因学结论与人口学结论各写了一遍。

### 中心论断"误诊率高"没有任何检验

Table 2 给出 18 例"suspected TAD"，按首发症状分层：胸/背痛 9/40（22.5%）、腹痛 7/59（11.86%）、无痛 2/42（4.76%）、头痛 0/9、腰痛 0/18。正文据此下结论："Painless TAD deceased showed a lower TAD suspected diagnosis ratio [4.76 vs. 12.70%]"。

但 Table 2 里唯一的 P 值是 IHD 那一列，两个脚注分别写"p-value of intervals between painful deceased and painless deceased."与"p-value of intervals within painful deceased."——全部针对住院到死亡的时间，没有任何一个 P 值针对"suspected TAD"的构成比。八个症状层、每格 0 到 9 例，χ² 也做不出来。摘要说"A higher proportion of abdominal pain and the painless symptom was associated with a higher risk of misdiagnosis"，这句话在统计上是空的，只有四个点估计。全文最需要检验的地方，恰好没有检验。

### 35 岁切点没有来历，组间差异用"更显著"代替交互检验

`Results` 写"Compared with the older TAD deceased [>35 years old, 157 decedents, 47 (41, 52) years old]"，全文没有一句交代 35 岁从何而来，也没说为什么不用连续年龄或四分位。43 例对 157 例，切点挪动五岁，Table 5 左半部分的每一格都会变。

更硬的问题在结论句："the differences in heart weight, CMA, and CAA between younger TAD and their control counterparts were more significant than those between older TAD and their control counterparts [heart weight: 90 vs. 70 g, CMA: 0.7 vs 0 cm, and CAA: 1.3 vs 0.5 cm (Table 5)]"。用两组 P 值的大小来论证"效应随年龄增强"，方法上不成立：要说明效应量异质，必须做年龄×组的交互项，或者至少给出两组差值的置信区间与差值之比。现在括号里只有四个裸差值，没有区间。

而 Table 5 的老年列给出了相反的读法：CMA 老年组 P=0.332，CPA 老年组 P=0.2147。这两格不是"改变较轻"，是"在 471 例对照的样本量下仍未测出差异"。把"没测出"写成"更显著"，方向性结论就悬空了。

### 同一张表里年龄的离散度换了两种定义

Table 1 表头写"Age (Mean ± SD)"，数值是总计 43.80 ± 0.75、男性 43.75 ± 0.82、女性 44.11 ± 10.67。男性 165 例、年龄跨度 19 到 73 岁，标准差不可能等于 0.82：0.82×√165≈10.5，可见该格填的是标准误。女性格的 10.67 才是标准差（10.67/√35≈1.80）。`Methods` 写"The mean ± SEM"，支持前者。

于是在 P=0.8539 这个"男女死亡年龄无差异"的检验里，一侧是标准误、一侧是标准差，两组离散度口径不同，t 统计量无从复算。同一份 Table 5 也把两种汇总方式并排放在一列："Height (cm) 172.57 ± 1.37"与"Height (cm) 168 (161, 172)"。读者无法判断任一指标按哪种方式汇总，任何一格都不可复算。

### 对照组的病因构成从头到尾没有交代

600 例对照由"sex- and age-matched"的三倍抽样得到，排除的只有"aorta-related disease (intramural hematoma, penetrating aortic ulcer, aortic pseudoaneurysm, thoracic aortic aneurysms, abdominal aortic aneurysm/dissection, and aortic tumors)"。除此之外，这 600 人死于什么，正文与表注一字未提。

这不是格式瑕疵。Table 4 的核心比较是心脏重量与左室壁厚度，而这两项对死因高度敏感：急性心肌梗死致死者的心脏普遍重于意外死亡者，火场死亡者的心肌可有热损伤，慢性病死亡者的心肌可有纤维化。用一个病因不明、只知道"主动脉没问题"的参照组，去论证"TAD 者的心脏更重"，差值的成分无法拆解。作者在 `Discussion` 把它读成"younger decedents showed more pronounced left heart changes"，而这一句的全部证据就是那 90 g 与 70 g。

### 季节性结论建立在 21 例女性上，且比例与总数对不上

正文写"60% (21 decedents) of female TAD died during the warm period, compared with only 38.32% (64 decedents, P = 0.0211) of the total male TAD deaths during the same period"。21+64=85，与暖季总数一致；但 64/165=38.79%，不是 38.32%；38.32% 对应的分母是 167，而 Table 1 明确写男性 165 例。这一处要么分子要么分母有误，从文本无法判定。

方法上，暖季（5 至 10 月）与冷季（11 至 4 月）纯按日历月划分，广州 20 年的气温、湿度、气压数据一概没有引入；死亡时间的月分布随年份的变化也没有考察。一个 2×2 表、35 例女性、21 个事件，还要同时报告"女性在暖季更多"与"暖季总体更少"两层结论，没有任何多重比较控制。

### 无法核实（需补充材料）

同期该中心全部尸检例数与 TAD 的占比（即"5.2% of SCD victims"之外的分母）；四条排除标准各自排除了多少例、多少份报告因"without a complete autopsy"被剔除；600 例对照的完整病因构成与年龄性别分布；高血压病史的采集方式（病历回顾、家属访谈还是毒化随附材料）；血压记录的测量时点；IHD 的起算点究竟是"到急诊室"还是"办理入院"；组织学 MEMA 的可评例数与分级标准；Table 6 中脾小动脉玻璃样变、肾小动脉硬化的判读一致性；心脏重量与六个瓣环周长的测量方法、固定时长与测量者。以上是复算 Table 1 至 Table 6 任一 P 值所必需，正文与可见表注中均无。

DeepSeek
