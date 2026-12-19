# 尖吻蝮比较基因组揭示蛇类基因与基因组的演化轨迹（*Nature Communications*，2016）
证据基础：**非全文批判（仅摘要+元数据）**（DOI: 10.1038/ncomms13107）

## 第一遍：研究方法与统计

### "high-quality genome" 是自评词，装配与注释的质量指标一项未给

摘要的第一句成果陈述是"We report the high-quality genome of the five-pacer viper, Deinagkistrodon acutus"。基因组论文里"高质量"有公认的量化指标：组装连续性（contig/scaffold N50）、覆盖深度、染色体挂载率、BUSCO 完整度、重复序列比例、基因模型数。这两百词左右的摘要里一个数字都没有。读者因此无法判断这是一份染色体级别的组装，还是数千个片段构成的草图；而这个差别直接决定后续结构变异、性染色体与 TE 家族分析的可靠性。同样缺失的是个体信息：几条个体、来自哪个种群、有无凭证标本。

### 比较对象只有"其他代表性蛇与蜥蜴基因组"，数量与身份都没有

摘要写"comparative analyses with other representative snake and lizard genomes"，随后所有结论都以"lineage-specific"为单位。谱系比较的结论强度取决于采样：用了几个物种、覆盖哪些科、外群如何选取、是否包含其他蝮亚科成员，摘要一概未提。在没有物种清单与系统树拓扑的情况下，"谱系特异性扩张"这类表述无法被读者核验，也无法判断某一特征是新尖吻蝮独有、蝮亚科共有，还是蛇类共有。

### "适应性演化信号"没有给出检验方式、显著基因数与阈值

摘要写"We detect signatures of adaptive evolution in olfactory, venom and thermal-sensing genes"。在比较基因组学里，这句话对应的通常是分支—位点模型下的 dN/dS 检验、或基因家族扩张收缩分析，二者都需要报告检验的基因数、显著基因数、P 值与多重校正方式。摘要只给结论，不给任何计数。毒液基因尤其敏感：它们高度复制、多重家族、正选择信号密集，若不区分"基因家族扩张"与" codon 层面的正选择"，同一现象可以被两种完全不同的机制解释。

### "功能退化"与"约束松弛"是两个不同的统计量，被并列叙述

摘要同时出现两处表型丧失的陈述："functional degeneration of genes associated with vision and hearing"与"Lineage-specific relaxation of functional constraints on respective Hox and Tbx limb-patterning genes"。退化（假基因化、读码框破坏、保守外显子丢失）是序列层面可直接观察的事件；约束松弛（选择压力下降而序列仍完整）是模型推断的参数。两者的证据形态完全不同，摘要把它们放在同一段里，读者容易以为"视力与听力相关基因退化"与"肢体基因约束松弛"是同等强度的观察。实际上前者可以逐基因核对，后者依赖分支模型与物种采样。

### TE 与邻近基因的脑特异性表达是共现，不是调控证据

摘要写"many viper TEs show brain-specific gene expression along with their nearby genes"。这句话包含三层未被展开的推断：TE 本身有可测的转录本、这些转录本具有脑特异性、且其邻近基因也呈脑特异性。要支撑"along with"，至少需要组织谱的样本数、差异表达的阈值，以及一个富集检验（邻近 TE 的基因是否比随机基因更常呈脑特异性）。摘要用"many"来代替计数，也没有说明这是否只是"脑组织转录组里重复序列 reads 比例较高"的另一种说法。

### "至少三次重组抑制事件"是模型推断，方法未交代

摘要末句写"we infer that the ZW sex chromosome pair had undergone at least three recombination suppression events in the ancestor of advanced snakes"。"at least three"是一个从染色体级组装、同源区块与分化时间推算出来的层数，依赖的假设包括重组抑制的时序、性染色体 strata 的界定与化石/分子钟校准。摘要把这个结果作为"infer"呈现，动词选择是审慎的；但读者仍需要知道推断所依据的物种对数与校准点，否则无法判断"三次"是数据驱动的下界，还是模型设定下的产物。

### 无法核实（需补充材料）

组装连续性指标（N50、覆盖度、染色体挂载率）与 BUSCO 完整度；基因模型数与注释来源；比较所用蛇与蜥蜴物种清单及系统树；正选择检验的基因数与显著数；假基因化的判定标准；TE 家族分类与脑组织转录组的样本构成；性染色体 strata 的界定方法与分子钟校准点；样本凭证与采集许可——摘要均未提供，本批判无法核实。

DeepSeek
