# 大气一氧化碳与精神及行为障碍住院量的关系：石家庄纵向研究（*Frontiers in Psychology*，2025）
证据基础：全文（*Frontiers in Psychology*，2025；DOI: 10.3389/fpsyg.2025.1573556，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 结局是 F01–F99 一整段，与暴露共享同一个致病机制

正文中（未标小节名）写「The disorders were defined according to the International Classification of Diseases (10th edition, ICD-10) with the code F01-F99」。这一段码位覆盖器质性精神障碍、物质使用所致障碍、精神分裂症、心境障碍、神经症性障碍与人格障碍，病因、病程、就诊路径完全不同，对同一句「CO 每升高 10 μg/m3」给出同一个系数在临床上是不可解释的：痴呆患者与酒精依赖患者的入院诱因不会相同。更严重的是 F01–F09 这一段本身就包含一氧化碳中毒后的器质性精神障碍。当某日环境 CO 浓度骤升，急性 CO 中毒病例增加，这些病例的出院编码恰好落在 F06/F07；也就是说，暴露与结局在个体层面共享同一条通路，时间序列上的正相关有一部分是「CO 中毒导致 CO 相关诊断」的同义反复，而不是「低浓度环境暴露加重了精神疾病」。这不是可以用协变量调整掉的混杂，而是结局定义层面的循环。作者在讨论里只说「data on more specific subtypes of mental disorders were not available」，把它当作分析粒度问题，没有意识到它威胁的是因果方向。

### 3,000 ppm 与 45.4 μg/m3 之间没有可外推的桥

研究的暴露是七个固定站点的日均浓度，中位数 45.4 μg/m3；动物实验的暴露是「a 3,000 ppm CO environment for 40 min」。这两个数字不在同一个物理量纲上，也不在同一个生理区间上：前者是城市大气背景暴露，后者是急性中毒级吸入，其直接后果是碳氧血红蛋白饱和、组织缺氧与神经损伤。作者自己在讨论里承认「the CO exposure levels and conditions in the mouse model were highly controlled and may not reflect real-world human exposure」，但摘要仍把两者写成一条线——「elevated MAPK3 expression was found in the blood samples of depressed patients, and treatment with the MAPK inhibitor PD98059 alleviated CO-induced depression in a mouse model」。真实情况是：人群部分证明的是「抑郁患者血 MAPK3 mRNA 偏高」，动物部分证明的是「急性 CO 中毒后给 MEK 抑制剂，行为学指标有所回升」。没有任何一项数据把「环境浓度 CO 暴露」与「MAPK3 变化」连起来，机制链条的两端各自成立，中间是空的。

### 行为学结论被运动能力下降吞掉了

开野实验里 CO 组的总路程从对照的 1964.84 cm 降到 722.64 cm，降幅约六成；运动时间从 286.82 秒降到 228.55 秒。在这样的运动水平上，进入中央区的次数（12.8 次降到 7.8 次）、Y 迷宫的自发交替率都失去了作为「焦虑」或「空间记忆」指标的效力——一只几乎不动或运动明显受限的小鼠，进入中央区次数必然减少，交替率也必然被压低。糖水偏好从 77.66% 降到 54.20% 同样可能反映中毒后的摄食与嗅觉改变、而非快感缺失。文中没有任何一项独立于运动的测量（如旷场中的不动时间已被证明是派生量、而非独立测量），也没有报告体重、摄食量、碳氧血红蛋白或神经病理，因此「CO 诱导抑郁模型」这一命名本身缺少表型学支撑。用这样的模型去论证「PD98059 缓解 CO 所致抑郁」，其效应可能只是「缓解中毒」。

### 蛋白印迹没有测磷酸化，却说通路被激活

正文中（未标小节名）称「PD98059 is a selective potent inhibitor to MAPK3」，结果段报告「CO exposure significantly increased the expression level of MAPK3」，PD98059 处理后「the expression level of MAPK3 was significantly lower than that in the CO-exposed group」。这里有两处错位。其一，PD98059 作用于 MAPK3 的上游激酶，并不直接抑制 MAPK3 蛋白的表达；一个上游抑制剂让总蛋白量下降，需要用降解或转录反馈来解释，文中没有。其二，判断「通路激活」必须测磷酸化水平，而全文只报告了总 MAPK3 与 BDNF 的条带强度。总蛋白升高不等于激酶活性升高，没有 p-MAPK3/p-ERK 的定量，「MAPK3 signaling pathway 被激活」这一核心机制主张在测量层面没有落地。

### 单中心住院序列的选择偏倚与暴露错分

结局来自一家医院七年间的住院记录，作者用「There is strong patient adhesion in Shijiazhuang and the surrounding areas」一句为 catchment 辩护，但没有任何数据说明该院占全市精神科住院的比例、也没有说明七年间床位与收治政策是否变化。住院例数受床位、医保、节假日与分级诊疗影响，这些因素与 CO 浓度同期变化时就会进入估计。暴露侧是七个固定站点的日均值，个体真实暴露取决于通勤、室内外活动与炉灶使用，属于典型的群组水平暴露赋值；这类错分通常使估计偏向无效线，但它与「结局同期受气象与季节性就诊行为驱动」叠加后，偏倚方向不再可预测。此外，全文以「住院例数」为因变量，方法段却出现「hospitalization days」的表述，入院次数与住院日是两个不同的量，二者对暴露的响应并不相同。

### 结论语言越过了单城市单医院生态学关联的边界

摘要写「This study provides compelling evidence for a significant association」，讨论写「highlighting the urgent need to control CO emission」。compelling 与 urgent 两个词对应的证据是：一个城市、一家医院、七年、一个剂量单位的估计，其置信区间包含无效线，五个双污染物模型里四个不显著。政策建议若要成立，至少需要多城市重复、暴露-反应曲线的稳定性检验、以及对入院例数变化是否来自真实发病而非就诊行为的排除。作者在讨论末段确实列出了固定站点测量、亚型不可得、需在其他城市验证三条局限，这三条是准确的；但它们与摘要的 compelling 相互抵消，最终留给读者的是被摘要放大的印象。

### 无法核实（需补充材料）

重复入院者的个体识别与去重；该院占石家庄精神科住院总量的比例；住院例数与住院日的区分；F01–F09 中 CO 中毒相关诊断的例数与占比；七年间床位与收治政策变化；个体层面是否有吸烟、职业暴露或室内燃气使用信息；抑郁患者与健康对照的人数、年龄性别构成、用药与吸烟状态；小鼠的碳氧血红蛋白、体重与摄食量、是否出现惊厥；p-MAPK3 的检测结果——正文均未提供，本批判无法核实。

DeepSeek
