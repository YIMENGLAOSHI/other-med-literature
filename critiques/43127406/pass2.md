# 卒中高危人群患者权力距离对健康素养与自我管理行为关系的调节作用（BMC Public Health，2026）
证据基础：全文（XML 全文；DOI: 10.1186/s12889-026-28524-5）

## 第二遍：证据链与结论边界

### 横断面数据能说的只有"同时点的相关结构"

设计是单时点问卷：健康素养、权力距离、自我管理行为在同一份问卷中同时测量。这种设计能给出的是三个构念在同一时点的相关模式，不能区分"素养→行为"与"行为→素养"，也不能排除第三个变量同时驱动两者。作者在方法一节写了"a cross-sectional design can only reveal correlational relationships"，这句话是对的；但结果与讨论通篇使用"predictor""effect""influence""moderating effect"等因果语汇，摘要更进一步写"health literacy positively influences self-management behaviors"。在同一篇文章里，方法承认相关、结论使用因果，读者只会记住后者。

### 主效应的零结果是解释出来的，不是检验出来的

权力距离的主效应 B=−0.0653（p=0.1875），作者的解释是"这与预设理论框架高度一致，因为权力距离被设计为调节变量而非直接预测变量"。问题在于：一个变量是否具有主效应，是数据属性，不是设计属性。把它预先设定为调节变量，并不免除"它可能与结局相关"这一可能；用"我们本来就没打算让它有主效应"来解释不显著，属于用假设为结果辩护。文中还引"大量既往研究证明个体层面权力距离很少对健康行为有直接主效应"，但未给出任何一项具体研究的效应量或置信区间，读者无法判断这个"共识"有多强。

### 调节的方向被单向叙述，而 JN 结果在两端都不显著

交互项 B=−0.7794（95% CI −0.9583 至 −0.6006），ΔR²=0.052，说明权力距离越高，健康素养对自我管理行为的正向斜率越小。这一步是清楚的。问题出在 JN 的解读：显著区间为 [2.2, 3.7]，区间外不显著。作者把这个结果写成"facilitating effect gradually diminished with the elevation of power distance level"，即只讲高端衰减，不讲低端同样不显著。若按作者的假设（低权力距离应使转化更强），低端应当是最显著的一段，而实际结果恰恰相反。这一侧的不显著有两种可能：样本中低端观测太少（PPD 标准差仅 0.23，2.2 距均值约 5 个标准差），或是斜率在低端确实变平。作者既没有报告每个取值点上的观测数分布，也没有讨论第二种可能，只把结果修剪成符合假设的形状。

### 摘要的三句话里有两句越界

摘要写"Patient power distance showed a non-significant direct effect on self-management behaviors (B=−0.065, p=0.188), but significantly weakened the positive association between health literacy and self-management behaviors. Johnson-Neyman analysis indicated that the positive effect of health literacy was statistically significant only when power distance scores ranged from 2.2 to 3.7, and turned non-significant outside this range."第二句在统计上成立，但读者无法从中知道：区间外几乎无观测、区间下界远离数据、以及"区间外不显著"并不意味着"效应为零"。第三句的结论段写"Interventions for stroke high-risk populations should prioritize health literacy improvement... medical staff need to adjust doctor-patient power cognition... These strategies can strengthen the facilitating effect of health literacy on self-management and ultimately improve population health outcomes"。从"一个交互项显著"到"调整权力认知可增强转化并改善人群健康结局"，中间没有任何干预试验、没有任何纵向数据，属于把相关结构直接翻译成干预处方。

### 有交互项时，主效应的解释需要重新交代

模型经过均值中心化，因此健康素养的系数 0.4696 是"在权力距离取均值时的条件效应"，而不是"控制权力距离后的平均效应"。作者在结果与讨论中把它当作"健康素养的正向作用"（B=0.470，p<0.001）直接陈述，没有说明这是条件效应，也没有给出权力距离取均值±1 个标准差时健康素养效应的具体数值与置信区间。这让读者无法判断：在所观察到的权力距离范围内，健康素养的效应究竟从多少变到多少。交互项显著时，平均主效应本身就不是一个有明确含义的量，报告它而不报告条件效应，等于把一个依赖取值点的斜率当成常数。

### 与同类命题的匹配：跨文化证据被当作机制证据

讨论用"美国白种人偏好自主决策、墨西哥裔高健康素养者更偏好家长式决策"来解释中国样本的调节方向。这是把跨国文化比较的偏好研究当作个体层面机制的证明。文化层面的权力距离与个体层面的患者权力距离不是同一构念，前者是国别均值，后者是个体认知；用前者解释后者在方向上可能对，但在证据上不成立。作者自己在理论部分引了 Foucault 的微观权力，强调同一文化内部也存在权力协商与微抵抗，那么就更不该用国别文化均值来解释个体差异。

### 讨论中的大段解释都没有对应变量

讨论用四段解释"为什么这一人群健康素养低、自我管理差"：个体层面的知识不足、心理层面的错误疾病观与低自我效能、医疗服务层面的门诊时间短与团队协作缺失、社会经济层面的经济压力与传统健康信念。这四层解释涉及自我效能、疾病感知、医疗服务可及性、经济负担、健康信念等变量，本文一个都没有测量。它们作为背景讨论可以，但被写成"Multiple factors together lead to low health literacy and poor self-management"这样的确定性判断，读者会误以为这些机制在本研究中被验证。文中唯一有数据支撑的是"94.1% 的参与者年龄超过 40 岁"与三个人群均分，其余均为文献拼接。

### 证据层级与可推广范围

把本文放到证据谱系：四家社区中心的横断面自评问卷，612 例，卒中高危但无卒中/TIA 史的中老年居民，以城市医保为主，平均健康素养 2.15/5（偏低）。这样的样本能支持"在该人群中，健康素养与自我管理行为正相关，且这一相关随权力距离升高而减弱"这一描述性命题。它不能支持"改变权力距离可以改善自我管理"，也不能支持"应在全国范围调整健康素养宣教策略"。文章在"公共卫生实践启示"一节写到"National health literacy initiatives should go beyond basic knowledge popularization and prioritize patient empowerment"，这一建议的方向可以讨论，但它是从一项城市四中心样本推出的，且没有成本、可行性或效果证据。

DeepSeek
