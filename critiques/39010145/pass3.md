# PID 39010145 · 写作、报告规范与可复现性

## 评估管线的参数报告不完整

"全面评估 53 个管线"这样的工作，其可复现性高度依赖于**每个管线的精确参数**。本文在 Methods 中声明："Most parameters were set to default values"，统一参数为"SV length ≥ 30 bp、minimum supporting reads ≥ 2"。但这掩盖了一个关键问题：**不同 aligner 和不同 caller 的"默认值"差异极大**。例如，minimap2 默认的 `secondary=no` vs. `secondary=yes` 会显著影响 SV 检测结果；cuteSV 的 `min_sup` 默认值是 1，而 SVision 是 5；pbmm2 需要额外的参数来处理 PacBio CCS 和 CLR 的不同特征。本文没有给出每个管线的完整命令行——在 Supplementary Table S1 中虽然列出了 aligner 和 caller，但只有工具名和版本号，没有具体的调用参数。这使得同行无法精确复现评估结果。

## 模拟数据的生成参数

本文使用 VISOR v1.1 生成模拟 reads，使用了平台特定的误差模型（ONT10.4: nanore2023; ONT9.4: nanore2020; CLR: pacbio2016; CCS: pacbio2021）。但 VISOR 的模拟过程有大量可调参数——例如每个染色体的 SV 密度、不同类型 SV 的比例、插入序列的组成、read 长度分布的参数、error profile 的覆盖度——文中都没有报告。更关键的是，本文声明"模拟 reads 来自两个平台，平均 read lengths 为 8 kb"，但真实数据的 read 长度在 8–56 kb 之间（文中 Additional file 2: Table S3）。**模拟数据的 read 长度分布比真实数据短得多**，这会系统性地影响那些依赖长 read 的 SV 检测工具（如 DeBreak、SVision）的表现。

## 图表质量

### 图表标注不规范

全文的图表在标注上有以下几处不规范：

（1）**Fig. 1 的图例**：在标题中说"F1 measures...depicted for pipelines distinguished by different colored bars"，但图例中说颜色代表 "lra, minimap2, ngmlr, pbmm2, winnowmap" 五种 aligner。然而图中的每个 bar 是一个管线（aligner + caller 的组合），颜色代表 aligner。这种"颜色代表 aligner、bar 代表管线"的双重编码可能让读者困惑——特别是当作者在 Results 中讨论"caller 比 aligner 更重要"时，这个颜色编码实际上在视觉上把同一 aligner 的管线聚在了一起，可能微妙地引导读者产生"aligner 是主导因素"的印象，与文字结论形成张力。

（2）**Fig. 3 和 Fig. 4 的 SV 大小误差图**：作者将误差分为七个组（0, ±10, ±50, > 50），用堆叠柱状图展示。但图中没有 y 轴标注数值——只有颜色比例，而颜色的深浅在黑白打印时难以区分。此外，柱状图没有给出任何误差条或置信区间——这些比例来自多少个 SV ？样本量是多少？不同管线之间的差异是否显著？这些信息全部缺失。

（3）**Additional files 的编号和引用**：文中提及 "Additional file 1: Fig. S1–S24" 和 "Additional file 2: Table S1–S5"，但 "Additional file 3: Table S4"（DUP/INS 误分类数据）和 "Additional file 6: Review history" 在正文中的引用有时不一致——例如 Review history 在 Methods 开头被提到，但在正文多处引用 Additional file 的地方与 Review history 的关联不清晰。

## 术语不一致

### BND 与 TRA

本文在 Background 中区分了 BND（breakpoint）和 TRA（translocation）两种 SV 类型，但在 Results 中声明："Currently, many callers report translocations (TRA) in the form of breakpoints (BND), lacking complete TRA information. Therefore, referring to the work of Jiang et al. [11], we used the BND records in the VCF file, which might represent the TRA type." 这意味着**本文将 BND 记录当作 TRA 的代理指标**，但这个代理是否准确、是否会引入系统偏差——文中没有验证。如果某些 callers 将真正的 BND（不一定是 TRA）也报告为 BND 记录，那么 BND 代理的假设就不成立，BND/TRA 的评估结果就不可靠。

### DUP_INS

本文在模拟数据中引入了 DUP_INS 合并类型来处理 caller 的 DUP/INS 误分类。但这个合并只在模拟数据上做了——真实数据上没有 DUP/INV/TRA 的真值，所以真实数据上只分 DEL/INS。这种跨数据源的分类方案不一致，使得"模拟 vs. 真实"的 F1 score 比较变得更复杂。作者在 Results 中展示了"DUP_INS vs. 非 DUP_INS"的 Spearman 相关系数 R = 0.82，以此证明"相对性能不受 DUP/INS 误分类影响"。但 R = 0.82 并不是特别高——仍有约 33% 的排名方差不能用 DUP_INS 合并与否来解释。这部分方差来自哪里？作者没有进一步分析。

## 可复现性

### 代码与数据

本文在"Availability of data and materials"中声明：
- 代码托管在 GitHub（https://github.com/liuz-bio/SVPipelinesEvaluation.git），MIT 许可证；
- 原始数据存入 Zenodo（https://doi.org/10.5281/zenodo.11351869）。

这是一个好的开始——但论文的写作时间和 Zenodo 的 DOI 编号年份对不上（论文接收是 2024 年，Zenodo DOI 中的年份是 2021 ？——需要核实）。更关键的是，GitHub 仓库中是否包含了：
（a）53 个管线的完整命令行；
（b）VISOR 模拟数据的生成脚本；
（c）Truvari 的具体参数（包括 high-confidence region BED 文件的生成脚本）；
（d）MIER 计算用的 SURVIVOR 参数；
（e）所有 Supplementary Tables 和 Figures 的源数据。

如果这些关键可复现性文件缺失，那么"开源代码"的声称就只是一个空壳。

## 伦理声明

本文使用了已公开的人群测序数据（GIAB、HPRC、HGSV），声明"Not applicable"适用于伦理批准——这是合理的。但对于使用的这些公开数据，是否做了必要的数据访问合规性检查（例如是否属于受控访问数据）——文中没有提及。

## 版本与同行评审状态

本文档作为第三方批判写作，其依据是 PDF 抽全文本。批次清单的 metadata 中无 peer_reviewed 字段，因此无法核实该论文是否经过了正式的同行评审流程、接受的评审意见、或是否存在修订过程。仅能确认该论文在 Genome Biology（2024, vol. 25:188）上在线发表，属于开放获取期刊的研究论文。

DeepSeek
