# 整合异构体水平 eQTL 的条件基因关联框架 eDESE 发现精神分裂症新易感基因（*eLife*，2022）
证据基础：全文（*eLife*，2022；DOI: 10.7554/elife.70779，PMC 正文 HTML）

## 第一遍：方法与统计

### "739 个显著基因"的显著性阈值从未给出

结果写「the improved ECS identified 739 significant genes without conditioning on gene-expression profiles」，随后「205 significant genes out of the above 739 genes identified by eDESE:dist」，再往后是「391 genes for S-PrediXcan, 633 genes for eDESE:gene, and 854 genes for eDESE:isoform」。全文没有任何一处说明"significant"对应的是哪个 p 值阈值：是全基因组 Bonferroni（按约两万个基因算，约 2.5×10⁻⁶）？是按有效检验数校正？还是 0.05/基因数？三种做法给出的基因数会相差一个数量级。这一点之所以关键，是因为本文与 MAGMA 的 619 个基因、S-PrediXcan 的 391 个基因之间的比较，全部建立在"各自用自己的阈值判显著"之上；若各方法的阈值不同，"eDESE 识别得更少/更多"这一结论就没有可比性。方法一节写「for a given p-value cutoff, the significant genes were extracted and subjected to the conditional gene-based association analysis」，同样把 cut-off 留成了变量而没有赋值。

### "最优 c = 1.432"是一个调参得到的常数，而文中报告的类型 I 误差最高达名义值的 3 倍

本文的核心是"用新的卡方统计量相关矩阵控制类型 I 误差"，而这一矩阵里有一个自由指数 c。作者用网格搜索（c 从 1.00 到 2.00，步长 0.01）在 84 种情景下各取使 MLFC 最小的 c，再取平均得到 1.432。问题有三层。其一，c 是从模拟数据里调出来的，不是从理论推出的；作者在讨论里也承认「the optimal c value of the effective chi-squared test is still empirical」。其二，平均化意味着没有任何一个具体情景恰好被校准到名义水平：在 84 种情景里，某些情景的最优 c 会明显偏离 1.432。其三，实测结果本身就显示了这一点：Table 1 的类型 I 误差写着「controlled within 0% ~ 0.3% (on average <0.1%) according to the p-value threshold 0.001」——名义 α=0.001，实测最高 0.3%，也就是三倍膨胀，而文中用"controlled"一词概括。以三倍膨胀的检验去筛 739 个基因，假阳性数量不可忽略。

### 模拟次数被留成了占位符"t"

「Investigate the power and type I error of gene-level eQTLs and isoform-level eQTLs in gene-based association analysis」一节末尾写：「For each parameter setting, t (an integer) datasets were simulated, and the power and type I error were estimated by m/t, in which m was the number of datasets with significant p-values for testing δ」。这里 t 是一个未赋值的整数占位符，全文其他位置也没有给出这个数字。Table 1 中大量单元格写着 0（例如情景 1 的 AllVar、IsoeQTL、GeneQTL 均为 0），若 t=1000，0 表示"未观察到"，其 95% 置信上限约为 0.003；若 t=100，上限约为 0.03。不知道 t，就无法判断"类型 I 误差为 0"是校准良好还是模拟次数不足。同一篇文章为确定 c 用了 40,000 次模拟（「For a parameter setting, 40,000 datasets were simulated」），却在报告功效与类型 I 误差时没有写次数，这种不对称使最有说服力的一组数字反而无法核查。

### eQTL 的入选阈值过宽，且与关联分析共用同一批数据

作者在局限性中主动交代：「the gene-level and isoform-level eQTLs selected based on a lenient threshold (p-value < 0.01) to involve more eQTLs in the association analysis」。以 p<0.01 定义 cis-eQTL，意味着每个基因平均会带入若干假阳性变异—基因对；这些假阳性对不会引入表型信息，却会稀释真实信号，也可能因为与真实因果变异连锁而误把无关基因拉进显著列表。更根本的问题是数据来源：eQTL 来自 GTEx v8 的欧洲样本，GWAS 也来自欧洲样本，两者是独立个体，这一点没有问题；但"用 eQTL 把变异映射到基因"与"用同一套 GTEx 表达谱估计组织特异性"是同一批数据的两种用法，组织优化（五个脑区）与基因识别（854 个）因此不是相互独立的证据。一个更严格的设计应当把 eQTL 参考与组织优化分成两套数据，或在外部 eQTL 资源（如 PsychENCODE、BRAINCODE）中复现组织选择。

### Table 1 的"0"没有给置信区间，也没有说明多重比较的处理

Table 1 是三段式的大表：前三行是类型 I 误差，后九行是功效。类型 I 误差一栏在多数单元格里是 0，少数是 0.001–0.003。以二项分布计，要让 0 成为一个有意义的估计，模拟次数至少要上千；而表中没有任何一处给出"0/1000"这样的分数形式或置信区间。功效一栏则是 12 个情景 × 5 种映射策略，作者据此得出"isoform 水平优于 gene 水平"的结论。但这个结论的支撑是情景 7–12 中 IsoeQTL 与 GeneQTL 的对比（例如情景 9：0.704 对 0.659；情景 12：0.778 对 0.738），差距在 4–5 个百分点，而每种情景只做了一次设定下的模拟，没有给标准误。以这样的差距下"isoform-level eQTLs 更有力"的结论，需要报告差值的置信区间或重复模拟的变异程度。

### 无法核实（需补充材料）

"significant genes"所用的 p 值阈值与校正方式；模拟次数 t 的具体值；84 种情景下各自的最优 c 及其分布；Table 1 各单元格的模拟次数与置信区间；eQTL 的 p<0.01 阈值下每个基因带入的变异数分布；外部 eQTL 资源中的组织选择复现；Supplementary file 1a–1o 的具体内容；KGGSEE 平台中 eDESE 的版本与运行参数。以上正文均未提供，本批判无法核实。

DeepSeek
