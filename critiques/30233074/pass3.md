# 丰富环境提高 SAMP8 小鼠黑质生长相关蛋白 43 的表达（*Neural Regeneration Research*，2018）
证据基础：全文（*Neural Regeneration Research*，2018；DOI: 10.4103/1673-5374.239447，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 全文没有声明遵循 ARRIVE，随机化与盲法两栏均缺

`## Animals` 只写"All mice were randomly and equally assigned to EE and standard environment (SE) groups"，`## MPTP injection` 写"Mice were equally and randomly divided into an MPTP group and a 0.9% normal saline solution (NS) group"。随机化的方法（抽签、随机数字表、按体重分层）没有说明；分配隐藏无从谈起；行为学测试、免疫组化定量与 Western blot 判读是否盲法，全文一句未提；样本量如何确定（为何是 96、为何每个检测 8 只）没有依据，也没有事先的功效计算。文本中没有出现 ARRIVE 或任何报告规范的名称。对动物实验而言，随机化与盲法是结论可信度的第一道闸门，尤其当主要读出是"修正光密度"这类需要人工判读的半定量指标时，非盲法测量的偏倚方向几乎总是向着假说。

### 伦理批号出现在两个不同的委员会名下

`## Animals` 写"This study was approved by the Animal Ethics Committee of the First Hospital of Hebei Medical University of China (approval No. 20131001)"，文末 `## Footnotes` 的 Institutional review board statement 却写"All animal experiments were approved by Animal Ethics Committee of Hebei Medical University in China"。一处是附属医院伦理委员会，一处是大学伦理委员会，两者是不同主体，而批号只在前一处出现。同一篇论文对伦理审查主体给出两个版本，读者无法确认批号对应的究竟是哪一次审查。资助部分列了三个项目编号（河北省卫生厅 20120056、20140314，河北省引进留学人员 C2011003039），并声明资助方未参与设计、执行、分析与发表决定，这一句写得规范。

### 图注不给 n，误差棒含义只在方法里出现一次

Figure 1 至 Figure 5 的图注都写了"Data are shown as the mean ± SD"，也都写了检验名称与星号含义，这一点比多数同类论文清楚。但五张图没有一张给出每组动物数。Figure 2 的图注说明了"Each mouse was allowed to swim for 120 seconds"，却没有说探索试验的 n 是否与定位航行相同。Figure 4 的分图标注为"(A) EE + NS group, (B) EE + MPTP group, (C) SE + NS group, (D) SE + MPTP group"，顺序与常规的"对照在前"不同，读者在对照图像与统计时容易错位。Figure 1 的图注把 MPTP 写成"1-methyl-4-phenyl-1,,2,3,6-tetrahydropyridine"，多了一个逗号，同一缩写在全文中出现三种写法。

### 摘要与正文的数字口径不一致

摘要只写"Three-month-old female senescence-accelerated mouse prone 8 (SAMP8) mice were housed for 3 months in an enriched environment or a standard environment"，没有出现动物总数 96，也没有出现任何一组的 n 或任何一个 P 值，却在结论句写"These findings indicate that an enriched environment can increase GAP-43 expression in SAMP8 mice"。正文的五个读出各自有 P 值（从 P < 0.05 到 P < 0.001），摘要一个未列。摘要还把给药写成"subcutaneously injected in the abdomen with 14 mg/kg MPTP four times at 2-hour intervals"，没有给总剂量 56 mg/kg，也没有给生理盐水的容积。读者仅凭摘要无法判断这项研究的规模与剂量强度。

### 结果段的比较对象在句子之间游移

`## Learning acquisition` 一段连续写了四个比较："Compared with the SE + NS group, escape latencies were significantly shorter in the EE + NS group (P < 0.01), but significantly longer in the SE + MPTP group (P < 0.01). Compared with the EE + NS group, escape latencies were longer in the EE + MPTP group (P < 0.01). Compared with the SE + MPTP group, escape latencies were shorter in the EE + MPTP group over four consecutive days (P < 0.01)."第三句与第四句的主语相同、比较对象不同，且"over four consecutive days"这一时间限定没有对应的统计量（是四天合并检验，还是逐日检验后取其一）。同一段最后一句"The escape latency of each group shortened significantly with increasing number of trials, illustrating learning acquisition"没有给任何统计量。这种写法使读者无法把每个星号还原到具体的一对组与具体的一天。

### 讨论段大段复述结果，未与既有文献做对照

`## Discussion` 开头几段几乎逐句重述了结果：先写"Compared with the SE + NS group, escape latencies were shorter in the EE + NS group"，再写"Compared with the SE + MPTP group, escape latencies were shorter in the EE + MPTP group over four consecutive days"，接着又把 mRNA、免疫组化、Western blot 的三组比较重列一遍，最后才写"All these results showed that EE upregulated the expression of GAP43 in the substantia nigra"。讨论的功能应当是把本文结果放进既有证据链并处理不一致之处，而本文对两类最重要的不一致（MPTP 单独也升高 GAP-43；既有文献报告自主运动本身即可上调 GAP-43）一字未提。引用的 62 条文献里有相当比例是同一课题组的前作（Yuan 等 2008、2009a、2009b、2012、2013），这本身无可指摘，但讨论没有说明本文与前作的区别与增量。

### 数据可得性声明是通用句式，没有提供任何可分析的数据

`## Footnotes` 的 Data sharing statement 写"Datasets analyzed during the current study are available from the corresponding author on reasonable request."这是一句适用于任何论文的模板，没有说明数据集包含哪些变量、以什么格式保存、是否有共享限制。本文的分析单位是每只小鼠的行为学数值、凝胶条带灰度与免疫组化光密度，这些都属于可去标识化的原始测量值，公开的成本很低。同时，正文没有提供任何一组的均值与标准差表，图形为柱状图且未叠加散点，读者无法从图中反推数值。

### 可复现性所需的关键参数散落在正文之外

除前两遍指出的引物序列缺失、固定剂缺失、MPTP 溶液浓度缺失之外，还有若干影响复现的空白：丰富环境中的玩具是否定期更换（"a variety of toys"没有更换频率，而新异性是 EE 的核心变量之一）；水迷宫的水温写为"22 ± 2°C"，对小鼠而言偏低（多数实验室用 24–26°C），作者未说明选择理由；平台直径 14 cm 与水池直径 120 cm 的比例偏大，会降低任务难度；每只小鼠每天 4 次训练、连续 4 天，具体训练间隔未写。这些参数单独看都不致命，但它们共同决定了任务难度与应激水平，而这两者恰恰是"EE 组表现更好"的替代解释。

### 关键词与标题的重复

文首 Keywords 为"nerve regeneration, Parkinson's disease, neural plasticity, senescence-accelerated mouse prone 8, growth associated protein-43, substantia nigra, learning and memory, neural regeneration"，其中"nerve regeneration"出现两次。标题"Enriched environment elevates expression of growth associated protein-43 in the substantia nigra of SAMP8 mice"只描述了 GAP-43 这一个读出，而摘要与讨论都把"改善学习记忆"与"保护多巴胺能神经元"作为同等重要的结论。标题与结论的范围不一致，会让只读标题的读者低估本文的实际主张范围，也会让检索"PD 保护"的读者错过本文。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，故无页码与期刊页眉页脚，无法据版式判断是否为出版方定稿。本文的 `## Footnotes` 明确写有"Peer review: Externally peer reviewed"，即期刊声明采用外部同行评审，但没有说明是单盲、双盲还是开放评审，评审报告是否随文发布亦未提及。同处还写有"Plagiarism check: Checked twice by iThenticate"与"Copyright License Agreement has been signed by all authors before publication"，属于该刊的编辑流程声明。全文未见预印本、勘误、更正或版本更新记录；由于本文为 2018 年发表，是否存在后续更正无法从本文文本判断，需查出版方页面。

DeepSeek
