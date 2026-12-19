# IL-21R-STAT3 信号启动子宫组织驻留 NK 细胞的分化程序以支持妊娠（*Nature Communications*，2023）
证据基础：全文（*Nature Communications*，2023；DOI: 10.1038/s41467-023-42990-0）

## 第一遍：研究方法与统计

### 样本量事前没有估算，而多数 p 值贴在 0.05 边上

"Statistical and reproducibility"一节写得很干脆："No statistical method was used to predetermine sample size and no data were excluded from the analyses."对一项涉及多组比较、组织学定量与生存类终点的动物研究，这句话意味着每组动物数是按可得性而非按预期效应量决定的。与之相配的是一串贴着显著线的小 p 值：Fig. 1c 的 *P=0.0155；Fig. 4e 的 *P=0.0483 与 *P=0.0152；Fig. 4f 的 *P=0.0258 与 *P=0.0377；Fig. 4g 的 *P=0.0348 与 *P=0.0316；Fig. 7d 的 *P=0.0260 与 *P=0.0379；Fig. 7g 的 *P=0.0355；Fig. 7h 的 *P=0.0134 与 *P=0.0323；Fig. 7j 的 *P=0.0280 与 *P=0.0432。

这些比较的分组规模多在 4 至 5 只。在没有事前效应量假设的情况下，0.02 至 0.05 区间的 p 值对分组构成的微小变化极其敏感：换一只动物、换一次门控，结论可能翻转。文中没有任何一处报告效应量与置信区间，读者无法判断这些差异的绝对幅度，也无法判断它们是否能被独立重复。

### 只有一种检验，被用在了所有设计上

"Statistical and reproducibility"给出的方法只有一句："Differences between two groups were determined by two-sided unpaired Student's t-test using Prism 7 software (GraphPad)."但全文的设计远不止两组：Fig. 1c 是五个时点（virgin、gd6.5、gd8.5、gd11.5、gd15.5）之间的比较；Fig. 4a 是四个时点、四个亚群；Fig. 4h 是三个处理条件乘四个亚群；Fig. 6b、6d、6e 各是三组（三个交配组合）；Fig. 7d、7g、7h、7j 各是三组。

多组设计用两两 t 检验，且未声明任何多重比较校正，第一类错误会随比较次数累加。图注也确实透出这种累加：Fig. 1c 图注连列九个小 p 值，Fig. 7d 连列四个，彼此之间没有说明是哪几对比较、是否属于事先设定的对比。读者看到的是"某处与某处不同"，而不是一个可控的族错误率。

### 多个终点的统计单位其实是个位数

三处图注暴露了伪重复（pseudoreplication）。Fig. 6g 写"n = 19 and 15 per group; **P = 0.0018. Each data point represents the mean of five measurements in an implantation site"；Fig. 6h 写"n = 15 per group"，同样注明每个点是"an implantation site"内五次测量的均值。这意味着每组实际只有三到四个着床位点，而着床位点又嵌套在为数不多的孕鼠体内。以位点为独立单位做 t 检验，会把"位点内测量误差"当成生物学变异，p 值随之被系统性压低。

同样的结构出现在 Fig. 6e：新生鼠体重"n = 35, 33, and 26 per group"，而幼仔是按窝聚集的，同一窝幼仔共享母体基因型、子宫环境与哺乳条件；以幼仔为单位做组间检验，等于把窝内相关当成独立信息。到单细胞层面，Fig. 5k 的图注直接把细胞数写成样本量："n = 3816, 2733, 321, 392, 296, 292, 252, 185, 1181, 874, 730, 435, 1036, and 555 per group"——模块评分的组间比较以细胞为重复，显著性因此主要反映细胞数量而非生物学重复。

### 单细胞差异分析以细胞为单位，且阈值极宽

Fig. 5i 的图注写明火山图阈值："differentially expressed genes (log2 fold change > 0.25 and P-value < 0.05)"。0.25 的 log2 倍数变化约合 1.19 倍，p 值未经多重校正；在数千个细胞上做这样的检验，几乎任何基因都能"显著"。全文未见 pseudobulk 聚合，也未按样本（小鼠）为单位做配对比较，因此 Fig. 5i 与 Fig. 5j 的 GO 富集无法区分"处理效应"与"细胞组成差异 + 大样本量"。

作者在讨论 Fig. 5k 时其实意识到组成差异的贡献，写道"the overall change might also be partly attributed to altered cell composition"，但这一认识没有反映到统计层面：既然承认组成改变，就应当用按样本聚合的表达矩阵或纳入组成比例的模型，而不是继续以单个细胞为重复。

### 聚类与轨迹的两处自相矛盾

Fig. 2b 把 4594 个 trNK 细胞分成六个亚群，方法节只写用 Louvain 算法配合 FindClusters，未给分辨率参数，未做聚类数稳健性检验，也没有给出亚群注释依据的标记基因。随后作者用一步操作把六个亚群两两对应："when this characteristic was disregarded, these Mki67+ subgroups were found to bear a resemblance to the remaining Mki67− subgroups"——即先剔除增殖相关基因，再观察到 Mki67+ 与 Mki67− 亚群相似，然后据此把它们归为同一分化阶段。相似性是剔除基因的直接结果，这一步不构成独立证据。

第二处矛盾在轨迹分析。正文写"the Mki67+ trNK#1 subgroup exhibited a more differentiated state compared to the trNK#1 subgroup"，紧接着写"Nevertheless, due to their presence in virgin mice, they were collectively referred to as virginal trNK"。伪时间给出了一个方向，作者用另一条理由（来自处女鼠）覆盖了它，并把两个处于不同伪时间位置的亚群合并命名。命名一旦合并，后续所有"virginal 到 differentiating 到 terminal"的组间比较都建立在一个与自身轨迹输出相冲突的分组之上。

### 无法核实（需补充材料）

各组动物数的设定依据与剔除记录；Fig. 6g、6h 中着床位点所属孕鼠数与每鼠位点数；Fig. 6e 的窝数与窝内幼仔数；单细胞数据的 pseudobulk 或按样本聚合结果；Louvain 分辨率参数与聚类数稳健性；bulk RNA-seq 的差异基因列表与 FDR；随机化与盲法在具体实验中的执行方式。以上均未提供，本批判无法核实。

DeepSeek
