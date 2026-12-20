# 卒中高危人群患者权力距离对健康素养与自我管理行为关系的调节作用（BMC Public Health，2026）
证据基础：全文（XML 全文；DOI: 10.1186/s12889-026-28524-5）

## 第三遍：写作、报告规范与可复现性

### STROBE 清单没有提交，缺的恰是横断面研究的关键条目

本文是标准的横断面分析，应逐条对应 STROBE 的 22 个条目。实际缺项集中在：参与者流程图（716→612 的排除路径与理由）、无效问卷的判定标准、缺失数据处理、样本代表性评估（与四家中心服务人口或既有监测数据比较）、偏倚讨论（选择偏倚、信息偏倚、社会赞许性）、以及研究规模与资金作用的说明。已有的部分是：纳入排除标准、变量定义、测量工具来源、统计方法、伦理与知情同意。STROBE 的意义不在于形式，而在于它迫使作者回答"这 612 人代表谁"，而本文恰恰没有回答。

### 表 1 有四处数据错误

其一，职业各分类合计为 595（1+124+165+169+125+11），与 N=612 相差 17 例，说明有缺失或漏列类别。其二，医保类型一栏写作"Full public expense and full public expense 120（19.6）"，同一标签重复两次，应分别为"公费"与"医保"之类的不同类别。其三，婚姻状况写作"Divorced, Widowed, misses 43（7.0）"，把缺失（misses）并入类别，使读者无法判断 43 例中有多少是离婚、丧偶、多少是缺失。其四，教育程度写作"undergraduate college 61（10）"，小数位与其余各格（一位小数）不一致；"Secondary school 528（86.3）"把初中与高中合并，与"Junior school or below 21（3.4）"的划分口径不同。这些错误不影响主分析，但表 1 是读者判断样本构成的唯一入口，错误会直接传导到对"社区人群"代表性的判断。

### 图 4 的图注与分析对象错位

图 4 的图注写"ULCI = upper confidence interval, LLCI = lower confidence interval; effect = the impact of power distance on self-management behavior. Horizontal lines represent the zero value of unstandardized effects, while vertical lines represent the transition values of moderating variables"。JN 图的标准画法是：横轴为调节变量（权力距离），纵轴为自变量（健康素养）对因变量的条件效应。也就是说，纵轴是"健康素养的效应"，不是"权力距离的效应"。图注把两者对调，读者会以为图中曲线表示权力距离对自我管理的影响随健康素养变化，这恰好与全文的因果叙述方向相反。

### 引文与句子的完整性

讨论第一段写"This result is consistent with the findings of Chinese scholars such as [40]。"——引用编号后没有作者名，句子在"such as"处悬空。这类未完成的引文通常来自投稿前的批量替换（把作者名删掉只留编号），但留在正文里会让读者怀疑文献核对的程度。同段还有"A total of 612 participants are employed in four different community hospitals in this study"，participants 并非"受雇于"医院，应为"recruited from"。全文另有大量短句与口语化表达，例如"These problems will finally increase the occurrence risk of stroke"，与 BMC 系列期刊的书面语要求有距离。

### 数据可得性与可复算性

数据声明只有一句"available on request from the corresponding author"，没有说明审批流程、去标识化程度、是否提供分析代码。本文的核心结果依赖 PROCESS Model 1 与 JN 法的具体实现（包括均值中心化的对象、JN 区间的计算方法、条件效应的取值点），这些都可以在不泄露个体信息的前提下公开（例如公开 PROCESS 语法与输出摘要）。缺少这些，读者无法核对 [2.2, 3.7] 这个区间是如何由数据算出的，而它正是摘要的核心数字。

### 伦理、知情与激励

伦理批号 2024YS-127（上海东方医院，属同济大学），书面知情同意，匿名与保密，退出权，均具备；横断面调查未注册，符合规范；参与者无干预、无生物样本，风险低。可以补强的是：问卷调查由社区护士初筛并现场协助填写，"on-site assistance"的程度（是否代读、是否代填）会影响社会赞许性偏倚，应说明协助的边界；线上与线下两种发放方式的比例未报告，而两种方式在隐私感与作答环境上差异明显。

### 利益冲突与资助

声明"no competing interests"；资助两项（上海东方医院天使计划与青年护士成长计划 DFTS-2225；浦东公利医院"三导航"人才培养项目 2026 GLSHLH 02）。与同团队的量表编制论文相比，本文没有写"资助方在研究设计、数据收集、分析、写作或发表决定中无角色"这一句。考虑到研究主题涉及"患者权力距离"与"医患关系"，而作者团队本身是护理管理者，利益冲突声明中说明"研究者与被研究者不存在照护或管理关系"会比一句"无利益冲突"更有信息量；文中仅写"researchers had no clinical involvement"是在另一篇论文里，本文没有类似说明。

### 摘要与正文的数字口径不一致

摘要把三个均分写作 2.15±0.40、2.24±0.39、3.34±0.23，与正文一致；但把交互项的 p 值写作 0.188、正文表 5 写作 0.1875，把 B 值写作 −0.065、正文写作 −0.0653，属四舍五入不统一。这类差异本身无害，但在同一摘要里把"效应显著"与"主效应不显著"并列陈述时，读者对数字精度的信任会被削弱。更重要的是，摘要没有给出交互项 B 的置信区间（−0.9583 至 −0.6006）与 ΔR²（0.052），而这两项才是判断"调节有多大"的关键；只给"显著削弱"的定性表述，读者无法估计效应规模。

### 作者贡献与并列第一作者

文末注明"Yinyu Wang and Yanfen Gu contributed equally to this work and should be considered co-first authors"，作者贡献中王银玉负责概念化、正式分析与初稿，顾艳芬负责方法学、正式分析与调查，于海平负责概念化、审阅与监督。这一分工是清楚的。需要说明而没说的是：本研究与同团队另一篇量表编制论文（学龄前哮喘照护者居家管理信心量表）共用同一项资助编号（DFTS-2225）与同一名通讯作者，两篇在方法学（网络式问卷、PROCESS/心理测量学分析）上有明显交集；这本身不构成问题，但若两篇使用了同一批社区或门诊人群，应在数据重叠声明中说明。

### 版本与同行评审状态

所据文本为 BMC Public Health 2026 年在线全文，含 DOI、表 1–5、图 1–4、作者贡献、资助、伦理与利益冲突各节，末尾有 Springer Nature 标准"Publisher's Note"，形式上为定稿版。正文未附同行评审报告，无审稿人名单，无预印本记录，无勘误或更正说明，接收与在线发表日期未标注；致谢中提到"anonymous reviewers, associate editors, and editors for their thoughtful reviews"，说明经过外审，但报告内容不可查。因此"是否定稿版"可答为"是"，"评审记录是否可查"只能答为"不可查，仅能从致谢推断"。

DeepSeek
