# 负性记忆的泛化驱动心理困扰相关行为的发生（*Innovation*，2026）
证据基础：全文（*Innovation*，2026；DOI: 10.1016/j.xinn.2026.101306，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 泛化指数是一个比值，分母的变化会单独抬高它

全文的核心量化指标是「G index: % freezing in the G test divided by % freezing in the S test」。作者引入它的理由写得很清楚：「Since memory strength has an impact on the outcome of memory generalization test, we also calculated the generalization index (G index) ... to offer a more robust measure of memory generalization」。出发点是对的——泛化测试中的冻结水平确实受记忆强度影响，需要归一化。

但比值型指标有一个无法回避的性质：分子的任何上升与分母的任何下降，都会让它上升，而两者在生物学上完全不同。这在 CALI 那一组实验里直接构成了问题：「This manipulation altered the paradigm's outcome, leading to memory generalization while preventing memory strengthening (Figure 7K)」——同一句话里既说泛化升高又说强度下降，那么 G index 的升高有多少来自分子、多少来自分母，从比值本身无法判断。作者确实同时报告了 S test 与 G test 的原始冻结百分比（Fig. 7K 左），这是正确的做法；但在摘要与讨论中，结论一律以「generalization」表述，读者容易把比值的上升整体读成泛化的增强。规范的处理是对 G index 取对数后再比较（比值型指标通常呈对数正态），或改用协方差分析把 S test 的冻结水平作为协变量，直接检验「在同等强度下泛化是否更强」。

### 相关性分析把三个组的数据混在一起算，这是分组本身制造的假相关

支持「泛化而非强度与应激行为相关」的一条关键证据在补充材料：「in a subset of animals that underwent both memory and stress-related behavior assessments, we examined the correlations between memory performances and stress-related behaviors across the 1xTr, 2xTr same, and 2xTr altered groups. Our analysis revealed significant correlations between stress-related behaviors and indicators of memory generalization ... In contrast, no significant correlation was observed between stress-related behaviors and freezing levels during the memory strength test (Figure S1C)」。

把三个处理组的数据点合并在一个散点图里做相关，得到的系数主要反映组间均值差异，而不是个体层面的关联。具体到本文：2xTr altered 组同时具有最高的 G index 与最强的应激样行为，1xTr 与 2xTr same 组两者都低；只要这两组各自内部没有关联，合并后的相关也照样显著。这是典型的生态学谬误（把组间差异当作个体关联）。要证明个体层面的关联，应当在组内做相关，或做多层模型把组别作为随机截距；文中没有这样做。而「strength 与行为无相关」这一半结论更弱——它是一个零结果，没有等价性检验，也没有报告效应量与置信区间。

### c-FOS 网络用未校正的 Pearson 阈值建边，稠密网络很可能来自偶然

「Activation of the mPFC-to-BNST projection ...」一节的图注写：「network graphs derived from c-FOS mapping, with nodes representing each brain region (see Table S1 for the list), and the edges representing significant correlations (Pearson's p < 0.05; blue, negative correlation; red, positive correlation). n = 7–9 per group」。

这里有两个统计问题叠在一起。其一，用 p < 0.05 作为建边阈值，且样本量只有 7 到 9，相关系数的估计极不稳定——n = 8 时，r 的 95 % 置信区间宽度接近 1.2，换句话说「显著」与「不显著」之间的界线非常模糊。其二，多个脑区两两相关意味着上百次检验，文中没有任何多重比较校正。若 Table S1 列了 20 个脑区，就有 190 对相关，在纯噪声下按 0.05 的阈值也会出现约 9 到 10 条边；若列了 30 个，期望假边数接近 22 条。在这种条件下，「2xTr altered 组的网络更稠密」有可能只是该组样本的偶然波动。

更关键的是，BNST 被选为「top hub」的依据是「changes in the network global efficiency after isolating each node」。全局效率对边的数量与权重都敏感，在一个由未校正阈值构建的图上做节点剔除，得到的中枢排名稳定性极低。作者没有做任何重采样（bootstrap 或留一法）来检验这个排名是否稳定，也没有报告置换检验下观测网络的稠密度是否超出随机网络。

### 单细胞钙成像把细胞当作独立样本，自由度被系统性放大

「The mPFCBNST neuronal ensemble ...」一节的图注给出了惊人的细胞数：「2xTr same (6 animals; 804 cells for S test, 842 cells for G test) or 2xTr altered (9 animals; 810 cells for S test, 814 cells for G test)」，以及「373 cell pairs for S test, 514 cell pairs for G test」「616 cell pairs for S test, 749 cell pairs for G test」。

这些数字说明统计分析的单位是细胞或细胞对，而实验单位是动物——每组只有 6 只与 9 只。把同一只动物身上记录到的上百个细胞视为独立观测，会把自由度从个位数抬到三位数，p 值随之被严重低估。这在钙成像领域是公认的伪重复问题，标准做法是用分层模型或先按动物求均值再比较。文中报告的相关细胞对比例、聚类系数、以及不同细胞类别之间的重叠，都没有说明是否按动物聚合。

同一节还有两处需要交代而未交代的地方。随机森林分类器用「features extracted from Ca2+ activity recorded during the memory strength and generalization tests」去区分「low and high immobility levels」——「low/high」如何二分（中位数？三分位？）没有说明，6 到 9 只动物的样本量下训练一个随机森林，若不按动物做交叉验证，分类器的表现几乎必然高于机会水平。K-means 把神经元分成「strength cells」「generalization cells」「immobility cells」三类，聚类的 k 值如何确定、聚类在跨动物时是否稳定，也都没有报告。

### 抑制 ACC 到 BNST 的通路没有效果，这个阴性结论的样本量只有 5

Fig. 2 的图注写：「n = 7 (I) (mPFC-to-BNST), 8 (J) (LS-to-BNST), 5 (K) (ACC-to-BNST) per group」。正文据此下结论：「Suppression of the mPFCBNST, but not ACCBNST or LSBNST, neuronal activity significantly reduced freezing during the memory generalization test」。

用「未达显著」来论证「该通路不参与」，前提是有足够的检验效能。ACC 组每组 5 只，即便真实效应量与 mPFC 组相当，检出概率也相当低。作者没有给出任何先验效应量估计或效能计算，也没有报告 ACC 组的效应量与置信区间（若置信区间宽到涵盖 mPFC 组的效应，那么「not」这个断言就不成立）。这是把阴性结果当作特异性证据的常见做法，在本文的论证结构中却承担着「mPFC 而非其他上游」的关键区分功能。

### 行为学的 n 在各测验之间不齐，变异最大的指标反而样本最少

Fig. 1 图注写：「(D–G) and (I–L) n = 10–12 per group. (H and M) n = 4–8 per group」。H 与 M 是蔗糖偏好测验，也就是五个应激相关行为指标里个体差异通常最大的一个，却用了最小的样本量。

n = 4 到 8 的组间比较，在非参数或稳健性不足的参数检验下，一个离群点就足以翻转结论。文中没有说明为何蔗糖偏好组的样本量骤减（是否因为液体摄入量不达标而被剔除、剔除标准是什么），也没有对这个小样本指标做任何稳健性检验。同一节的图注还把蔗糖偏好标为「sucrose preference (DI)」——DI 在前文被定义为社交互动中的辨别指数（「time exploring the stranger mouse subtracted by time exploring the toy mouse as a fraction of total exploration time」），两个完全不同的量用了同一个缩写。

### 无法核实（需补充材料）

方法全部置于 method S1，正文看不到动物数量、随机化、盲法与伦理批件；c-FOS 网络所用脑区总数与边数、是否做多重比较校正；网络中枢排名的重采样稳定性；钙成像的统计单位与是否按动物聚合；随机森林的二分标准、交叉验证方式与特征数；K-means 的 k 值选择与聚类稳定性；ACC 组 5 只动物的效应量与置信区间；蔗糖偏好组样本量骤减的原因；G index 的分布形态与是否取对数。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
