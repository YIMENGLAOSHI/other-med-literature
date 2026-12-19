# 以判别式与生成式人工智能优化 5′ UTR 提升 mRNA 翻译效率（*iScience*，2025）

证据基础：全文（*iScience*，2025；DOI: 10.1016/j.isci.2025.113544）

## 第一遍：数据切分、模型选择与实验单元

### 测试集参与了模型权重选择

STAR Methods 写得很清楚：先随机划分 10% 为测试集，其余按 80:20 分训练与验证；随后 "we randomly partitioned the training set and validation set, repetitively trained 10 models… These models were then ranked based on their performance on the test set and finally averaged their weights using a greedy algorithm"。用测试集给十个模型排序、再用排序结果决定集成权重，等于让测试集参与了模型选择，最终报告的 Spearman 0.878 必然是乐观偏倚的值。正确做法是用验证集排序、测试集只用于最终一次性评估；或者做嵌套交叉验证。文中的 "reaching up to 0.878" 也没有说明这是哪一个划分、哪一次运行的结果。

### 只做了一次随机划分，没有跨划分的稳定性

MPRA 文库内部有批次结构（不同文库、不同转换批次、不同测序泳道）。单个随机 10% 划分下，近邻序列可能同时落在训练与测试两侧，模型的表观性能会被抬高。全文没有重复划分的均值与区间，也没有按文库或批次做分组划分。Fig. 1B 的误差棒说明是 "standard deviation calculated from 10 experimental results"，但"10 次实验"指十次重训、十个随机种子还是十次评估，正文未定义。

### 跨数据集评估混用了不同的度量口径

Fig. 1D 的热图把五个数据集放在一起比较 Spearman 系数，但这五个数据集的读出根本不是同一个量：Sample 的是 mean ribosome loading，Cuperus 的是酵母生长速率（log2 growth rate），Zheng 的是荧光强度百分位（FACS-seq 排序），Cao 的是 Ribo-seq/RNA-seq 的 RPKM 比值。对分类型数据（Zheng）算连续值的 Spearman，对生长速率与 MRL 直接并列，等于假设这些量之间存在单调等价关系，而这一假设没有验证。Ribo-seq 数据集上所有方法都不相关，作者归因于 CDS 未受控，这个解释合理，但同一份热图里"酵母上好、Ribo-seq 上全线失效"两件事并列时，读者应当被告知哪一格才算真正的外部验证。

### 实验验证的 n 落在视野与孔上

Fig. 3B 的统计单位是"5 fields of view"，误差由同一培养皿内的五个视野算出；Fig. 3D、3E、3G 写 "4 samples per group"，但没有说这四个样本是四皿独立转染，还是同一皿分出的四份裂解液。转染效率在皿与皿之间波动很大，若四份样本来自同一次转染，则标准误被系统性低估，t 检验的 P 值（p<0.0001、p<0.001）不能按字面理解。此外 HEK293T 的荧光在转染后 24 h 测，HeLa 与 HUVEC 在 36 h 测，三个细胞系不在同一时间点比较，而"跨细胞系一致"正是作者用来支撑普适性的论据。

### 选的是预测增益最大的三条，验证因此带选择性

Methods 写 "Select the top 3 pairs of 5′ UTR sequences with the most increased MRL scores from the test set"，随后用这三对做湿实验。以预测增益排序取前三，等于把回归到均值最严重的样本挑出来验证，观测到的提升会系统性高于总体平均水平。公平的做法是从生成序列中随机抽若干条（或按预测增益分层抽样）做验证，并报告全部结果；退一步，也应在文中明确这是"最优情形"而非"平均表现"。全文没有给出预测增益与实测增益的对应关系（既无斜率也无相关），因此模型的定量准确性在湿实验层面并未被检验，只被检验了方向。

### 关键混淆没有被对照排除

生成序列的腺嘌呤含量从 17.1% 升到 41.4%（Fig. 2E）。富含 A 的 5′ UTR 本身就可能通过降低二级结构稳定性提高翻译起始，这意味着"模型学到的规则"与"简单的碱基组成偏移"在当前实验里无法区分。要排除这一解释，需要一条长度与 GC 含量匹配、但由随机突变生成的对照 UTR；文中没有这样的对照臂。同样，与人 α 珠蛋白 UTR 的比较只用了这一条公认序列，且质粒总长不同（784 bp 对 765 bp），单条对照不足以支撑"优于现有通用 UTR"这一较强表述。

DeepSeek
