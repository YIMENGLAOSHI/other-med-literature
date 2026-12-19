# 多种小鼠组织中 tRNA 转录组与翻译组的动态图谱（*Genomics, Proteomics & Bioinformatics*，2023）
证据基础：全文（*Genomics, Proteomics & Bioinformatics*，2023；DOI: 10.1016/j.gpb.2022.07.006，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **每组织两只小鼠，且两个重复无法区分组织与个体（第一遍发现，最要害）**：正文写"generated tRNA libraries for DM-tRNA-seq with two biological replicates"，三个组织共六个样本，却报了"Among the 224 detected tRNA isodecoders with unique sequences, 131 (58%) of them had significantly differential expression [false discovery rate (FDR) < 0.05] across the three tissues"。DESeq2 在每组两个样本时离散度只能靠跨基因收缩，FDR 偏乐观；更根本的是，两两比较无法估计个体间方差，若两只小鼠本身差异就大（品系、年龄、取材时段、禁食状态均未交代），131 个"差异表达"里有多少是组织效应无从判断。脑的可重复性差被作者一句"possibly reflecting the higher cell heterogeneity of the brain"带过，而它正是全文最要紧的混杂。

2. **核心机制是排除法的产物（第二遍发现，最要害）**：摘要与讨论把"组织特异 tRNA 表达源于转录后调控"当作结论，但全文没有测任何转录后机制——没有氨酰化水平、没有 tRNA 修饰测序、没有氨基酸浓度、没有合成酶活性、没有 tRNA 半衰期；支持它的"RNAPIII 占位在各组织间无差异"引自他人工作，本文未做 ChIP。"转录层面没有差异 + 同一氨基酸的 isodecoder 共表达 → 所以是转录后"这一推理在逻辑上成立，在证据上是空的，作者自己也只写到 hypothesis。

3. **两处关键结果与摘要的表述相反或不足（第一遍与第二遍发现，重要）**：`Fig. 5B` 明确写"the HTGs did not show the highest tAI values based on the tRNA pools of the same tissues. Instead, the tRNA pool of heart had the best adaptation with the HTGs of all tissues"，而摘要只说"tAI and TE are significantly correlated in the same tissues but not between tissues"；`Fig. 6B` 的三个相关里只有 heart 达到 P = 0.023，brain 为 0.067、testis 为 0.11，摘要却用复数"tissues"写成三个组织都成立。

**可信度评级与判断**

评级：**中低**。判断：**"用 DM-tRNA-seq 与 RiboTag-seq 在同一批小鼠组织上同时测 tRNA 池与翻译效率"这一数据组合有资源价值（GSA: CRA005907 与 BioCode: BT007304 均可检索），"反密码子层面的变异小于异构解码器层面、且小于随机置换"这一组观察（`Fig. 2C-D`、`Fig. 2G`）在方法上是干净的；但"组织特异的 tRNA 池不服务于组织特异的翻译"这一否定性结论，以及"差异源于转录后调控"这一机制主张，都超出了三个组织、两只小鼠、一个品系所能承载的范围。**

理由：这篇论文的技术路线选得好。DM-tRNA-seq 用 AlkB 去掉甲基化，绕开了 tRNA 反转录终止的老问题；RiboTag 用 RPL22-HA 拉取正在延伸的核糖体，避开了 Ribo-seq 难以区分起始与延伸的缺陷；两者用同一批组织，使 tRNA 池与翻译效率可以在同一个体、同一组织内配对。`Fig. 1C` 关于 mt-tRNA 占比的组织差异（心脏 64.4%、脑 38.9%、睾丸 11.1%）与能量需求的对应，是一个漂亮且可信的旁证。真正的问题集中在推断环节：把细胞组成差异读成组织调控、把置换检验的不显著读成"没有偏好"、把排除法读成机制。这些不是数据的问题，是结论尺度的问题。

**无法核实清单**

- 每只小鼠的周龄、体重、禁食状态与取材时段：未给，无法核实
- 三组织是否来自同一批小鼠、是否同批处理：未说明，无法核实
- 六个样本的测序深度与 tRNA 读段占比：仅知用 HiSeq X10 双端 150 bp，无法核实
- 被"唯一比对 + MAPQ > 10"过滤掉的读段比例及其按家族分布：未给，无法核实
- 224 个检出 isodecoder 相对 401 个注释基因的缺失是否随机：未评估，无法核实
- DESeq2 的版本、离散度估计方式与独立过滤策略：未给，无法核实
- 置换检验的随机种子与单尾/双尾设定：未给，无法核实
- 三个组织各自的 RiboTag IP 富集倍数：仅有 western blot，无法核实
- 是否使用外源 spike-in 校正样本间回收率：未使用，无法核实
- `Fig. 4H` 中随机 5% 基因与 HTG 的取样规模是否匹配：未说明，无法核实
- 细胞组成对 tRNA 定量的贡献：未用任何细胞类型数据校正，无法核实
- 任何转录后机制的实测（氨酰化、修饰、半衰期、氨基酸浓度）：未做，无法核实
- 动物总数、随机化与盲法：未报告，无法核实
- 资助来源与资助号：CRediT 里写有 Funding acquisition，全文无资助段落，无法核实
- 四个自定义指标的公式：HTML 中缺失，无法核实
- 独立评审意见与评审类型：正文无 Peer review 小节，无法核实
- 三个组织各自的测序深度与 tRNA 读段占比：仅知平台与读长，无法核实
- 每只小鼠的取材顺序与冻存间隔：未说明，无法核实

**最关键的三条修改建议**

1. 增加生物学重复并做方差分解：每组织至少四到六只小鼠，用混合效应模型把"组织"与"个体"分开，报告组织效应的效应量与置信区间；把脑的细胞异质性用细胞类型特异 marker 的表达或单细胞数据估计出来，作为协变量纳入模型，否则"组织特异"与"细胞组成特异"无法区分。
2. 给 tRNA 定量加内参：在文库制备前加入外源合成 tRNA 或已知比例的 spike-in，用其回收率校正每个样本的读段数；报告"唯一比对"与"多拷贝分配"两种策略的结果差异，证明 224 这个子集没有系统性丢失某些家族。同时把 IP 富集倍数与 input/IP 的 mRNA 回收率一并给出，TE 的绝对值才有意义。
3. 把结论收回到数据能支撑的范围：摘要改为"在这三个小鼠组织、每组织两只动物的数据中，未观察到 tRNA 池与本组织 HTG 密码子使用的优先匹配"，明确 `Fig. 5B` 的反例；把"mammals are not likely to regulate..."改为"本数据不支持……"；把"转录后调控"从结论降为讨论中的假说，并给出一条可证伪的预测（例如"若源于修饰，则抑制相应修饰酶应消除组织间差异"）。

DeepSeek
