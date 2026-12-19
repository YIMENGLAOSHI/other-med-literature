# 白花丹醌在体外与体内抑制视网膜色素上皮细胞的上皮-间质转化（*Medical Science Monitor*，2018）
证据基础：全文（*Medical Science Monitor*，2018；DOI: 10.12659/MSM.906265，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要与正文的观察时点不一致，同一组数据出现两套日程

摘要在 `## Abstract` 的 `## Material/Methods` 段写「The presence of PVR was determined by indirect ophthalmoscopy on days 1, 7, 14, and 21 after injection」。正文 `## Efficacy study` 写「The retinal status was monitored using indirect ophthalmoscopes ... on 3, 7, 14, and 21 days after injection」，`## Results` 的对应句是「The PVR grades of treated group were markedly lower than those of control group on days 3, 7, 14, and 21 after injection of RPE cells (p =0.043, 0.009, 0.023, 0.035 respectively)」。两套日程只差第一个时点：摘要说第 1 天，方法与结果说第 3 天。

这不只是抄写错误。第 1 天与第 3 天在 PVR 模型里意义不同：第 1 天膜尚未形成，检眼镜下看到的主要是气体与炎性反应；第 3 天才可能开始分级。更重要的是，摘要给出的是「第 1 天就已有差异」的印象，而结果里的第一个 P 值（0.043）对应第 3 天。读者若只读摘要，会高估药物起效的速度。这类摘要与正文的错位在本文不是孤例，见下一节。

### 浓度梯度在两处被写成不同的数列，其中一处丢了一位数

`## Abstract` 与 `## Scratch wound assay`、`## Transwell chamber assays`、`## Cell contraction assay` 一律写「0, 5, 15, and 25 μM」。但 `## Western blot` 写「Rabbit RPE cells were incubated with various concentrations of PLB (0, 5, 1, and 25 μM) for 24 hours」。同一篇文章里，蛋白实验的中间剂量从 15 变成了 1。结果段与 Figure 4 的图注都按「0, 5, 15, and 25 μM」描述，因此「1」几乎肯定是漏字，但它出现在方法学最关键的一句里，而方法学是复现的唯一依据。

同一段还有若干可复现性上的粗疏：「the density was measured by Image ImageJ analytical software」重复了 Image 一词；分子量标记只写「11–245 kDa」而未说明是哪一家的 ladder 与哪几个条带；抗体给了货号（ab38929、ab92536、ab124964、ab96587）却没有一个稀释比，二抗给了「1 hour at room temperature」却没有浓度。这些单看都是小事，合起来意味着另一位研究者无法按方法段把 Figure 4 重做一遍。

### 「p =0.000」出现十余次，且与「p <0.05」的表述在同一段混用

`## Statistical analysis` 只写「A value of p <0.05 was considered as statistically significant in each experiment」，而结果段把大量比较写成「(p =0.005, 0.000, 0.000 respectively)」「(each p =0.000)」「(p =0.033, 0.000, 0.000)」「(p =0.027, 0.004, 0.324)」。统计软件不会输出 0.000，只会输出小于其显示精度的值；规范写法是 p <0.001。同一段里还混用了大写 P 与小写 p（「(P =0.450, 0.001, 0.000)」），而 `## PLB modulated expression of EMT-related proteins and MMPs in RPE cells` 在一句话内先写 p 后写 P。

更实质的问题是这些值没有对应到具体检验。结果段把三个数字并列在一个括号里，读者需要自己推断它们分别属于 5、15、25 μM 三个组对对照的比较；文中既没有给出 F 值、自由度，也没有给出 Tukey 校正后的调整 P 与未调整 P 的区别。当同一图内有五个子图、每个子图三个比较时，多重比较的处理方式直接决定哪些星号成立。

### 小节标题重复使用，交叉引用体系失效

`## Material and Methods` 下有 `## Toxicity study` 与 `## Efficacy study` 两个三级标题，`## Results` 下又各出现一次同名标题。这种安排在阅读时容易接受，但在引用时无法定位：「见 Toxicity study 一节」既可以指方法也可以指结果。同类问题还有 `## In vitro study` / `## In vitro studies`、`## In vivo study` / `## In vivo studies` 的单复数混用，以及 `## PLB inhibited migration and invasion of rabbit RPE cells` 这个结果小标题把「迁移」与「侵袭」并列，而该小节的实验只做了划痕与裸膜 Transwell 两项（如第一遍所述，未见基质胶包被）。

图注的自明性也不齐。Figure 1 与 Figure 2 的图注给了「* p <0.05 by one-way ANOVA, n=3」，但正文列出的相对迁移率只有三个值（0.74±0.09、0.39±0.08、0.08±0.04），对应 5、15、25 μM，对照组的 1.00 未写出，读者无法确认「relative」是相对谁归一。Figure 3 的图注只有「Plumbagin suppressed contractile ability of retinal pigment epithelial cells; * p <0.05 by one-way ANOVA, n=3」一句，没有说明纵轴是面积百分比、也没有说明初始面积如何测定。Figure 6 的图注完全没有 n、没有误差棒定义、没有检验方法。Figure 5B 只展示了 50 μM 组的一张 H&E（「magnification 400×」），25 μM 组与对照组的组织学没有配图。

### 报告规范未声明，伦理与数据可得性信息缺失

全文没有出现 ARRIVE 指南的字样，也没有任何清单式的报告要素。具体缺失包括：动物伦理批号与批准机构（`## Animals` 只写「abided by the Association for Research in Vision and Ophthalmology (ARVO) Statement ... and the NIH Principles of Laboratory Animal Care (revised 1985)」，遵守声明不等于获得批准）；动物的来源、适应期（只在疗效实验提到「acclimated for one week」）、饲养条件、麻醉深度监测；随机化方法与分组隐藏；人道终点与提前处死标准（疗效实验有一例死于麻醉过量，未说明是否计入分析）；样本量依据。

细胞实验一侧同样缺项：RPE 细胞的来源兔只数、代次、鉴定方式（角蛋白、RPE65 或 ZO-1 染色）、支原体检测；血清批号；PLB 的纯度与配制后保存条件（只写「stocked at 100 mM」）。数据可得性声明完全没有，既没有说原始数据是否可索取，也没有说 Western blot 原图是否提供；补充材料在正文中不存在。

`## Footnotes` 只有两句：「Conflicts of interests None.」与「Source of support: Departmental sources」。后者意味着没有外部基金号，这一点本身不构成缺陷，但「Departmental sources」没有说明是哪一级、覆盖了哪些试剂与动物费用；`## Acknowledgments` 感谢了「Teacher Zhang, Teacher Lu, and Teacher Jin」与「Department of Ophthalmology of Second Hospital of Hebei Medical University」，属于礼节性致谢，没有作者贡献声明，也没有说明致谢对象是否参与数据采集或判读。对一项观察者判读主观等级的研究来说，这一点关系到第二遍讨论的盲法问题。

### 术语与拼写：几处会改变含义的笔误

`## Discussion` 有一句「Herein, we elucidated these suppressive effects of PLB on EMT of PRE cells」，「PRE」应为「RPE」，出现在结论性句子里。Figure 5 的图注写「on the day before the infection, day 3, 7, 14 and 21」，把「injection」写成「infection」，而这一图注正是描述玻璃体腔注射的时间轴。剂量单位在全文混用「μM」与「uM」两种写法（`## Toxicity study` 写「four eyes accepted intravitreous injections through pars plana with 25 μM PLB」，`## Results` 的同一实验写「in the 25 uM group」「in the 50 uM group」）。DMSO 浓度写作「0.05% DMSO」与「DMSO (0.5‰)」两种形式，两者数值相等（0.05% = 0.5‰），但同一篇文章用两套记法会让读者误以为是两个不同的对照浓度。

讨论段另有一句语法与数据都不成立的表述：「these declined abilities were more than the decreased cell numbers as marker ZO-1 were elevated or maintained during the whole experiment」。ZO-1 在 25 μM 时是 0.40（p =0.918），在 48 小时是 4.1%（p =0.324），既没有 elevated 也没有 maintained；用这样一句去论证「运动能力的下降超过了细胞数的下降」，是全篇论证最薄弱的一环，而它恰恰承担着排除细胞毒性的功能。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法从版式判断这是出版方定稿还是接收后未排版的稿件。正文中没有交代期刊采用何种同行评审类型（开放评审、单盲或双盲），也没有致谢审稿人的段落，因此评审方式无法核实。全文未见预印本平台的标识、未见勘误（erratum）、更正（correction）或版本更新的说明；`## Footnotes` 只有利益冲突与资助来源两项，没有版本信息。文末参考文献止于第 20 条，未见「本刊收到、接受日期」之类的排版要素，同样无法据此判断版本。上述各项均无法核实。

DeepSeek
