# 预测疾病因果 miRNA 的计算模型（*Frontiers in Genetics*，2019）
证据基础：全文（*Frontiers in Genetics*，2019；DOI: 10.3389/fgene.2019.00935）

## 第二遍：证据强度与结论边界

### "因果"这个标签来自策展判断，而没有报告判断者之间的一致性

判定标准写得具体：候选记录须有 "gain-of-function and/or loss-of-function experiments on the given miRNAs"，实验须在 "cell line and/or disease animal model" 中进行，且排除"仅增强药效、对疾病本身无贡献"的关联。但执行层面只有一句 "causal associations are identified independently by different curators" 与 "one curator's results were double checked by another curator"，没有说明策展人数量、每人负责多少条记录、分歧率是多少、如何裁决。6,667 条标签是整篇论文的因变量，其可靠性若没有 Cohen's kappa 之类的量化，模型学到的可能只是某几位策展人的判断习惯。这一点比任何超参数都更影响结论的说服力。一个可参考的量级是：若两位策展人在 200 条随机记录上的 kappa 只有 0.6，那么 6,667 条标签中就有相当一部分是两人习惯差异的产物，而模型会把这种差异当作需要拟合的信号。

### 案例验证把本文自己定的标准放宽了一步

作者称 miR-498 与肝细胞癌的关联已被 Zhang et al.（2019）验证，并写 "the modulation of the miRNA has a clear effect on disease progression in disease animal model"。但同一段对那篇文献的描述是 "miR-498 was significantly downregulated in liver cancer patient tissues, and the overexpression of miR-498 markedly inhibited liver cancer cell proliferation, migration, and invasion"，全部是细胞与组织层面的读数，没有任何动物模型。这与本文自己列出的第 2 条标准（"cell line and/or disease animal model"）并不冲突，却与"在疾病动物模型中"这一表述不符。判据在验证环节被口头放宽，是评估这类预测工作时要特别注意的地方。两处"验证"还有共同的弱点：它们都是"模型排第一、文献随后出现"的单点确认，没有任何一处报告该疾病下第二名到第十名是否也有文献支持，因此无法区分"排序准确"与"热门 miRNA 恰好在任何疾病里都容易命中"。

### 分数全部远离 1，排名之间的差值也没有稳定性分析

Table 1 中，心肌梗死排名第一的 hsa-mir-155 得分是 0.2429，第二 0.1909，第三 0.1660，第五 0.1578。作者在前文写 "The closer the score is to 1, the more likely the miRNA is causal for the disease"，但所有候选都落在 0.1–0.25 的窄区间内，说明这个分数既不是概率，也没有可用的绝对阈值。更要紧的是，前五名之间的差只有 0.03–0.05，作者没有做 bootstrap 或重复划分下的排名稳定性检验，读者无法判断"第一名"与"第五名"是否只是噪声排序。若在十次随机划分下第一名平均落到第三、四位，那么"MDCAP 预测 hsa-mir-155 为 MI 首位"这一叙述就不成立，而 Table 1 的呈现方式默认了排序是确定的。一个成本很低的替代做法是在补充材料里给出十次重复下的排名分布（如中位数与四分位），这比再增加一次交叉验证更有信息量。

### 预测空间被限定在已进入网络的 616 个 miRNA，作者自己承认了

讨论中有一段坦白："the prediction space for miRNAs was limited to the existed miRNAs in the miRNA matrix ... which limited the predictive model to the miRNAs included in the causal miRNA–disease association dataset"。这等于承认模型无法为新发现的 miRNA 打分，也无法为新定义的疾病打分，只能补全已有节点之间的缺口。而论文的定位是预测"novel causal miRNA–disease associations"，读者容易把它理解为可以发现全新的因果关系。把适用边界写清楚是对的，但摘要与标题都未体现这一限制，两者的落差需要在使用时自行补上。这一限制还有一个不易察觉的后果：由于 miRNA 必须在训练集中出现过，模型对"研究较少的疾病"实际上只能复用少数几个已报道的 miRNA，预测的多样性远低于表面上的 616×440。

### 用"家族成员数"与"pre-miRNA 内 SNP 数"代表保守性，构念效度有限

作者写 "we used the number of miRNA family members and the number of SNP sites harbored in miRNA precursors to represent miRNA conservation"。家族成员数是旁系同源的计数，反映的是基因家族的扩张历史；前体区 SNP 数则同时受前体长度、测序深度、dbSNP 收录偏倚与人群构成影响，且它与"序列保守"在方向上只是间接相关。真正的保守性度量是 phyloP、PhastCons 或多物种比对的分值。因此"cdn 与保守性相关，故因果 miRNA 更可能是功能重要的"这一推论，建立在两个代理变量之上，其中至少一个的测量误差未被讨论。作者也未控制 miRNA 前体的长度：长前体自然容纳更多 SNP，若不做长度归一，负相关有一部分只是长度效应。

### 四组 AUC 并列，且都没有区间估计

摘要只给两个数（0.928 独立测试、0.925 十折交叉验证），Results 又补出四个均值（十次重复的 0.930 与 0.927，五折重复的 0.932 与 0.922）。六个数之间最大差 0.01，而每一个都没有 95% 置信区间、没有标准差。在测试集规模有限、正例被筛过的条件下，0.922 与 0.932 之间的差距很可能完全落在抽样波动之内。作者用 "overall reliable prediction accuracy" 概括，读者却无法判断这个模型的性能区间到底有多宽，也无法判断五折与十折之间的差异是否值得解释。六个数之间的最大差只有 0.01，在正例规模有限、且测试集已被筛过的条件下，这一差距很可能完全落在抽样波动之内，但作者没有给出任何可以判断这一点的区间。

### 两个成功案例无法支撑"模型可靠"这个判断

案例部分报告了两件事：MDCAP 给心肌梗死排第一的是 hsa-mir-155，随后有一篇 2019 年的文献支持；给 hsa-mir-498 排第一的疾病是肝细胞癌，同样有一篇 2019 年的文献支持。两次命中都被写成"验证"，但分母从未出现：模型为每个疾病输出了多少个候选、前多少名被查过、总共查了几个疾病。在数千个候选对里挑两个事后被文献支持的例子，属于典型的确认性举例，无法换算成精确率。要支持"可靠"，需要的是对一批预测做系统的文献追踪，并报告命中率随时间的变化；否则任何能排出一个第一名列表的算法都能通过这种检验。

### 无法核实（需补充材料）

策展人数量、分工与分歧率；6,667 条标签的第三方复核结果；top-k 预测的系统性文献追踪；bootstrap 或重复划分下的排名稳定性；AUC 的置信区间与标准差；五折与十折差异的统计检验；保守性代理变量的效度分析；为新 miRNA 或新疾病打分的扩展实验——正文与两个补充文件均未提供，本批判无法核实。

DeepSeek
