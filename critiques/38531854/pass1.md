# 机器学习精确预测相分离关键残基（*Nature Communications*，2024）
证据基础：全文（*Nature Communications*，2024；DOI: 10.1038/s41467-024-46901-9）

## 第一遍：研究方法与统计

### "关键残基"是模型对自身打分做差分得到的，基准只报了召回

关键残基的判定流程是：以 20 个氨基酸为窗口逐段删除，用 PSPHunter 重算每个删除体的相分离概率，偏离平均者视为关键残基，连续者合并为关键区域（Methods"Key residue detection"与"Key region detection"节）。这意味着被检验的对象与被用来检验的工具是同一个模型，关键残基是"模型最敏感的位置"，而不是"实验上最影响相分离的位置"。与 PhaSePro 的比对给出"reproduced 105 out of 144 known phase-separating regions"，即 72.9% 的召回，但全文没有报告每个蛋白平均预测出多少个关键区域、精确率是多少、假阳性率是多少。若平均每个蛋白预测出四五个区域，105/144 的召回完全可以与大量误报并存。

### "独立测试集"与模型选择共用同一批正样本

Methods 写明：正样本经 30% 去冗余后为 379（MixPS488）、172（MixPS237）、135（hPS167）；负样本从 nonPS16851 与 non-hPS5754 中等量随机抽取，"This iterative process was repeated 100 times"，正负合并后按 70/30 分为训练与独立测试，最终性能取 100 套数据的平均。问题是：特征数（123 选 60）、算法（RF）、集成策略（直接合并）这三项选择，都是在这同一批重采样划分上比较出来的（Fig. 1b–d），随后又在同一批划分的 30% 上报告"独立测试"性能。这是模型选择与性能评估共用数据，不是独立验证；嵌套交叉验证或完全外部的基准集都没有做。

### 负样本按"单结构域"筛，分类器可能只学会了识别无序区

负样本的构造是"we extracted single-domain proteins from background proteins ... utilizing PfamScan against the Pfam-A database"，再以 0.3 的序列一致性阈值去冗余，得 16851 个。而正样本是相分离支架蛋白，以长无序区与低复杂度序列为主。于是正负两集在"是否含长 IDR"这一维度上系统可分，而 IDR 含量本身就是一个极强的判别特征。全文没有训练一个只用无序性（如 PLAAC 分数）作输入的对照模型，因此无法判断 AUC 0.936 中有多少来自"识别无序蛋白"，多少来自作者主张的"多功能特征融合"。

### 0.82 这个阈值是在测试集上挑的，随后被当作固定标准去定义 898 个蛋白

"we optimized the threshold of PSPHunter score by independent testing ... a PSPHunter score cutoff of 0.82 was proper, as its corresponding specificity was ..."，据此得 PSProteome = 898。紧接着，Fig. 4 的关键区域全景、Fig. 5 的疾病关联与突变效应，全部建立在这 898 个蛋白之上。阈值既被数据挑选、又被同一批数据下游使用，下游的比例（如"nearly 80% of phase-separating proteins are disease-related"）因此不是无偏估计。灵敏度、精确率与阈值三者应当同时报告，并由独立的阳性集确认。

### n = 3 的秩检验给出 P<0.0001，说明统计单元不是实验

Fig. 3i 与 Fig. 6d–h 的图注都写"one-sided Wilcoxon test, ****P < 0.0001 ... n = 3"。三对三的秩和检验，其最小单侧 P 值在 0.05 量级，无法达到 10⁻⁴。能达到这一量级的只有一种情况：统计单元是斑点或细胞（每组数百个），而 n = 3 指的是三次实验。把同一皿、同一批转染下的数百个斑点当作独立观测，是典型的伪重复，会人为压低标准误。Fig. 2e 的 n = 3 同样可疑——图注另写"we quenched three spots for statistical analysis of droplet properties"，即每个蛋白只有三个液滴被定量。

### 两套关键区域的选取规则同时存在

"Key region detection"一节先写"we have set an empirical parameter, selecting 20-40 top-ranked key residues as candidates, aligning with 1-2 times the truncated unit"，随后又写"we kept the top 1% of the total number of residues when the sequence length is greater than 2000, 2% when ... 1000-2000, 4% when ... 500-1000, and 5% when ... less than 500"。对一条 600 氨基酸的蛋白，5% 是 30 个残基，恰好落在 20–40 之内，两套规则在中等长度上大致重合；但对长度 2000 以上的蛋白，1% 是 20 个以上，两条规则会给出不同的候选集。阈值如何最终生效，正文没有交代，这直接影响到与 PhaSePro 的比对结果。

### 突变效应模块没有独立的实验基准

36,413 个错义突变（33,729 个致病、2,684 个中性）来自 HuVarBase，全部用"引入突变—重算分数"的方式打分（ΔPSPHunter score）。实验校准只有 GATA3 一个蛋白；文中提到的 HOXD13（丙氨酸替换）、OCT4（电荷残基替换）、DDX4（F68A）与作者自己既往的 OCT4、SOX2、RYBP 截短实验，都属于已有文献的事后对照，其中三项出自同一课题组的前作。一个覆盖三万多个变异的打分器，其刻度（Δ 分数对应多少饱和浓度变化或多少 FRAP 恢复率变化）没有任何一处被标定。

### 无法核实（需补充材料）

每个蛋白预测出的关键区域数量与精确率；关键区域长度分布与假阳性率的估计；只用无序性特征的对照模型性能；0.82 阈值下的灵敏度与精确率；100 次重采样的随机种子与"平均性能"的汇总方式；图 3i、6d–h 中实际参与检验的斑点/细胞数；GATA3 322–327 与 88–93 两段的选取依据；Δ分数与实验测得的饱和浓度之间的对应关系——正文与所列补充材料均未给出，本批判无法核实。

DeepSeek
