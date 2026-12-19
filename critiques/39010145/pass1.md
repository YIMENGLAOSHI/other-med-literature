# PID 39010145 · 研究方法与统计

## 模拟数据的真实性限制了评估的外部效度

本文以"全面评估第三代测序数据的 SV 检测管线"为定位，其评估框架的核心基石之一是 **VISOR 工具生成的模拟数据**。模拟数据在 SV 评估研究中不可或缺——因为真实数据缺乏全基因组范围的真值（ground truth）——但模拟数据的**真实性边界**直接决定了评估结论的外推性。

**模拟 SV 的来源与局限性**：本文使用的 20,541 个模拟 SV 来自两个公共数据库：dbVAR 的 CHM1（nstd137）和 KWS1（nstd106）。CHM1 是葡萄胎样本，代表半合子的人类基因组；KWS1 是科威特人男性样本。从 dbVAR 获取的这些 SV 是**经过注释但未经验证**的条目——它们本身可能包含假阳性（因为 dbVAR 的条目来自不同研究的不同检测方法）。更重要的是，本文**没有报告模拟 SV 的等位基因频率分布**：真实群体中的 SV 等位基因频率呈高度偏态分布（大部分为稀有变异），而 dbVAR 中的条目往往更偏向于常见 SV。如果模拟 SV 中稀有变异的比例被显著压低，那些"对稀有变异不敏感"的管线在模拟数据上的排名就会虚高。

**模拟 reads 的误差模型**：本文使用 VISOR 的 LASeR 模块生成 reads，平台参数来自 Visor v1.1 的默认设置（ONT10.4: nanore2023; ONT9.4: nanore2020; CLR: pacbio2016; CCS: pacbio2021）。这些"默认误差模型"是各平台发布初期基于少数样本建立的，此后各平台的化学、酶学和测序质量都有重大升级。PacBio CLR 的错误率从 2016 年的 ~15% 下降到 2021 年的 ~6%，Nanopore R9 到 R10.4 的升级使错误率从 ~10% 降到 ~3%。用旧模型模拟新平台的 reads，**评估结果系统性偏向那些"对高错误率鲁棒"的管线**，而不反映当前真实数据上的表现。

**模拟 vs. 真实数据的性能差异**：本文在 Results 中报告了一个有趣的现象："真实数据上的性能比模拟数据上低约 10%"。但作者没有深入讨论这个差异的来源——到底是因为真实数据的 SV 结构更复杂（复合 SV、嵌套 SV）、还是真实数据的测序质量不稳定、还是模拟的真值本身就有偏差。这个差异的来源不明意味着**模拟数据上的排名不能直接推广到真实数据**，但作者在讨论部分仍然基于模拟排名给出了"管线使用建议"。

## 评估指标体系的内在矛盾

### F1 聚合方式的模糊性

本文在 Results 中频繁使用"aggregated F1 measure"来给管线排序。这个聚合值的计算方式在 Methods 中被描述为"aggregating F1 scores across different SV types (DEL, INS, INV, DUP, BND)"。但**如何聚合？是简单平均、加权平均、还是某种 min-max 归一化后再平均？** Methods 部分没有给出公式。如果是简单平均，INV 和 BND 这类在真实样本中比例极低的 SV 类型会被赋予与 DEL/INS 相同的权重，这显然不合理。如果是按类型比例加权，则权重应来自真实数据，但文中没有说明权重来源。

### MIER 作为 genotyping 性能指标的合理性

本文引入了 Mendelian Inheritance Error Rate（MIER）作为基因分型准确度的补充指标。MIER 的计算基于"父母-孩子"三人组中 SV 的传递规律。但 MIER 有一个根本局限性：**它只能检测到"与孟德尔定律矛盾"的错误，而无法检测到"违反但恰好也以合理模式传递"的错误**。例如，如果一个假阳性的 DEL 恰好也在孩子中被调用（即使不存在），那么三人组的传递模式仍符合孟德尔定律，MIER 不会报告错误。更重要的是，**MIER 的计算需要三联家庭数据**，而本文使用的家庭数据（HG002/3/4 和 HG005/6/7）只有两套三联、覆盖的平台也不完全相同。样本量非常有限，MIER 值的置信区间必然很宽。

## 真实数据基准的覆盖不完整

### 缺失的 SV 类型

本文在真实数据部分明确声明："no benchmarking was conducted for duplications, inversions, or translocations for real samples"。也就是说，**真实数据评估只覆盖了 DEL 和 INS 两种类型**。但这四种类型——尤其是 DUP 和 INV——在人类基因组中占所有 SV 的相当比例（根据 1000 Genomes Project Phase 3 数据，DUP 约占 15%，INV 约占 5%）。那些在真实数据上评估的管线，其"DUP/INV/TRA 检测能力"完全是基于模拟数据推断的。作者在 Discussion 中承认了这一限制："Due to the lack of benchmark datasets for DUP, INV, and TRA in real data, evaluating pipeline performance for these SV types only based on simulated data may introduce bias"，但这个限制并没有在结论部分的"管线推荐"中得到任何反映。

### 参考基因组版本的不一致

本文使用 GRCh38 作为模拟数据的参考基因组，真实数据中 HG002 的基准来自 GIAB，但 GIAB 2020 版本使用的是 GRCh37（hs37d5），**必须通过 LiftOver 转换到 GRCh38**。LiftOver 转换在 SV 位点上并不总是精确的——特别是涉及到长序列插入、复杂重排的 SV。转换过程可能导致：（a）部分 SV 丢失（转换失败）；（b）SV 边界偏移；（c）假阳性转换（一个位点在 GRCh37 中存在但在 GRCh38 中被映射到不同位置）。本文报告 LiftOver 后 HG002 有 5418 DEL 和 7266 INS，但原始 GIAB 数据有多少、LiftOver 的保留率是多少、转换误差率是多少——这些关键数字全文未报告。

## 合并策略的统计显著性检验问题

本文在 Results "Pipeline results merging to improve performance" 一节中比较了单管线和合并管线的性能差异，并使用 Mann–Whitney U 检验来判断显著性。但 Mann–Whitney U 检验的前提是**两组独立样本**。而本文的合并管线是**来自同一批 41 个管线的子集**——合并管线和单管线之间并非独立，因为合并管线的分子来自被比较的那批单管线。这种依赖关系会导致 Mann–Whitney U 检验的 p 值偏低（假阳性率升高）。正确的做法是使用**配对非参数检验**（如 Wilcoxon signed-rank test）或**置换检验**（permutation test）来处理这种嵌套依赖关系。

## 无法核实清单

- VISOR 模拟数据的等位基因频率分布是否与真实群体一致；
- LiftOver 转换后的 SV 保留率和边界偏移率；
- 模拟 reads 使用的误差模型版本与当前平台实际误差率的差异；
- MIER 值的置信区间宽度和统计显著性判断的阈值；
- "aggregated F1 measure"的具体计算公式和加权方案。

DeepSeek
