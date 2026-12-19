# 利用气味结合蛋白 1 第一内含子序列鉴定斯氏按蚊实验室种群的生物型（*PLoS ONE*，2022）
证据基础：全文（*PLoS ONE*，2022；DOI: 10.1371/journal.pone.0263836，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **只有一种生物型，判别力从未被检验，摘要却写"robust"与"rapid"（第一遍发现，最要害）**：材料只有一笼"maintained over 6 years"的 Hor strain 实验室 colony，Discussion 自陈"the test was limited to a single laboratory colony (wild mosquitoes were not available because of strict vector control measures in China)"，且 no type and intermediate forms were used。判别力需要三型同时在场才能计算，本文只有 mysorensis，另两型序列全部来自 GenBank。同一篇里，摘要写"a robust genetic marker for rapid and accurate discrimination"，Discussion 却写"identification ... requires sequencing, which is both labor-intensive and time-consuming"，并承认"only a single (the last) SNP discriminates all three forms"。

2. **四个标记跑在不同个体上，"标记优劣比较"不是配对比较（第一遍发现，重要）**："Among 50 samples randomly selected for DNA extraction, 38 samples were sequenced; 9 samples for each of COI and COII, 7 for ITS2 while 13 samples were for AsteObp1"。四组样本量 9、9、7、13 合计恰为 38，说明没有任何一只蚊子同时被四个标记测过；12 只个体（24%）扩增或测序失败，原因未报。加上参照序列先按"compatible"/"representative"筛过（COI 101 条取 7 条，COII 24 条留 20 条，ITS2 118 条留 37 条），相似度区间必然收窄，"这些标记区分不了生物型"这一论据带上了选择效应。

3. **图注复制与长度口径混乱，评审记录提出的问题没有闭环（第三遍发现，重要）**：Fig 2 与 Fig 3 的图注给出完全相同的"Final ML Optimization Likelihood: -1252.592081"，而两者是 758 bp 与 560 bp 两套比对，数值上不可能同时成立（ITS2 图注为 -1104.708501，可见作者本应逐图填写）。Table 1 的 Size 列（877、640、650、845）与正文的 839、560、470 是扩增子、读长、比对长度三种口径，正文未解释；COII 前向引物"ATGGCA ACATGAGCAAATT"中间还多一个空格。同一批文本中，编辑在 `## Decision Letter 0` 明确要求"Make sure that the accession numbers are working. They are not searchable now."，作者答"after publication ... will be publicly available"，正文却无 Data Availability 段，审稿人 #2 在数据可得性一栏填的"No"也没有书面回应。

**可信度评级与判断**

评级：**低**。判断：**需修正后引用**。如需引用，只能这样写："该文报告其一株实验室斯氏按蚊（Hor strain）卵脊数为 12–13，其 AnsteObp1 第一内含子的 120 bp 片段在 13 个个体间完全一致，并与 GenBank 中标注为 sibling species C（mysorensis）的序列 100% 相同；作者据此将该 colony 归为 mysorensis 型。该文未包含 type 与 intermediate 型样本，不能作为该标记区分三型的判别力证据。"

理由：这篇文章有一件实事是做得干净的。卵脊计数不是抽几枚卵报个均值，而是 500 枚逐枚计数（"A total of 500 eggs were examined. We detected uniformity in all the observed eggs with ridges number 12–13 per egg"），这个"uniformity"本身就是对 colony 纯度的有效信息；四个标记都做了双向 Sanger 测序并给出可检索的登录号前缀；系统发生同时用了 NJ 与 ML，参照序列明确标出 sibling A（KJ557463）、B（KJ557452）、C（KJ557455），读者可以自行复算相似度。作为一份"给实验室 colony 定名"的记录，它是合格的，而且这类记录对使用该 colony 做 Wolbachia 或基因驱动实验的团队有实际用途——不知道自己的蚊虫属于哪个生物型，后续的种群替换实验会从一开始就站不住。真正把它压到"低"的，是文本对自身证据的表述：一件单 colony、单型、单 SNP 的描述性工作，被写成了"robust、rapid、accurate"的标记推荐，而这个推荐在讨论中被作者自己的 limitations 拆掉了一半。

还有一层需要说清楚。评级为低并不等于数据不可信：13 条 AnsteObp1 序列 100% 一致、与 sibling C 100% 相同、与 A 85%、与 B 75.65%，这些数字本身是可复核的，方向也与既有文献一致。问题在于这些数字支撑的命题只能是"本 colony 属于 mysorensis"，不能是"该标记可区分三型"。引用者若需要后者，应回到 Gholizadeh 等 2015 年的原始工作，而不是引本文；若需要前者，本文是可用的一手记录。把这两件事分开，是这份评级最实际的用途。

从写作层面看，这篇文章还有一处结构性的失衡：摘要、结论与讨论的落点都在"标记推荐"，而正文真正花力气的地方是形态计数与序列比对的记录。500 枚卵逐枚数脊、四个标记双向测序、三棵系统发生树，这些工作构成了一份合格的 colony 鉴定档案；但作者在讨论里把重心移到了 Wolbachia 与基因驱动的应用前景，甚至写"If both the wild and lab (Wolbachia infected) mosquito populations are compatible, this approach could be used to eradicate malaria vectors in the wild"。本文没有任何交配实验与 Wolbachia 数据，这一段既不来自结果，也不属于数据分析的合理外推，它让读者对文章的证据等级产生了不必要的预期。若把这段收回到"该 colony 的鉴定结果可供后续实验引用"，整篇文章的可信度反而会上升。

**无法核实清单**

- 每只雌蚊贡献的卵数与每枚卵的脊数原始分布（只有 12–13 的区间）；
- 38 只测序个体在四个标记之间的重叠情况；
- 12 只扩增或测序失败个体的原因与标记分布；
- AnsteObp1 由 845 bp 缩为 120 bp 的选取标准，以及三型间的诊断位点表；
- bootstrap 重复次数、外群与模型选择依据；
- 被"compatible"/"representative"筛掉的 GenBank 序列清单及筛选标准；
- type 与 intermediate 型的实测序列（本文完全缺失）；
- colony 六年间的遗传背景与是否换血；
- 序列登录号当前是否可公开检索（正文未交代）；
- 饲养与麻醉小鼠的伦理批准（正文抽取中未见伦理段落）。

**最关键的三条修改建议**

1. **把结论收回到本文能支撑的范围**：摘要与结论中的"robust genetic marker for rapid and accurate discrimination of the An. stephensi species complex"应改为"该 colony 的卵脊数与 AnsteObp1 序列均与 mysorensis 型一致"；若保留标记推荐，必须补做 type 与 intermediate 型的实测扩增，或在文中明写"判别力引自文献 [16]，本文未检验"。
2. **把四标记改成配对设计并公开筛选规则**：对同一批 DNA 模板同时扩增四个位点，报告每个位点的成功率与失败原因；GenBank 参照序列的纳入标准写成可执行的条件（长度下限、地理来源、是否包含全部可用序列），并给出纳入前后的相似度对比。
3. **修正图注与表格，补齐数据可得性**：Fig 2 与 Fig 3 的 ML 似然值必须各自重算后填写；Table 1 拆开合并单元格、删除引物序列中的空格、统一长度口径并在表注中说明扩增子与比对长度的关系；正文增加 Data Availability 段，确认全部登录号可检索并回应审稿人 #2 的数据可得性意见。

DeepSeek
