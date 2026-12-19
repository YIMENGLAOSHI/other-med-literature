# 建立中等规模蚊虫设施：白纹伊蚊大规模生产笼的测试（*Parasites & Vectors*，2018）
证据基础：**非全文批判（仅摘要+元数据）**（DOI: 10.1186/s13071-018-2750-7）

## 第三遍：写作、报告规范与可复现性

### 摘要内部的数字精度不统一，三位小数看起来像测量值

面积口径写到 "0.9 cm2/mosquito""0.675 cm2/mosquito""0.54 cm2/mosquito" 三位有效数字，而这三个数其实是 10,800 除以 12,000、16,000、20,000 的商，属计算值而非实测值。把商写成三位小数，读者容易误以为笼内可用面积被测到 0.001 cm² 的精度。与之并列的是 "4,000""12,000""16,000""20,000" 四个整数、"10 million eggs" 这样的约数级整数，以及 "1.8 m2" 与笼体尺寸厘米制混用；同一段里 cm、cm2、m2 三种单位并存，没有统一量纲说明。

### "Big cage A/B" 不是可复现的标识，B 还有两种写法

Cage structures 写作 "Big cage A: 90 × 30 × 30 cm; Big cage B: 90 × 30 × 50 cm or 90 × 50 × 30 cm"。长方体长宽高互换在几何上等价，但读者无法判断这是两种不同摆放方式、两个独立规格，还是排版时把三个维度按不同顺序写了两遍。工艺研究里的笼具应给可采购的型号或图纸编号；摘要连 A 与 B 的实质差别都只能靠尺寸去猜，而后文的 "Big cage A with optimal egg production" 正是整个单元设计的基础。

### 结果段三个分句各自缺主语与量

"Cage structures affected the egg production per cage, but not egg hatch rate" 未说哪两个结构、差多少；"A medium rearing density at 0.675 cm2/mosquito (16,000 mosquitoes) resulted in higher egg production compared to both low and high densities" 未给三档的具体卵量；"Female to male ratios at 3:1 in small cages resulted in higher egg production" 未给基线。三个 "higher" 全部没有参照值，摘要因此不能被当作数据表使用，也无法用于比对其他实验室的产卵量基准。

### 结论段的措辞从"结果"滑向"推荐"，中间没有限定

Conclusions 写 "Our results have indicated that the adult rearing methods and adult maintenance unit are recommended for Ae. albopictus mass rearing in support of the establishment of a medium-sized mosquito factory"。一句之内从 "results have indicated"（证据）跳到 "are recommended"（规范建议），再到 "in support of the establishment"（应用），三层语气叠在同一句，且未出现任何适用条件（温带／热带、实验室／半野外、实验室品系／野外种群）。三项试验的对象是单一物种、单一品系、单一实验室条件，建议句没有把这三点写进去。

### 摘要没有交代试验的时间结构，而这是量产研究的核心变量

产卵量对季节、光周期与温度高度敏感，室内恒温条件下也受批次影响。摘要只说 "were tested""also tested"，没有说三项试验是同时进行还是先后进行、每项持续几周、是否跨批次重复。若不同处理在不同时间完成，批次效应会直接进入"哪个处理更好"的比较。这一点在摘要层面属于结构性空白，因为它决定了任何"最优"结论能否被看作稳定的参数而非某一时段的快照。

### 数据、材料与伦理披露

工艺类论文可复现性的第一环是材料清单，摘要给出的只有笼体尺寸、密度换算与 ATP 浓度三项，缺少蚊种品系名称与饲养代数、幼虫饲料配方与饲喂量、温湿度与光周期设定、血源（何种动物血、是否去纤维蛋白、供食方式）、卵的收集介质与计数工具。伦理与合规方面，大规模蚊虫饲养的核心风险是逃逸与扩散，涉及设施的生物安全等级、通风与双层门设置、以及与当地病媒监测部门的衔接，摘要一字未提。数据可得性（逐笼卵计数原始表）也未说明，读者若想复算方差分析，需先向作者索取。

### 无法核实（需补充材料）

- 三项试验的时间安排、批次与季节；
- 各处理的产卵量原始值与离散度；
- 密度试验所用笼型及其表面积口径；
- ATP 溶液的配制、保存与供食间隔；
- 收卵与孵化率的判定流程（是否逐卵观察、观察时限）；
- 15 笼单元的定义与是否实际运行；
- 蚊种品系、代数与 Wolbachia 状态；
- 逃逸防控与生物安全措施；
- 原始数据与补充材料是否存在。

## 版本与同行评审状态

文本头给出 PMID 29554945，PUBLICATION TYPES 为 "Evaluation Study; Journal Article; Research Support, Non-U.S. Gov't"，说明这是 MEDLINE 收录的期刊评价类研究。本库未记录该刊对本文采用的同行评审类型（单盲、双盲或开放评审）、审稿报告是否公开、以及版本差异（预印本、AOP 或正式版）。摘要不含收稿与接收日期，无法判断其为最终版。因此本文写作与报告层面的判断只能按"已发表版本"对待，摘要中缺失的统计量是否在正文或补充材料中给出，本批判无法核对。

DeepSeek
