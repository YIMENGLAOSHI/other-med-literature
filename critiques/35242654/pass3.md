# 超声联合无创产前检测在产前筛查中的应用（*Translational Pediatrics*，2022）
证据基础：全文（*Translational Pediatrics*，2022；DOI: 10.21037/tp-21-617，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要里的 29.2% 在正文与表格里找不到

摘要的结果段写「The positive rates of chromosomal abnormalities in the presence of 1 or 2 or more ultrasound markers were 7.5% and 29.2%, respectively」。表 5 给出的对应数字是单个软指标 7.55%（8/106）、两个软指标 12.50%（5/40）、三个及以上 16.67%（1/6）。7.5% 与 7.55% 是同一个数的两种写法，可以接受；29.2% 则无法由表 5 的任何组合得到：两个及以上的合并率是 6/46，即 13.04%；三个及以上是 1/6；两个加三个的分子 6 除以分母 46 仍不到 14%。

摘要里这个最高、最抢眼的数字在全文中没有出处。它不是四舍五入误差（29.2% 与 13.0% 相差一倍以上），也不是分母选择问题（无论用 40、46 还是 152，都得不到 29.2%）。读者若只读摘要，会得到一个「两个以上软指标者近三成染色体异常」的印象，而正文的数据是「一成三」。

### 「占出生总数的 96.36%」与同一段的出生数不能同时成立

`## Pregnancy outcomes in the NIPT low-risk group` 先写「1,772 fetal births (97.74%)」，再写「1,747 fetuses born with normal development, accounting for 96.36% of the total number of births」，随后写「25 newborns (3.64%) were found to have neonatal abnormalities after birth」。三句话里 1,747 加 25 确实等于 1,772，但 96.36% 与 3.64% 都是以 1,813（随访总数）为分母算出来的：1,747/1,813 等于 96.36%，25/1,813 等于 1.38%。若按句子所说的「of the total number of births」，1,747/1,772 应为 98.59%，25/1,772 应为 1.41%。

也就是说，句子的分母与数字的分母不一致，而 3.64% 这个数本身并不是 25/1,813（应为 1.38%），它是 100% 减去 96.36% 得到的余数。两个百分数互为补数，说明作者是先算了一个、再减出另一个，而两者描述的对象（全部随访者、全部出生者）被混为一谈。表 4 的表头写「n (%)」，其中「Well-developed 1,747 (96.36)」与「Births 1,772 (97.74)」并排，读者会自然地把两个不同分母的百分比当作同一层级来读。

### 讨论把产后发现写成产前超声确诊

`## Discussion` 有一段：「In our study, prenatal ultrasound accurately diagnosed fetal cardiac anomalies, external ear malformations, ichthyosis, hypospadias, congenital esophageal atresia, intestinal torsion, and other structural malformations in the pregnant women with a low-risk NIPT result; in addition, fetal chromosomal variations were identified after prenatal diagnosis.」

这段话与结果部分直接冲突。表 4 的标题是「Follow-up results in the NIPT low-risk group」，列的是出生后的诊断；结果段写「25 had abnormal development ... were found to have neonatal abnormalities after birth」，并且明确写「As no further examination was carried out in these children, it was unclear whether the developmental abnormalities were caused by genetic factors」。既没有做进一步检查，也没有产前确诊这些畸形的记录（这些病例的 NIPT 是低危，按设计不会进入羊膜腔穿刺流程）。

作者把一个「产后随访发现的畸形清单」在讨论中改写成了「产前超声准确诊断」，从而支撑「超声与 NIPT 互补」的论点。这是一处会改变证据性质的表述：产后诊断用的是新生儿体检与影像，产前诊断用的是胎儿超声，两者的灵敏度与漏诊率完全不同。

### 声明了 STARD，但流程图、检测失败数与不确定结果全部缺失

引言末尾写「We present the following article in accordance with the STARD reporting checklist」，脚注再次写「The authors have completed the STARD reporting checklist. Available at https://tp.amegroups.com/article/view/10.21037/tp-21-617/rc」。STARD 的核心要素之一是受试者流程图：从符合条件者到纳入、检测、参考标准、最终分析，每一层都要有数字。

本文没有流程图，也没有下列数字：3,050 例中初筛不合格者多少、拒绝参加者多少；NIPT 检测失败或结果不确定者多少；`## NIPT procedure` 只写「For those at high risk of NIPT failure, amniocentesis was applied」，既没有定义「high risk of NIPT failure」的判断标准（胎儿分数阈值？测序深度？重复检测？），也没有给出这类人的例数；血液样本从采集到分离血浆的间隔、运输条件、是否溶血都没有写。对一项以「无创检测能否替代/补充现有筛查」为命题的研究，检测失败率是决定其可行性的核心参数之一，缺失这一项，读者无法判断 3,050 例的分母是否已经排除了检测失败者。

补充材料一节也有问题：`## Supplementary` 与 `## Supplementary Materials` 两处标题下的正文都是同一句「The article's supplementary files as」，句子没有宾语，也没有任何文件列表。数据可得性声明只给了一个网址（`## Footnotes` 的 Data Sharing Statement 指向 tp.amegroups.com 的 dss 页面），没有说明共享的是什么数据、以什么形式、需要什么条件。资助编号（Hebei Provincial Department of Finance，No. 3101-04-04-02-07-11）给了，但没有说明资助方是否参与设计、分析与投稿决定；没有作者贡献声明。

### 定义与数字书写上的硬伤，逐条可核

软指标定义里，肾盂扩张的阈值写成「>4 mm at 20 gestational weeks, >5 mm at 20–30 weeks, and >7 mm at 30 weeks」，20 周同时落在第一档与第二档，两条规则的边界重叠，实际操作时无法判定 20 周整该用 4 mm 还是 5 mm。表 6 的类目写「Short humerus or femur」，而 `## Research methods` 只定义了「short femur (femur length below 2 standard deviations for the normal gestational age)」，肱骨从未出现在定义清单里，表 5 也只列了「Short femur」。

同一批计数在两张表里给出不同数字，而文中没有一句话解释其口径差异：表 5 中「NT/NF thickening」的异常核型是 1 例，「Bright spots in the ventricles」是 3 例；表 6 中 T21 合并「NT thickening」的是 3 例、合并「Bright spots in the ventricles」的是 5 例。两张表可以同时成立（表 5 按「仅此一项」计数，表 6 按「该胎儿含此项」计数），但这个区别必须写明，否则读者只能读到矛盾。表 5 的表头设了「Rate of abnormal karyotypes」一列，各数据行却都只有三个数值，比率只出现在合计行。

其余可核的书写问题：`## Relationships between ultrasound soft markers and fetal chromosomal abnormalities` 里「and40 mothers (26.32%)」缺空格；「the risk of abnormal fetal karyotypes raises with the increase in the number of combined soft markers」中 raises 应为 rises；表 4 有「Congenital umbiliculitis」一项，按上下文应为脐炎（omphalitis）；讨论里「the cost-effectiveness ratio of serological screening strategy was RMB 15,25,137」的千分位写成 15,25,137，同一数字在表 9 写作 1,525,137。

统计方法段本身也有表述错误：「false-negative rate (FNR) [false negative/(true positive + false positive)]」，FNR 的分母应为「真阳性加假阴性」（即全部患者），写成「真阳性加假阳性」就变成了 1 减 PPV；结果中实际计算的 16.67%（3/18）与 40%（6/15）用的都是正确分母，说明方法段的公式是写错的，而结果是用对的。「The numeration data are presented as n, and the composition ratios with percentages」一句语法不成句；「Screening performance was evaluated using the methods used in screening tests」是循环定义。全篇没有给出任何一个敏感度、特异度、PPV 的 95% 置信区间，而 T18 的敏感度 100%（2/2）与 T13 的「–」在无区间的情况下极易被误读为「性能极佳」与「无需评估」。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，没有页码也没有期刊页眉页脚，因此无法从版式判断这是出版方定稿还是接收后尚未排版的稿件。正文中没有任何关于同行评审类型的交代（开放评审、单盲或双盲均未提及），也没有致谢审稿人的段落，评审方式无法核实。全文未见预印本标识，未见勘误、更正或版本更新的说明；`## Footnotes` 只列了报告清单、数据可得性声明与利益冲突三项，没有版本信息。参考文献止于第 32 条，正文中没有出现收稿日期或接受日期这类排版要素，同样无法据此判断版本。上述各项均无法核实。

DeepSeek
