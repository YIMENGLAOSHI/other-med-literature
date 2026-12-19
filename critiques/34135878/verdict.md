# 内质网应激：寄生虫病药物设计与耐药性的靶点（*Frontiers in Microbiology*，2021）
证据基础：全文（*Frontiers in Microbiology*，2021；DOI: 10.3389/fmicb.2021.670874）

## 结论汇总

**三条核心问题**

1. **综述未声明任何系统检索方法或 PRISMA 遵循情况，引用的 ~90 篇文献缺乏可复现的筛选依据（第一遍发现，最要害）**：Frontiers in Microbiology 的 Review 类型通常允许叙述性综述，但本文同时覆盖 7 种寄生虫和 host/parasite 双向 UPR，没有检索数据库、检索词、时间范围、纳入排除标准，读者无法判断文献覆盖的完整性。不同寄生虫的引用数量差异巨大（Plasmodium ~20 篇 vs Echinococcus ~3 篇），可能反映研究热度但也可能暗示选择偏倚。

2. **"drug target"的表述缺乏转化医学评估——选择性、毒性和体内疗效数据普遍缺失（第二遍发现，重要）**：文中同时提出两类药物策略（选择性抑制寄生虫 PERK/eIF2α 诱导 parasite ER stress，和直接用 ER stress inducer 杀寄生虫），但对每种候选药物（GSK2606414、salubrinal、TUDCA、bortezomib 等）的宿主毒性、寄生虫选择性和体内半数有效浓度都缺少系统评估。承认"DTT 和 tunicamycin 毒性大"后跳到"TUDCA 可能有用"，没有讨论 TUDCA 在寄生虫模型中的体内疗效数据。

3. **Host ER stress 既是宿主防御因子又可被寄生虫利用——综述只是并列两组事实，没有框架性整合（第二遍发现，重要）**：IRE1a/XBP1s 对 Toxoplasma 是宿主保护因子，但 Plasmodium 感染诱导宿主 ER stress 却促进了寄生虫存活。什么条件下偏向宿主保护、什么条件下偏向寄生虫致病——寄生虫种属？感染阶段？宿主细胞类型？ER stress 强度？这些决定"抑制宿主 ER stress 可能治疗"vs"诱导寄生虫 ER stress 可能杀寄生虫"方向的关键框架缺失。

**可信度评级与判断**

评级：**中**。判断：**可作为寄生虫 ER stress 领域的入门性综述引用，不可作为系统评估或药物靶点筛选的权威依据；如需引用，只能写作"本文综述了 7 种寄生虫中 ER stress 和 UPR 的相关研究，强调了 PERK-eIF2α 通路的保守性，并提出了若干潜在药物靶点，但未进行系统文献检索或遵循 PRISMA，药物可行性评估亦不充分"。**

理由：作为一篇 2021 年的领域综述，本文的信息量不错——覆盖了 host UPR 和 parasite UPR 两个方向、涉及 7 种主要寄生虫、串联了 artemisinin resistance 这条临床相关线索，比只谈一种寄生虫的综述视野更宽。但作为一份要被领域同行用于决定研究方向和药物靶点的综述，它缺少了：系统评估方法（PRISMA）、药物转化的关键评估维度（选择性、毒性、体内数据）、以及对矛盾结论的批判性整合。这些缺失使得它更像一篇"叙述性汇总"而非"系统性评估"。

**无法核实清单**

- 文献检索的数据库、检索词、时间范围和纳入排除标准；
- 不同寄生虫引用的文献数量差异是否源于选择偏倚或研究热度真实差异的量化证据；
- 已被引用的药物候选物（GSK2606414、salubrinal、TUDCA、bortezomib、arsenic trioxide）对宿主和寄生虫的选择性、毒性、体内疗效的系统评估表；
- Plasmodium artemisinin resistance 与 ER stress 关联的 2021 年之前完整文献列表；
- 不同寄生虫 PERK/eIF2α 与宿主同源物的序列比对和关键结构差异；
- 综述中相互矛盾的观察（如 Bridgford et al. vs Zhang et al. 关于 PK4）的处理依据；
- 7 种寄生虫 UPR 组件的统一比较表格（PERK、IRE1、ATF6、eIF2α kinase 数量、eIF2α 磷酸化位点）；
- 对 ROP18→RTN1-C→GRP78 acetylation→ER stress 这条链条的独立验证状态——是否已被他人复现？

**最关键的三条修改建议**

1. **补充系统的文献检索方法**：声明使用了哪些数据库（PubMed、Web of Science、EMBASE）、检索词（"endoplasmic reticulum stress" OR "unfolded protein response" AND each parasite name）、时间范围、和纳入排除标准，遵循 PRISMA 指南提供检索流程图。这是综述能否作为参考依据的前提。

2. **建立统一的寄生虫 UPR 组件比较表并标注已被复现 vs 单实验室结果**：把每种寄生虫的 PERK、IRE1、ATF6、eIF2α kinase 数量、已知的磷酸化位点、UPR 已知功能和药物靶向可能性放在一张表格里，同时用符号标注哪些结论已被多个独立实验室复现、哪些仅来自单实验室。这能显著提升信息的可比较性。

3. **将"drug target"降级为"值得进一步研究"并补充药物可行性的系统评估**：对每个提出的靶点（PK4、TgIF2K-A、TbeIF2K2、TUDCA），补充：宿主毒性数据、寄生虫选择性数据、动物模型中的体内疗效、以及是否有已发表的耐药相关证据。如果这些数据缺失，诚实写"further investigation needed"而非"may be a potential target"。

DeepSeek
