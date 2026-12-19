# 用三种统计方法分析北方老年人群多种营养素混合暴露与轻度认知障碍风险的关联（*Scientific Reports*，2024）
证据基础：全文（*Scientific Reports*，2024；DOI: 10.1038/s41598-024-75010-2，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要没有一个数字

本文摘要是单段无结构文本，从"Few studies have considered nutrients as a mixture"写到"studies need to move from a 'one nutrient at a time' approach"，通篇没有出现样本量 612、病例数 253、任何一个 OR、任何一个置信区间、任何 P 值，也没有说明膳食如何测量、MCI 如何判定。摘要里唯一的具体信息是"vitamin E and vitamin B6 were identified as the most important factors"。对一篇以"三种方法互相比较"为核心卖点的论文，摘要不交代样本与效应量，读者无法判断结论的量级；而摘要末尾关于"未来研究应转向混合暴露"的呼吁，反而成了全文最突出的内容，这使摘要读起来像一篇方法学评论而非研究报道。

### Table 2 没有单位，维生素 B6 还被乘了 100

Table 2 的列头是"Elements"与三组均值±标准差，没有任何单位列。铁 16.29、锌 7.37、镁 222.25、叶酸 123.50、维生素 A 508.67、维生素 C 61.20、维生素 B2 0.70、维生素 B3 9.17、β 胡萝卜素 1965.06、维生素 B1 0.76、维生素 B6 × 100 为 7.47、维生素 B12 0.25、维生素 E 12.17、硒 41.42、膳食纤维 9.44。读者无法知道这些是 mg/天、μg/天 还是 mg/1000 kcal；更奇怪的是维生素 B6 一项被写成"vitamin B6 × 100"，正文与图注均未解释为何要把该变量乘以 100 后再进入模型。若 WQS 与 BKMR 使用的是放大后的变量，其回归系数与权重将不可与其它营养素直接比较；若是为排版而放大，应在表注说明。

### 小节的命名与顺序显示稿件是拼接而成

`## Weighted quantile sum (WQS) regression` 这个标题在方法与结果中各出现一次，而方法下的第一个"WQS"小节内容讲的其实是 LASSO（"We used LASSO to select variables, then put these selected variables into WQS model"），第二个同名小节才是 WQS 的模型说明。文末在 `## Conclusions` 之后又出现一遍 `## Statistical analyses`，内容与前面的 `## Statistical analysis` 几乎相同，只是把"variables are correlated"改成了"the elements were correlated and had opposing directions"。`## Supplementary Information` 也出现了两次。这种重复不是排版噪声，它带来实质歧义：两处统计段落对"变量相关"的描述不同（一处只说相关，一处说相关且方向相反），读者无法确定哪个版本对应实际分析。

### 图注里的术语把营养素称作化学品与代谢物

Figure 5 的图注写"when all metabolites are at or above their sixtieth percentile, compared to when all chemicals at their fiftieth percentile"，正文亦多次写"13 chemicals"、"the chemicals"、"a large number of variables were included"。本文的暴露是膳食营养素，不是环境化学品或内源性代谢物；把三者混用会让读者误解模型输入。同样，`## Introduction` 写"evaluate mixed nutrients in relation to MCI levels"，MCI 在本文是二分类结局，不存在"levels"；结果段写"vitamin C showed a inverse relationship"（冠词错误）与"the iron s represented a U-shaped relationship"（多余的 s）。这三个词（chemicals、metabolites、levels）分别指向不同的数据结构，混用使方法的可读性下降。

### 图注与正文对相关矩阵的描述互相矛盾

Figure 2 的图注写"All the correlations were statistically significant (P < 0.05), except those of folic acid and vitamin B12. Blank: P > 0.05."，而结果段写"We found significant correlations (P < 0.05) among 13 chemicals (Fig. 2), except for the correlation between folic acid and vitamin B12. There were positive correlation between other compounds, except for a nearly no correlation of vitamin C with vitamin B12 (r = − 0.07), vitamin A with vitamin B6 (r = − 0.03), vitamin A with vitamin B12 (r = − 0.07), β carotene with vitamin B6 (r = − 0.04), and β carotene with vitamin B12 (r = − 0.10)."按正文，未被判为"正相关"的配对至少还有五对；按图注，只有一对不显著。两者对同一张图的描述不一致，而 BKMR 的分组依据正是"r > 0.8"的相关结构，分组是否成立依赖这张图的读数。

### 三张核心图没有给出任何可核对的数值

Figure 5（五营养素联合效应）、Figure 6（单营养素的摄入—反应曲线）、Figure 7（两两交互）的图注都只描述坐标含义，没有给出任何估计值、置信带宽度或检验结果。正文对 Figure 5 的描述是"Although credible intervals were wide, however, We can see that the risk of MCI decreases..."——作者自己承认区间很宽，却始终不报告宽到什么程度。Figure 7 的交互描述细到"cell: row 2, column 1"这种矩阵位置，却没有一处给出交互项的估计或后验概率。对于一篇主张"发现了复杂的两两交互"的论文，交互的证据强度完全无法评估。

### 数据可得性声明与"方法学论文"的定位冲突

`## Data availability` 写"The datasets generated during or analysed during the current study are not publiclyavailable due to protect study participant privacy but are available from the correspondingauthor on reasonable request."以受试者隐私为由不公开原始数据可以理解，但本文的另一半价值在于三种混合暴露模型的具体实现：WQS 的训练/验证划分、bootstrap 设置、方向约束、BKMR 的分组方案、MCMC 迭代与收敛诊断、变量选择的阈值。这些是代码层面的信息，不涉及隐私，却没有以代码或补充材料的形式提供。正文仅给出软件与包名（SPSS 22.0、R 4.1.1、gWQS、BKMR）。结果是：即便拿到数据，第三方也无法复现本文的模型设定。

### 伦理与资助两处缺项

`## Ethical approval` 给出 IRB 编号（No. 2017020，2017 年 11 月 6 日）与知情同意，这一条写得具体。但正文另有一节标题为 `## Approval for human experiments`，内容仅一句"Confirms that all experiments were performed in accordance with relevant named guidelines and regulations."——"relevant named guidelines"里没有任何被命名的指南，这句话是模板占位。全文没有 Funding 一节，也没有说明 CCSNSD 队列的经费来源与本文分析是否受其支持；在作者贡献里三人共同"designed the experiment and wrote the paper"，未标注通讯作者与 guarantor。

### 参考文献没有编号，正文没有文内引用

文末参考文献只有 44 条题名，多数没有作者、期刊、年份与卷页，部分条目带 DOI（如 Carrico 等 2014 的 WQS 方法学论文），部分完全无出处（如"Epidemiology of dementia: the Burden on Society, the Challenges for Research"）。正文自始至终没有出现任何文内引用标记：Discussion 中"The protective effects of B vitamins on MCI and AD have been reported in population and basic research"、"A prospective study involving 2,533 Chinese middle-aged and elderly people"、"In a previous study, serum iron parameters were determined in 818 older individuals who participated in a 3-year randomized, placebo-controlled double blind trial"等句子都指向具体研究，却无法定位。对一篇需要靠既有文献界定"混合物方法学"定位的论文，引用系统的缺失使读者无法判断其文献综述是否准确。

### 无法核实（需补充材料）

本文是否遵循 STROBE 声明（正文未提及，也未附清单）；是否使用任何报告规范描述混合暴露分析；Table 1 与 Table 2 的原始输出；Table 3 中三个不可能区间的来源；WQS 权重在两次模型中的完整数值（正文只有 Fig. 4）；BKMR 的收敛诊断与联合效应数值；CCSNSD 队列的伦理批件是否覆盖本文的二次分析；是否存在预注册的分析计划。以上均无法从正文核实。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断是出版方定稿还是接收稿。正文未交代同行评审类型（开放评审、单盲或双盲），*Scientific Reports* 通常随文发布评审记录，但本文文本中没有相应链接或声明，评审方式无法核实。全文未见预印本、勘误、更正或版本更新说明；文中重复出现的小节标题与统计段落，究竟源自稿件合并还是 HTML 抽取重复，仅凭文本无法判定。表 1、表 2、表 3 的数值异常是否已在后续更正，需查出版方页面方可确认。

DeepSeek
