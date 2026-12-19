# 创伤应激障碍专题导读（*Frontiers in neuroscience*，2023）
证据基础：全文（*Frontiers in neuroscience*，2023；DOI: 10.3389/fnins.2023.1207953，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 六项研究的数字全部是二次转述，来源研究的设计一个字都没有交代

这篇社论的证据身份不是原始研究，它没有自己的样本、分组与检验。问题不在于"没做实验"，而在于它用陈述句把六篇被评述文章的效应量搬了过来，却没有把任何一项的设计要素交给读者。

文章开头就是典型："Overall costs for PTSD account for ~43,000 EUR per individual, which is three times higher than costs for non-exposed controls. Of these costs, 59% are caused by mental disorders, 18% specifically by PTSD (Bothe et al.,)"。这三个数来自一项匿名理赔数据的成本分析，但正文没有说这是哪一国的理赔库、哪一年、人均年成本还是终生成本，也没有说"non-exposed controls"在理赔数据里靠什么识别。若读者要把 43,000 欧元换算成本地口径，上述每一项都缺不可。

被评述文章的样本量大多没有出现。"Wang et al. examined the prevalence of PTSD in college students 1 month after the COVID-19 outbreak"，紧接着给出"13.1% of college students developed PTSD symptoms"——但这一句里没有调查人数、没有抽样方式（校园网络问卷还是分层抽样）、没有量表名称与截断值、没有应答率。13.1% 这个数字在社论里承担了"大学生是脆弱人群"的全部论证重量，而它的分母在文中不存在。

### 合并效应量只报了主结果，异质性与模型选择被略过

"Niu et al. conducted a meta-analysis on 12 observational studies involving 5,515 subjects"，随后给出"TT vs. CC: OR = 1.73, 95% CI = 1.14–2.62, P = 0.01, I2 = 58.9%"。

这四个数字放在一起本身就要求一段说明。I2 接近六成意味着总变异中约六成来自研究间差异而非抽样误差，此时合并估计的适用前提是"各研究在测量同一个效应"，而本文没有交代合并用的是固定效应还是随机效应模型、有没有做异质性来源的亚组或元回归、有没有报告发表偏倚检验。P = 0.01 与置信区间下界 1.14 的组合也说明这个关联不宽裕：任何一次敏感性分析剔除一篇权重较大的研究，方向就可能翻转，而正文没有给出任何敏感性分析。

更关键的是"and other specific subgroups"这一句。亚组结果被一句话带过，没有亚组人数、没有亚组内的 OR、没有交互检验。社论读者最需要知道的恰恰是"这个关联在哪些人群里不成立"，而文中只给了一个正向的方向。

### 卒中人群的患病率区间没有权重口径，170 例的试验没有任何组间数字

关于卒中后 PTSD，正文写"The prevalence of PTSD ranged from 3 to 31%, with a weighted proportion of 16.5% in stroke population (Tang et al.,)"。区间跨度十倍，说明纳入研究在诊断工具、评估时点或抽样框架上差异极大；而"weighted proportion"的权重是什么（样本量倒数、质量评分、还是随机效应方差）没有说，纳入了几项研究也没有说。

紧接着的干预研究问题更直接："Jiang et al. recruited 170 patients with a first-ever stroke during the acute phase. They were randomized into Psycho-therapy group 1 and Control group 1"，两个月随访后把确诊 PTSD 者再次随机分为两组，六个月时"the supportive therapy did have a fine effect in ameliorating symptoms for diagnosed PTSD patients, superior to routine health counseling"。

这里有设计、有时点、有分组，但没有任何一个数字：没有两组的例数、没有量表分的均值与标准差、没有组间差值、没有 P 值与效应量、没有脱落人数。尤其那处随机化发生在"被诊断为 PTSD 者"这个筛选后的小样本里，原始研究多半是欠功效的；社论用"did have a fine effect"这种加强语气替它做了结论。

### 动物实验的三条结论都没有物种、周龄、n 与统计量

后三项研究被压缩成一句话一个结论。"chronic social defeat stress caused oligodendrogenesis impairment in the medial prefrontal cortex (mPFC) and the lateral habenula in adolescent mice"——有品系吗、几只、雄雌、暴露多少天、少突胶质前体细胞的计数方法（BrdU 还是 Olig2 免疫染色）、统计检验是什么，全部没有。

Sarkar et al. 的氟西汀研究稍多一点信息，但也只到"The results showed that the ability to respond to fluoxetine treatment may be linked to the ability to modulate excitation-inhibition balance in the hippocampus"。这是把一项行为-电生理相关研究的结果写成了机制陈述；"linked"在原文里对应的是相关还是分组比较，读者无从判断。

Desnouveaux et al. 的 ECoG 结果则是三个方向的并列："decreased chronic 24h frontal Low θ relative power was associated with resilience, increased frontal Low θ relative power was associated with fear memory, and decreased parietal β2 frequency was associated with the avoidant-anhedonic phenotype"。三条关联指向三种表型，等于对同一批动物做了至少三次表型-频段比较。社论没有说这三条是否来自同一个多变量模型、有没有对频段与导联的多重比较做校正、效应量多大。频段边界（Low θ 是多少赫兹、β2 是多少赫兹）也没有定义。

### 引文体系无法支撑这种密度的数字转述

全文正文出现至少六处"(某 et al.,)"式的作者-年份提示，但文末的参考文献表只有四条题名，没有期刊名、卷期、页码、DOI，也没有年份；六篇被评述文章一篇都没有进入参考文献表，包括被引了两次的 Tang et al. 与被引了一次的 Zhao et al.。

社论的一个基本功能是给读者一条可追溯的入口。现在这条入口断了：读者读到 OR = 1.73，无法知道去哪一篇里核对它用的是哪种遗传模型（等位基因、显性、隐性还是共显性），也无法知道 5,515 人里各基因型的人数。参考文献表里被列出的四条，反而与正文最要紧的六项研究不对应。

### 无法核实（需补充材料）

Bothe et al. 成本分析的国家、年份、成本口径与对照组定义；Wang et al. 的调查人数、抽样方式、量表与截断值、应答率；Niu et al. 合并模型的类型、异质性来源分析、发表偏倚检验与亚组构成；Tang et al. 系统综述纳入的研究数、权重算法与诊断工具；Jiang et al. 两阶段随机的各组例数、量表分、脱落数与效应量；Chen et al. 的品系、性别、动物数、社会挫败方案与少突胶质细胞计数方法；Sarkar et al. 的行为分型标准与兴奋-抑制平衡的测量手段；Desnouveaux et al. 的大鼠数、频段定义、统计模型与多重比较校正方式。以上每一项都决定了正文中的数字能否被独立核对，而社论文本一处也没有提供；这六篇文章本身也不在参考文献表内，因此连"去原文查"这条路径都被切断了。

DeepSeek
