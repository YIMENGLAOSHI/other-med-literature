# 姜黄素驱动肠道菌群与代谢组重编程改善帕金森病小鼠模型的运动障碍与神经炎症（Frontiers in Cellular and Infection Microbiology，2022）
证据基础：全文（PDF 全文；DOI: 10.3389/fcimb.2022.887407）

## ARRIVE 关键条目缺了四项

动物实验报告规范 ARRIVE 的十项关键条目里，本文交代了物种品系、性别年龄体重、来源、饲养条件、伦理批准与实验程序，缺的是：样本量依据、随机化方法、盲法、以及纳入排除与福利终点。文中"randomly"只出现在开场实验的放置位置，不是分组；行为学与组织学定量是否盲法未提；没有说明动物在体重下降或状态恶化时如何处理。这四项恰好是这类研究最容易产生偏倚的环节：行为学评分与 ImageJ 计数都依赖判读者，而判读者知道分组。

## 伦理批准出现了两个不同的机构

方法段写"The mouse procedures in this study were approved by the ethics committee of Tongji University"；文末伦理声明写"The animal study was reviewed and approved by Shanghai East Hospital, School of Medicine, Tongji University"。同济大学伦理委员会与同济大学附属东方医院伦理委员会是两个不同的审查主体，批准号一个都没有给。这不是措辞差异：动物实验的伦理批准必须可追溯到具体批件，读者无法判断哪一个是实际批准机构。同一段还写实验遵循"National Institutes of Health Guidelines for the Care and Use of Laboratory Animals (No. 55 issued by the Ministry of Health, revised 1998)"——把 NIH 指南与"卫生部第 55 号、1998 年修订"混在一句里，所指文件不明。

## 一句从人体研究模板里带过来的致谢

致谢写"We thank all the patients who participated in this study"。本文全部数据来自小鼠，没有任何患者参与。这句话几乎可以确定是从人体研究稿件模板复制而来，它虽小，却让读者对全文的校对程度产生怀疑——而本文恰好存在多处同类问题（见下）。

## 图表交叉引用与单位错误

结果 3.5 节写"IF, IHC and western blotting confirmed these results (Figures 6L–N; Figures S4D–F)"，但 Figure 6 的分图只有 A 到 G，内容为六张相关性热图与一张脑内酪氨酸/多巴的柱状图；免疫组化与免疫印迹的 FMT 结果在 Figure 4 的 L 至 N。这是一个会直接把读者引错图的交叉引用。单位问题更系统：Figure 1 与 Figure 3 的图注写"mice were treated with 200 mL saline containing MPTP"，Figure 4 的菌群移植写"Each recipient mouse received 200 ml of bacterial suspension"——小鼠腹腔注射 200 毫升不可能，应为微升；血清取样写"Serum content (40 mg)"，液相柱写"2.1 mm × 10 mm，1.7 μm"，长度也不合常理。代谢组那一段文字写"PCA plot and OPLA-DA showed"，Figure 5 的图注却写"The PCoA plot of serum metabonomic"，PCA 与 PCoA 是两种不同的排序方法，OPLA-DA 也应为 OPLS-DA。

## 图文之间的分组数对不上

正文与结论都强调三个剂量的比较，Figure 1 的图注在 C、D 两个分图写"among MPTP treated mice, CUR treated mice and controls (n = 10)"，在 E、F 两个分图又写"among 5 groups (n = 10)"。同一张图里，两个分图按三组描述、两个分图按五组描述，读者无法判断开场实验究竟比较了几组。类似地，16S 的样本量只在 Figure 3 的图注里出现（n = 8-10），正文没有交代；代谢组 n=7 也只在图注里。

## 一处把结论写反的句子

结果 3.1 节写"Nissl staining showed that DA neuronal loss in the SNpc and striatum was significantly lower in MPTP mice than in control mice; the administration of CUR reversed these effects"。按字面，MPTP 组的神经元丢失比对照组更轻，这与全文前提相反；应是把 higher 写成了 lower。这句话紧接在"TH 阳性细胞减少"之后，读者若只看这一句，会得到与摘要完全相反的印象。

## 数据可得性与补充材料

数据可得性声明指向 NCBI 的 PRJNA817373，这应是 16S 测序数据的登记号，值得肯定。但血清与脑组织的代谢组原始数据没有登记，只以"Supplemental Table S2"的形式给出差异代谢物列表；引物序列在 Supplemental Table S1，相关性分析的完整统计在 Supplemental Table S3。以目前的形态，16S 可复现，代谢组不可复现（缺原始峰表、缺鉴定依据、缺质控样本数据）。补充材料里也没有列出 16S 的抽平深度与各组序列数，而这是重跑 α 多样性分析的必需参数。此外，本文的动物数在正文与图注之间不统一，补充材料也没有一张"每组每项指标实际 n"的对照表，读者若要做重复实验，只能逐图去数散点。

## 摘要、引言与结果给出三份不同的代谢物清单

摘要与结果一致地给出四种血清代谢物升高：酪氨酸、蛋氨酸、肌氨酸、肌酸（Figure 5F 也正好是这四个）。引言末尾却写"the serum levels of tyrosine, cysteine, methionine, sarcosine, and creatine were higher in the CUR group"，多出一个半胱氨酸；正文与图中都没有半胱氨酸的数据。同一篇里"升高清单"出现两个版本，读者无法判断半胱氨酸是否真被检出。关键词一栏列的是"Parkinson's disease, curcumin, gut microbiota, tyrosine, dopa"，把标题与摘要反复强调的 neuroinflammation 排除在外，检索"curcumin neuroinflammation microbiota"的人不会命中本文，而炎症指标（Iba1、GFAP、IL-1β、IL-6、TNF-α、IL-4）占了结果的整整一节。

## 语句层面的明显问题

除已列出的单位与交叉引用错误，还有几处："CUR invention ameliorated..."应为 intervention；"It's worth noting"在学术正文中用缩写形式；"OPLA-DA"两次出现；"the number of Ibal-positive cells were remarkably up-regulated"主谓不一致，且 Iba1 在正文与图中拼写不一（Iba1 与 Ibal）；"Aerococcus is a gram-positive bacterium"与同段把科名当属名用的写法混在一起。这些错误集中在讨论部分，说明讨论段的校对弱于结果段。

## 声明、署名与基金

有作者贡献（CC 主要实验与初稿、YH 部分实验与修订、HL 与 HY 数据收集与分析、GL 与 BZ 设计监督与统计复核）、有基金（PWRq2020-10、2019xrrcjh06、国家自然科学基金 82071192 与 82101484、上海市科技创新行动计划扬帆项目 21YF1437600、浦东新区卫生系统领先人才培养 PWRL2018-01）、有利益冲突声明、有出版方声明。Cui 与 Han 并列第一作者，Zhang 与 Li 为通讯作者。

## 版本与同行评审状态

所据为出版社 PDF 全文，含刊头、作者与单位、通讯作者、"RECEIVED 01 March 2022; ACCEPTED 06 July 2022; PUBLISHED 10 August 2022"、编辑与审稿人姓名（Edited by Xiaolin Tong；Reviewed by Almagul Kushugulova 与 Hee-Sun Kim）、栏目（Microbiome in Health and Disease）、基金、作者贡献、伦理声明、数据可得性、补充材料链接与完整文献表（80 条）。可确认的时间线是：投稿到接受约四个月，接受到发表约一个月。文本内没有评审意见、没有作者回复、没有"Peer review report"附件。未见预印本声明，未见勘误、撤稿或版本更新记录；该刊是否另发过更正，本批判无法核实。评审形式未标注；审稿人姓名公开，说明采用署名评审体例，但不能据此推断评审严格程度。

DeepSeek
