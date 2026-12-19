# 海马组织转录组全关联研究与阿尔茨海默病神经生物学通路分析（*PLoS Genetics*，2021）
证据基础：全文（*PLoS Genetics*，2021；DOI: 10.1371/journal.pgen.1009363）

## 结论汇总

**三条核心问题**

1. **111 个 GTEx 样本训练出 15,017 个（94.9%）基因的表达预测模型，这个比例异常偏高，可能源于过拟合或显著性定义过宽（第一遍发现，最要害）**：111 样本对 elastic-net 正则化来说，在每个基因可能有数千个 SNP 的搜索空间里，nested cross validation 的结果极容易过拟合。"平均 Pearson r > 0.1 且 FWE 校正 p < 3.16×10⁻⁶"这个显著性定义中 r > 0.1 的阈值低到几乎任何基因都能满足，而 94.9% 的成功率意味着模型实质上是在对 GTEx 的 111 样本做噪声拟合。TWAS 结果完全建立在这 15,017 个有"显著"模型的基因之上——如果模型质量有问题，下游的所有 TWAS 关联都不可靠。

2. **发现 GWAS（n=455,258）与复制 GWAS（n=63,926）样本量差 7 倍，加上 replication 阈值设为 p < 0.05（nominal 而非 FDR），66.7% 的"复现率"被严重高估（第一遍发现，重要）**：replication 只有 discovery 样本量的 14%，病例数只有 30.6%，统计功效极低。在 nominal p < 0.05 阈值下，任何随机方向一致的关联都可能被误判为"复现"。如果使用严格的 FDR < 0.05，真正复现的只有 23/54（42.6%）——作者应该报告这个数字而非 36/54。

3. **Median-based mediation analysis 使用横向数据声称"海马体积介导基因表达对 AD 的效应"，但横向数据无法区分 X→M→Y 与 Y→M→X 或 M→X→Y 的方向性（第二遍发现，重要）**：AD 导致海马萎缩、海马萎缩导致基因表达变化（而非反过来）是完全合理的 alternative 模型。作者没有做任何方向性验证（如孟德尔随机化、时序数据），却用"mediation"这个暗示因果方向的术语。QPCTL 和 ERCC2 的 mediation 证据层级需要大幅降级。

**可信度评级与判断**

评级：**中**。判断：**可作为 AD-海马 TWAS 的探索性报告引用，不可作为"24 个海马特异 AD 基因是 causal"的定论引用；如需引用，只能写作"本研究在 GTEx 111 个海马样本上训练了 15,017 个基因的表达预测模型，在 discovery GWAS（455,258 个体）中找到 54 个显著关联基因，其中 36 个在 replication GWAS（63,926 个体）中达到 nominal p < 0.05 复现。FOCUS fine-mapping 优先了 24 个，含 APOE 和 PTPN9/PCDHA4"。**

理由：正向面——这是第一篇专门聚焦海马组织的 AD-TWAS（而非整合全脑），111 样本虽然偏小但已经是 GTEx 中较大的单组织样本量之一，发现了 APOE 以外的候选基因并做了 FOCUS fine-mapping 和 neuroimaging 验证（ADNI），数据可得性声明相对完整。负向面——94.9% 预测模型成功率异常高提示过拟合、replication GWAS 的功效严重不足、"novel"基因的宣称缺乏系统性排除、mediation 的因果推断超出横向数据能支撑的范围。作为 2021 年的 TWAS 研究，本文的样本量和方法学参数（elastic-net 的 alpha/lambda、cis-window 大小、LD reference 来源）透明度不够，影响独立复现。

**归属仅到院系/医院级**

本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**无法核实清单**

- elastic-net 模型的 alpha 和 lambda 参数、嵌套交叉验证的 fold 数和 split 比例；
- 每个基因 cis-window 的大小和定义；
- GTEx 111 个样本的种族、性别、年龄、疾病状态分布；
- FOCUS fine-mapping 使用的 LD reference 数据集来源；
- replication GWAS 的 36 个复现基因在 FDR < 0.05 下的实际数量；
- 24 个海马 TWAS 基因在 amygdala、caudate、nucleus accumbens、putamen 四个组织中的交叉显著性量化；
- 排除 AD-by-proxy 个体后的 sensitivity analysis 结果；
- GWAS meta-analysis 的项目间 heterogeneity 评估（I² 统计量、fixed vs random effect）；
- S-PrediXcan 使用的 PGC-ALZ/IGAP summary statistics 的具体下载日期和版本；
- QPCTL 和 ERCC2 的 mediation analysis 使用的 ADNI 样本量、协变量和 bootstrap 参数；
- Novel gene 定义的系统性文献回顾方法和 54 个基因在已发表 AD-TWAS 中的交叉检查结果——正文中只给出了"A POE showed PTPN9 and PCDHA4 were not reported"但未说明 POE 的定义；
- 全部原始数据和代码的可访问性——GTEx 数据需 dbGaP 申请，ADNI 数据需 LONI 申请，GWAS summary 需向各项目组申请。

**最关键的三条修改建议**

1. **诚实报告 111 样本的局限性并使用更合适的预测模型阈值**：把"94.9% 基因有显著模型"的高成功率放回小样本背景下重新解释——要么降低模型选择阈值并只保留 Pearson r > 0.5 的模型用于 downstream TWAS，要么在 Results 开头就诚实地说"我们的 111 样本训练的模型可能过拟合，结果需要在独立的海马组织 eQTL 数据（如 Braineac 或 DLPFC）上验证"。

2. **在 replication 结果中同时报告 nominal 和 FDR 校正两个版本**：不要只报 36/54 = 66.7% 的复现率而不说明 FDR 校正后只有 23/54 = 42.6%，更不要忽略 discovery 和 replication 样本量差 7 倍这个关键事实。把"复现"改为"在 nominal p < 0.05 下 36 个基因方向一致"并诚实讨论 replication 统计功效不足。

3. **对 mediation 分析做方向性验证并降级因果语言**：要么加入孟德尔随机化（MedGen Mediation Analysis 框架可以处理）或纵向脑体积变化数据来验证方向性，要么把"hippocampal volume mediated the effect"改为"consistent with a model where hippocampal volume is on the pathway from gene expression to AD diagnosis"。

DeepSeek
