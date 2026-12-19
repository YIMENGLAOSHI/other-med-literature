# 用 FIND 模型在人类近期适应背景下区分变异的有害性与性状调节效应（*Genome Biology*，2025）
证据基础：全文（*Genome Biology*，2025；DOI: 10.1186/s13059-025-03843-9，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **训练先验与全基因组先验错配，导致临床解读那一节的数字不可信（第一遍发现，最要害）**：训练集是"approximately two million variants, ensuring a balanced representation across four distinct categories"，四类各占四分之一；而全基因组里 F 与 N 占绝大多数、D 与 I 稀少。模型在平衡先验下输出概率，作者直接转成 PHRED 并在 8.6 亿个 SNV 上打分，没有做任何校准。后果在 `Fig. 6A` 集中爆发："in our analysis of 1,078,756 VUSs recorded in ClinVar (2023–12–30 version), 78% were identified by FIND as deleterious"。近八成 VUS 被判有害，与临床遗传学"多数 VUS 最终归为良性"的经验相反；作者把这一偏差归给 ClinVar 标签滞后，却没有排除先验错配这一更简单的解释。

2. **训练标签的生成假设与论文主张自相矛盾（第一遍发现，最要害）**：`GWAS causal variant fine-mapping` 一节写 FINEMAP"with assumption that there is a single causal variant within each LD block"。而全文的立论恰恰是"复杂位点的多重因果普遍存在、LD 污染使精细定位困难"。用单因果假设给 class I 打标签，会把同一 LD 块里其余真实因果变异排除、把搭车变异误标为因果；作者在局限里承认"the inclusion of non-causal GWAS variants in the FIND_I category"，但没有量化这一噪声对模型判别力的影响。

3. **验证链有若干处自我指涉与不可比（第一遍与第二遍发现，重要）**：用 DDAF 与 FST 验证由 DAF 定义的类别（`Fig. 4A-B`），属于同义反复；把十七种工具的 PHRED 分数放进同一张热图比较（`Fig. 3A`），而各家 PHRED 的基线不同；用"44 个致病 + 58 个良性"算出的 AUPR 0.906 与 AUROC 0.882（`Fig. 3F`）没有置信区间；十七种工具中有 Eigen、ReMM 等本身就是 FIND 的输入特征，性能优势里有相当部分是"把对手的答案当输入"。

**可信度评级与判断**

评级：**中低**。判断：**"把变异按适应谱分成四类、并把 GWAS 因果变异作为其中一类的正样本"这个建模思路有新意，工程实现也完整（289 或 906 个特征、1.2 TB 注释、8.6 亿个 SNV 打分、公开门户与 Zenodo 存档）；但"FIND 优于现有全基因组方法"这一核心主张，目前只有部分支持（在非编码致病变异的小样本上强，在跨人群与四分类必要性上弱），而"可用于 VUS 重分类"这一句在 78% 这个数字面前站不住。**

理由：这篇论文的长处在于数据工程与开放性。4,134 套 GWAS 汇总统计、七类注释来源、五个功能组共两百余个基础特征、TabNet 的注意力机制、SHAP 归因、GitHub 与 Zenodo 双存档、在线查询门户——这套基础设施的完成度在变异打分工具里属于上游。讨论里的自我批评也写得实在，三条局限（deleteriousness 不等于 pathogenicity、标签有 ascertainment error、训练以欧洲人群为主）都点在要害上。但模型论文的评价标准最终落在"分数能不能用"上，而本文最容易被误用的地方恰恰是临床应用：一个在平衡先验下训练的模型，输出的四类概率不能直接当作"该变异属于有害类的概率"。这一层如果不校正，`Fig. 6` 的所有重分类数字都只是模型内部一致性的展示，不是临床证据。

**无法核实清单**

- 模型训练所用特征数究竟是 289 还是 906：正文两处不一致，无法核实
- 十折交叉验证的划分方式（按变异随机还是按 LD 块/染色体）：未说明，无法核实
- 测试集与训练集的去重规则（按 ID、按位置还是按 LD 块）：仅一句"had not been encountered in prior training processes"，无法核实
- TabNet 的超参数与其他化设置：正文未集中列出，无法核实
- 模型输出的概率是否做过先验校正或等渗回归校准：未做，无法核实
- 78% VUS 判为有害这一结果在按先验重加权后的变化：未做敏感性分析，无法核实
- FINEMAP 单因果假设对 class I 标签噪声的定量影响：未评估，无法核实
- `Fig. 3F` 中 44/58 与 43/58 两组数据集的 AUROC 置信区间：未给，无法核实
- 十七种工具之间的 DeLong 检验或配对比较：未做，无法核实
- 去掉 Eigen、ReMM、CADD 类输入特征后的消融性能：未做，无法核实
- "四分类优于二分类 + DAF 分层"的直接对照：未做，无法核实
- HAQER 与 HAR 分析是否按变异类型分层、是否用匹配对照区：未做，无法核实
- 跨人群测试中 EAS 与 AFR 正样本（GWAS Catalog 显著变异）的因果性：未验证，无法核实
- `Fig. 3E` 各测试组的实际变异数：图注未给，无法核实
- 独立评审意见与评审类型：正文无 Peer review 小节，无法核实
- `Background` 与讨论中被截断的两句原文：HTML 缺失，无法核实

**最关键的三条修改建议**

1. 做校准，并把校准写进结果：给出可靠性图（reliability diagram）与 Brier 分数，报告按全基因组先验重加权后的四类后验；在 `Fig. 6` 的 VUS 重分类中同时给出"原始预测比例"与"先验校正后比例"两套数字。若 78% 在校正后大幅下降，摘要里"reclassifying variants of unknown significance"的表述必须相应改写。
2. 消除训练标签的自相矛盾：把 FINEMAP 的单因果假设改为多因果（susieR 或 FINEMAP 的多因果模式），或至少给出单因果与多因果两套标签训练出的模型对比；同时做消融实验，把 Eigen、ReMM、CADD 类既有权重分数从特征集中移除，证明 FIND 的提升不是"信息叠加"。
3. 把验证做成独立的：用不依赖 DAF 的指标（功能实验、独立队列表型、ClinGen 的三星证据）验证四类划分；给小样本 AUROC/AUPR 补自助法置信区间与工具间 DeLong 检验；统一 PHRED 的可比性说明，或在比较判别力时一律改用同一批样本上的 AUROC；查明 289 与 906 的差异并在正文中只保留一个定义。

**归属仅到院系/医院级**。本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

DeepSeek
