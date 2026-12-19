# 活体内药物分子可视化的光学成像与荧光标记进展（*Acta Pharmaceutica Sinica B*，2024）
证据基础：全文（*Acta Pharmaceutica Sinica B*，2024；DOI: 10.1016/j.apsb.2024.01.018）

## 第一遍：研究方法与统计（综述的证据纳入与引用策略）

### 没有检索策略，也就没有可复核的纳入边界

这是一篇叙述性综述，全文未出现检索数据库（PubMed、Web of Science、Scopus）、检索式、检索时间窗、语种与文献类型的任何说明，也没有纳入/排除标准与筛选流程。Introduction 只写 "This review aims to provide a comprehensive overview of the cutting-edge techniques and approaches that have revolutionized drug visualization in therapeutics"，随后按"成像技术—标记策略—天然荧光分子—细胞器探针—从头设计探针"五段推进。缺少检索策略的后果不是形式问题：读者无法判断某一类探针是"领域内已穷尽"还是"作者恰好读到几篇"，也无法判断 2015 年之前的工作为何被系统性略过。对综述而言，这就是样本定义缺失。

### 参考文献只到题名，无法做引用核验

References 一节在文本中共约 168 条，但每条只保留题名，没有编号、期刊、年份与 DOI，正文中的引用标记也因上标丢失只剩 "Ref." 或空位。这意味着任何一条"某研究证明 X"的陈述都无法在文本内回溯到具体论文。对本篇尤其要紧，因为大量论断是以"某课题组发现"的形式给出的（例如 Fig. 2、Fig. 3、Fig. 9 的图注逐幅写 "Reprinted with the permission from Ref. ."，编号同样为空）。要么这是 HTML 抽取造成的形变，要么原文的引用呈现本身有缺陷；无论哪种，本批判都只能把"出处可核"列为无法核实。

### 图表几乎全部是他人图像的重印，不是作者的数据

10 张图里，Fig. 2A–D、Fig. 3A–E、Fig. 4A–E、Fig. 5、Fig. 6、Fig. 9A–H 等面板逐条注明 "Reprinted with the permission from Ref. . Copyright © ..."，只有 Fig. 1、Fig. 7、Fig. 8、Fig. 10 疑似作者自绘示意图。这本身是综述的常规做法，但带来两个方法学后果：其一，图像的采集参数、放大倍数、伪彩映射、是否经过非线性调整，均随原文而非随本文，读者无法用统一标准比较不同技术；其二，Fig. 4 的图注直接沿用了原研究的统计——"Data as shown as mean ± SD (n = 5). ∗P < 0.05 ... all compared with untreated cells"——把一个 n = 5 的细胞学比较放进综述图版，容易被读成"综述层面的证据"。综述在重印图注时应标明"数据来自原研究，本文未重新分析"，本文没有这句。

### Table 1 的字段设计与正文主张不匹配

Table 1 题为 "Fluorescent natural small molecules with pharmacological functions"，共约 10 行，列为化合物、来源、发射波长（nm）与药理作用。正文另设 "Fluorescence quantum yield" 与 "Stability" 两个小题，强调量子产率与光稳定性是评价可视化分子的核心指标；但表格里既没有激发波长、也没有量子产率、摩尔消光系数、光稳定性或任何细胞/在体验证结果。也就是说，作者认为重要的参数没有进入唯一的汇总表，表格承载的只是"某天然产物会发光 + 有药理活性"这类并列信息，无法支持"这些分子可用于活体成像"的判断。表内还有可核的疏漏：Hypericin 的来源写作 "Hyperforin perforatum"（应为 Hypericum perforatum），"Quaternary benzo" 一词未写完，多数发射波长给的是单一数值而非区间，个别（如 camptothecin 420 nm）缺少测量条件。

### "筛选流程"一节没有可复现的基准比较

"Process of fluorescent drug screening" 与 "Screening library of fluorescent molecules" 两节描述了从化合物库中挑选荧光探针的路径，并举 Zhu 等的抗疟靶点 FP-2 筛选为例（NP1024）。但全篇没有任何一张表或一段给出"筛选了多少化合物、命中率多少、假阳性如何排除、与已有探针相比灵敏度提高几倍"的定量比较。作为方法学综述，最有价值的部分恰恰是把不同探针的灵敏度、特异性、信噪比放在同一标尺上；本文以定性叙述代替了这层比较，读者拿不到可用来选型的参数。

### 证据类型被混在一处，读者难以分级

综述把三类完全不同的证据并列：一是技术原理与仪器参数（如 NIR-II 窗口 1000–1700 nm、穿透深度约 2 cm），二是单篇论文的细胞或小鼠实验（n = 5、n 未报告的成像图），三是临床或转化前景的推断（"potential for clinical application"）。三者混在同一段叙述中，且不标注证据来源的层级，读者无法区分"已被多组独立验证的参数"与"某一实验室一次展示的图像"。对一篇以"指导药物可视化设计"为目标的综述，这层分级本应是核心工作。

DeepSeek
