# 建立中等规模蚊虫设施：白纹伊蚊大规模生产笼的测试（*Parasites & Vectors*，2018）
证据基础：**非全文批判（仅摘要+元数据）**（DOI: 10.1186/s13071-018-2750-7）

## 第一遍：研究方法与统计

### 三个雌雄比里的"优胜"来自雌虫数量的算术，而不是生殖效率

摘要限定 "Three different sex ratios of females to males with a total number of 4,000 mosquitoes were tested"，结果写 3:1 组 "resulted in higher egg production but did not affect insemination rate, female fecundity and egg hatch rate"。在总数固定为 4,000 的设计里，3:1 意味着约 3,000 只雌虫，而 1:1 只有 2,000 只。每笼总卵量与雌虫数近似成正比，因此"总卵量更高"是配比设计的直接算术后果；摘要同时报告单雌繁殖力（female fecundity）无差异，等于自己确认了这一点。以"每笼总卵量"为依据推荐 3:1，实际推荐的是"每个笼里多放雌虫"，这对以释放不育雄虫为目标的 SIT/IIT 并不能直接迁移。

### 只报了一个比值，另两个比较臂从未写出

摘要说测了"三种"雌雄比，却只给出 3:1 一个数值。另外两个是 1:1 与 2:1，还是 5:1 与 10:1，读者无从知道，于是"higher"这一比较级失去基座。同一句里的 4,000 是"每笼总数"还是"每组总数"、每组重复几个笼，也没有交代。摘要受字数限制可以删细节，但本文的核心结论恰恰是"哪个比值最好"，比较臂缺失使这个结论无法被独立评估，也无法被其他实验室按同一设计复做。

### 三档密度的换算隐含一个未声明的分母

12,000×0.9、16,000×0.675、20,000×0.54 三组乘积都等于 10,800 cm²，说明"每只蚊虫占有面积"是以同一个 10,800 cm² 的笼内表面积为分母折算出来的。摘要只写 "0.675 cm2/mosquito" 这样的单位，未说明分母是笼壁总面积、底面积，还是按容积折算的等效值，也未说明这三档是在哪一种笼（小笼 30×30×30 cm，还是 Big cage A/B）中完成。读者要复算 16,000 只为什么对应 0.675，必须自己反推出这个 10,800。对一份以"标准操作流程"为目标的工艺研究，关键参数的口径缺失影响的不只是可读性。

### 摘要没有给出任何 n、离散度、检验方法或 P 值

四个比较——三种雌雄比、血餐加与不加 ATP、两种笼结构、三档密度——全部以 "higher""improved""affected""resulted in" 陈述，没有一处给出重复笼数、均值与标准差、所用检验（方差分析还是非参数）与 P 值。产卵量是计数型数据，方差随均值增大，若未说明是否做过变换或使用何种模型，"中密度最优"这一条就无法与笼间随机变异区分。摘要的篇幅可以解释删去部分统计量，但不能解释四个比较全部零统计量；而在工艺类研究中，"差多少"往往比"是否显著"更重要，因为决策取决于单位空间的产出增量。

### ATP 只给了一个浓度，对照设置没有交代

"Blood meals with adenosine triphosphate (ATP, 0.05 g/ml)" 是唯一剂量。摘要没有说明对照血餐是否加入等量溶剂、是否配平渗透压与 pH、ATP 是每次血餐新鲜配制还是一次配制反复使用。ATP 在水溶液中水解较快，其促食效果与"配制到供食"的间隔直接相关；这一条不写，他人按 0.05 g/ml 复现很可能得到不同的吸血率。结果句 "improved the blood-feeding frequency and thus increased the overall egg production per cage" 中的 "thus" 是一个中介推理，而血餐频次的具体数值并未出现在摘要中。

### 一千万粒是设计产能，不是实测产量

Methods 写 "An adult rearing unit holding 15 of Big cage A with optimal egg production was designed to produce 10 million eggs per rearing cycle in a 1.8 m2 space"，Results 写 "has been developed with the capacity of producing 10 million eggs within 15 days"。前一句是设计目标（designed to produce），后一句变成已具备的能力（has been developed with the capacity）；同时"per rearing cycle"与"within 15 days"是否为同一周期也未统一。摘要没有给出单雌产卵数，读者无法用摘要内部的数字复算 10⁷ 是否成立，也无法判断这一数字来自 15 笼并行生产的一次实测，还是来自单笼数据的乘法外推。

### 无法核实（需补充材料）

- 三种雌雄比的确切数值与每组重复笼数；
- 雌雄比试验所用笼型与总虫数口径（每笼 4,000 还是每组 4,000）；
- 各处理的均值、标准差、检验方法与 P 值；
- 血餐次数、间隔、血源种类与 ATP 对照组设置；
- 饲养条件（温度、相对湿度、光周期、幼虫饲料与幼虫密度）；
- 卵的收集方式、计数方法与孵化率测定的样本量；
- 15 笼单元的实际收卵记录，以及"15 天"这一周期的定义；
- 雄蚊交配竞争力、飞行能力、寿命等 SIT 关键指标；
- 蚊种品系来源、饲养代数与 Wolbachia 感染状态；
- 成本、人力与逃逸防控措施。

DeepSeek
