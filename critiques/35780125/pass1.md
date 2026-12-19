# 抑制 LIN28B 通过解除翻译抑制使细胞对 p53 恢复性 PPI 治疗敏感（*Oncogenesis*，2022）
证据基础：全文（*Oncogenesis*，2022；DOI: 10.1038/s41389-022-00412-8，PMC 正文 HTML）

## 第一遍：统计方法与定量证据

### 只有一种检验，被用在所有类型的数据上

"Statistical analysis" 一节全文是："Statistical analyses were performed using GraphPad Prism 8 software. Unpaired t-tests were used to generate two-tailed p values and p < 0.05 indicated statistical significance."。一种检验覆盖了全部数据类型：两组 qPCR 比较、三组以上的处理比较、剂量—反应曲线、IC50 之间的比较，以及细胞系层面的相关性分析。前三类尚可用 t 检验勉强处理，后两类不行。Fig. 6B–6F 的四个面板全部是"相对细胞活力（或 IC50）与 LIN28B 蛋白水平的相关性"，相关分析需要给出相关系数、置信区间与样本量，而正文对此只有一句 "demonstrated the positive correlation between LIN28B expression level and cell viability under the treatment of p53–MDM2 PPI Nutlin3a and MI773 (Fig. 6B, C and E)"——没有 r，没有 P，没有参与分析的细胞系数目。用 t 检验去替代相关分析，等于放弃了对"相关有多强"的估计；而本文的落点恰恰是"LIN28B 可作为分层生物标志物"，这个落点完全依赖相关强度。分层标志物要用于临床，最低限度的报告是：在多少个独立样本上、用哪条截断值、灵敏度与特异度各是多少。这三项在正文里一项都没有出现。

### 蛋白印迹的结论全部建立在"代表性图像"上

几乎每一个关键的蛋白变化都用同一句式呈现："Representative western blots of p53 and LIN28B expression in A2780 and TOV-112D cells with LIN28B knockdown (shLIN28B) and overexpression (LIN28B) from three independent experiments"（Fig. 2A）、"Representative western blots of p53 in control (shCtrl) and LIN28B knockdown (shLIN28B) A2780 cells treated with cycloheximide"（Fig. 3A）。正文据此写 "LIN28B knockdown significantly increased p53 protein levels, while LIN28B overexpression led to a reduction of p53 protein expression"。"significantly" 一词在这里没有对应的统计：全文只有 Fig. 5E 给出过定量（"Listed numbers represent the relative expression of p53"），其余各图既没有灰度定量曲线，也没有重复间的均值与误差。三次独立实验的图像被挑出一张代表，读者无法判断另外两次是否一致。蛋白印迹是本文最核心的读数（p53 蛋白量、MDM2/MDM4 蛋白量、RPL26 蛋白量、剪切型 caspase-3），却是定量最薄的一类数据。

### "三次独立实验"与"两次"混用，且误差棒含义未定义

图注几乎一律写 "Representative data of three independent experiments (mean ± s.e.m.)"。SEM 是标准差除以样本量的平方根，在 n=3 时约为 SD 的 0.58 倍，视觉上会把离散度压小近一半；文中没有任何一处说明为何选 SEM 而非 SD。例外出现在 "Caspase-3/7 activity assay" 一节："Cells were plated in 96-well plates and four to six wells were assayed for each sample. Experiments were repeated twice."——其他实验都是三次，这里只有两次，而该实验正是 "let-7b mimic significantly augmented caspase-3/7 activity under camptothecin treatment" 这一"let-7 无关"论证的关键支撑（Supplementary Fig. 5A）。同一篇里 n 的口径不统一，读者无法判断哪些结论有三次独立重复、哪些只有两次。

### 29 株细胞系的相关系数没有出现

Fig. 2C 的图注是 "Correlation of LIN28B and p53 protein expression in ovarian cancer cell lines (n = 29) based on Supplementary Fig. 3 and our previous publication."。这里有三个问题。第一，29 个数据点中有一部分来自作者自己以前发表的论文，而不是本文重新测量的，把新旧两批蛋白印迹放在同一张相关图里，需要说明两批的定量方法是否一致、是否同一抗体、是否同一曝光线性范围，文中没有。第二，正文只写 "we observed a negative correlation between p53 and LIN28B protein expression"，没有 r 值、没有 P 值、没有拟合斜率。第三， melanoma 部分的表述是 "Similar trend of correlation was found in melanoma cell lines (Supplementary Fig. 1A)"——"trend"一词通常意味着未达显著，而它被用来支持同一个结论。对一篇要把 LIN28B 推向临床分层标志物的论文，这条相关性是全文最有转化价值的数据，却也是报告得最不完整的数据。

### IC50 的比较没有说明拟合模型

"Relative cell viability as determined by CCK8 in ocular melanoma cells treated by various concentrations of Nutlin3a and MI773"，随后 "The IC50 of each group was shown"（Fig. 6H）。方法节只写 "Cell viability was detected by CCK8 assay (C6030, New Cell & Molecular Biotech Co., Ltd)... The absorbance was determined at 450 nm by a microplate reader"。IC50 需要说明拟合模型（四参数 logistic？线性内插？）、浓度点数、每点复孔数与是否做技术重复平均后再拟合。Fig. 6H 的结论 "knockdown of LIN28B rendered LOXI cells sensitive to Nutlin3a treatment as exhibited by the remarkable reduction of IC50s" 只给了一个 IC50 数值的对比，没有置信区间，也没有说明两条曲线是否做过平行性检验。IC50 之间的差异若没有置信区间，无法判断是真实的敏感性改变还是拟合波动。

### 一次比较五个基因，多重性没有处理

Fig. 1A 的图注写 "qPCR of LIN28B, TP53, BAX, GADD45, and CDKN1A in control (siCtrl) and LIN28B knockdown (siLIN28B) A2780 cells... *p < 0.05. n.s. = not significant."。五个基因、五次两组比较，全部按单一的 p < 0.05 判定，没有 Bonferroni 或 FDR 校正。以五个检验计，族错误率约为 1-0.95⁵≈23%，也就是说在没有真实差异的情况下，五个基因里出现至少一个"显著"的概率接近四分之一。同一图注里 "n.s." 的使用也需要说明：不显著既可以来自无效应，也可以来自检验效能不足，而 n=3、SEM 很小的图上，"n.s." 与"无差异"是两件事。类似的多重比较还出现在 Fig. 6B–6F 的四组相关性与两组 IC50 比较中。

### 无法核实（需补充材料）

29 株细胞系相关分析的 r、P 与两批数据的一致性；四个相关性面板的样本量与统计量；各 IC50 的拟合模型与置信区间；蛋白印迹的灰度定量与三次重复的离散度；caspase-3/7 实验为何只有两次重复；Supplementary Table 1 中 A2780、TOV-112D、LOXI 等细胞系的 p53 状态——正文未提供，本批判无法核实。

DeepSeek
