# 多组学与单细胞分析鉴定动脉粥样硬化中的焦亡相关基因与亚型（*Scientific Reports*，2025）
证据基础：全文（*Scientific Reports*，2025；DOI: 10.1038/s41598-025-04398-2，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **诊断性能的证据是循环的：五个基因在 GSE100927 上选出，同一份数据又被称作「internal validation」（第一遍发现，最要害）**：「We first performed an internal validation using the GSE100927 dataset to evaluate the diagnostic performance of the five key genes.」这份数据同时承担了差异表达、LASSO、机器学习排序与 ROC 计算四件事，AUC 必然接近上界。真正的外部数据 GSE120521 只有四例患者，且比较的是同一斑块内的稳定区与不稳定区——所有样本都是病人，AUC 的分母里没有健康对照，回答的是斑块异质性而非疾病诊断。全文因此没有任何一次独立的「AS 对健康」验证，而摘要写的是「demonstrated robust diagnostic potential in internal and external datasets」。与此并列的报告缺陷是：全文没有出现一个 AUC 数值、置信区间或 cutoff。

2. **亚型的「发现」是聚类算法的必然输出，且被赋予了从未测量的生物学含义（第一遍发现，最要害）**：先用五个核心基因对 AS 样本做层次聚类得到两类，再比较这五个基因在两类间的差异，报告「All five key PRGs were significantly upregulated in Cluster 2 compared to Cluster 1 (P < 0.001)」。以输入特征为判据去检验分组，等于用定义证明定理。摘要进一步写「Cluster 2 characterized by elevated macrophage pyroptosis」，而全文对人类样本的测量只有表达量与 CIBERSORT 去卷积比例，没有 GSDMD 剪切、caspase-1 活性、IL-1β/IL-18 分泌或 LDH 释放中的任何一项；焦亡作为细胞死亡表型从未被观测。两个亚型也没有在任何独立队列复现，没有临床结局对应。

3. **方法自洽性与统计可行性同时出问题：36 个交集基因只有约 1.5 倍富集，n = 3 的 Mann-Whitney 报不出 P < 0.05（第一遍与第二遍共同发现，重要）**：554 个差异基因与 886 个 GeneCards 焦亡基因取交集得 36 个，按独立假设的期望约 24.5 个，文中既无富集倍数也无置换检验；886 这个规模本身说明集合边界近乎「泛炎症基因」，这解释了富集结果为何全落在 NOD 样受体与 Toll 样受体这类一般炎症通路上。统计节写「Mann-Whitney U test was used for n ≤ 5」，但 3 对 3 时该检验的双侧最小 p 值为 0.1，而 Fig. 6B–C 与 6I–K 恰是 n = 3 却报告 P < 0.05。此外动物实验用 Apoe−/− 高脂饲料对野生型普通饲料，基因型与饮食完全混杂。

**可信度评级与判断**

评级：**中低**。判断：**需修正后引用；如需引用，只能这样写：该研究通过公共转录组数据的二次分析，筛出 36 个与焦亡基因集重叠的 AS 差异基因，并以 PPI、LASSO 与多模型排序收敛到 TREM2、TNF、MMP9、IL1B、CASP1 五个基因；在 ox-LDL 负荷的 THP-1 细胞中敲低 TREM2 可减少脂滴蓄积与 NLRP3/GSDMD 通路标志物，在 Apoe−/− 高脂饲料小鼠主动脉中 Trem2 表达升高。上述结果不支持「五基因可用于 AS 诊断」，也不支持「TREM2 是焦亡导致斑块不稳定」的因果结论。**

理由：本文的工程量大、环节多，从差异分析、富集、PPI、cytoHubba 四算法、LASSO、96 个机器学习模型到免疫浸润、一致性聚类、单细胞定位，再到体内外验证，是一条完整的「生信加实验」链条，且作者在讨论中确实承认了两条关键限制——「GSE120521 and GSE159677, which consist of only four and three patients」「the reliance on publicly available datasets may introduce selection bias」。这种自我陈述值得肯定。

但链条的每一环都偏松：交集法的富集倍数与随机期望接近，筛选五步全在同一矩阵内做减法且无稳定性检验，聚类与差异检验共用同一组基因，诊断验证缺独立对照，动物模型混杂两个变量，体外只有一条 siRNA。任何一环单独出现都可以通过补实验修正，但六环同时偏松时，最终那个「五个核心基因」的结论就无法承担摘要赋予它的重量。给「中低」而非「低」，是因为 TREM2 这条线有相对独立的三层证据（公共数据中的表达升高、单细胞中巨噬/单核细胞的特异定位、体外敲低后的表型改变），方向一致且与既有文献不冲突；这部分可以作为假说引用，但必须剥掉「诊断」与「亚型」两层外壳。

**无法核实清单**

- 五个核心基因的 AUC 数值、95 % 置信区间、cutoff、敏感度与特异度；
- 554 个 DEG 与 886 个 PRG 的超几何检验 p 值与富集倍数；
- GeneCards 的检索词与相关性评分阈值（886 个基因如何选出）；
- 96 个机器学习模型的算法清单、超参数、重采样方案与随机种子；
- 「in 23 of these models」的含义与 Supplementary Fig. 2 的具体指标；
- ConsensusClusterPlus 的 k 值选择统计量与两个亚型的稳定性；
- CIBERSORT 的拟合优度与置换 p 值；
- GSE120521 四位患者的取样点数与配对结构；
- TNF 在 AC 中低于 PA 却仍列入五基因特征的处理依据；
- GSDMD-N、Caspase-1 p20、NLRP3、IL-1β 四种抗体的货号与稀释比；
- 每组动物数、随机化与盲法安排；
- R 及各 R 包版本、预处理矩阵与筛选脚本。

**最关键的三条修改建议**

1. 重做诊断验证：在一个从未参与筛选的独立队列上（健康对照与 AS 患者，而非斑块分区）报告五基因的 AUC、95 % 置信区间与预设 cutoff，并明确说明 cutoff 是预先设定还是从曲线选取；若找不到这样的队列，摘要与结论中的「diagnostic potential」应整体删除，改为「候选标志物，尚未验证」。
2. 拆开亚型与循环：把聚类改为基于全转录组的无监督分型（五基因只用于事后标注，不参与分组），在 GSE120521 或独立队列中复现两个亚型，并给出与临床变量（他汀使用、斑块分期、症状）的关联；删除「elevated macrophage pyroptosis」这类未经测量的表型断言，改为「焦亡相关基因表达升高」。
3. 补齐因果与合规：动物实验加入 Apoe−/− 普通饲料组与野生型高脂组以拆开基因型与饮食；体外增加第二条 siRNA、TREM2 回补实验与 NLRP3 抑制剂对照；按 ARRIVE 补写随机化、盲法、样本量依据与排除标准；补全四种 Western blot 抗体与免疫荧光抗体的货号稀释比；把预处理矩阵、筛选脚本与模型参数存入仓库。

DeepSeek
