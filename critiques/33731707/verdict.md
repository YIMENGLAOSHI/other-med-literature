# PEDF 通过抑制淋巴管生成阻断鼻咽癌淋巴转移（*Cell Death & Disease*，2021）
证据基础：全文（*Cell Death & Disease*，2021；DOI: 10.1038/s41419-021-03583-1）

## 结论汇总

**三条核心问题**

1. **动物模型 n=5/group，Fisher 精确检验单侧 p=0.048，刚好过线且 post-hoc power 仅 0.30（第一遍发现，最要害）**：4/5 vs 0/5 的分类结果（p<0.05）在 n=5 两组下的统计功效极低。更严重的是，所有体外实验的独立生物重复数在图注和 Methods 里都未报告——读者无法判断 CCK8、transwell、成管、凋亡等实验的 SD 值是否基于独立生物重复还是技术重复。

2. **患者生存分析中 PEDF positive 比例仅 8.9%（15/168），post-hoc power 不足以检测到 effect（第二遍发现，重要）**：作者诚实承认"There was no significant correlation between PEDF and patient outcomes"并归因为"PEDF positive 比例低 + NPC 5-year survival 高（69%）"——这是正确的解释，也说明 168 例样本不足以检测 PEDF 对生存的真实影响。但作者没有报告 post-hoc power 或讨论生存分析的"neutral"实际上是数据不足的表现。

3. **"first time discovery"的宣称未通过系统性文献检索验证（第二遍发现，重要）**：Introduction 里列出的 endogenous lymphangiogenesis inhibitors 包含 endostatin、TSP-1、sVEGFR-2、kallistatin、MMP——但没有 PEDF。作者声称"no one has studied its relationship with lymphangiogenesis"需要经过系统性检索（PubMed/Web of Science）来确认，而不是基于作者自己熟悉的文献范围。

**可信度评级与判断**

评级：**中**。判断：**可作为 PEDF 在 NPC 中作用的探索性报告引用，不可作为"PEDF 是新的 lymphangiogenesis inhibitor"的定论引用；如需引用，只能写作"本研究在 NPC 组织中观察到 PEDF 低表达与 LVD 负相关，在 hLECs 中发现 PEDF 抑制增殖/迁移/成管，在 S18 细胞的裸鼠转移模型中 4/5 PEDF 组无转移，但 n=5/group 统计功效不足、'first time'宣称未经系统文献验证"。**

理由：正向面——本文整合了组织相关性（22 例 NPC tissue microarray）、细胞水平（hLECs 和 4 株 NPC 细胞系）、动物水平（n=5 裸鼠 popliteal 淋巴结转移模型）和分子机制（NF-κB 通路下调 VEGF-C）四层证据，PEDF 在 hLECs 上对增殖/迁移/成管/凋亡的多表型影响和 NF-κB rescue 实验构成了相对完整的体外机制链条。负向面——动物模型 n=5 的统计功效严重不足、生存分析因样本量小而 neutral、"first time"宣称未经系统文献检索、多个关键参数（PEDF cutoff、rPEDF 浓度依据、细胞系生物学特征）未报告。Cell Death & Disease 接受这种探索性研究，但其结论需要更大样本量的体外独立复现和动物模型重复才能稳固。

**归属仅到院系/医院级**

本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**无法核实清单**

- 所有体外实验的独立生物重复数（n 值）和统计报告；
- 动物实验 n=5 的 post-hoc power 分析和 Fisher 精确检验具体 p 值；
- 22 例 NPC 样本 Spearman correlation 的 post-hoc power 计算；
- PEDF positive/negative 分类的 cutoff 值和 ROC 曲线分析；
- rPEDF 浓度（320/640/1280 nM）选择的依据和 dose-response 实验数据；
- S18、S26、5–8 F、6–10B 四株 NPC 细胞系的来源、EBV 状态、EMT 状态、转移部位；
- 动物实验使用 foot-pad 接种而非鼻咽原位的具体理由；
- NF-κB 通路中除 VEGF-C 外其他被 PEDF 调控的淋巴管相关基因（FGF-2、HGF、PDGF-A）的检测；
- 患者样本和动物实验的具体伦理批号；
- 全部 raw data（Western blot、IHC、ELISA、动物 individual 数据点）的存放位置；
- "PEDF 是第一个 lymphangiogenesis inhibitor"这一宣称的系统性文献检索依据——文中引用"no one has studied its relationship with lymphangiogenesis"但未给出检索范围和关键词。

**最关键的三条修改建议**

1. **补充所有实验的独立生物重复数和统计报告**：在 Methods 里明确每个体外实验做了几次独立生物重复、每次重复的 n 值；在所有图注里统一加上 n=X，并报告 effect size（Cohen's d）和多重比较校正方式。动物实验考虑增加样本量到 n=8–10/group，或承认 n=5 的局限性。

2. **诚实处理"first time"宣称**：要么做一次系统性的 PEDF + lymphangiogenesis 文献检索来确认这确实是首次，要么把"first time"降级为"to our knowledge, the first study to show PEDF inhibits lymphangiogenesis in NPC context"。同时把生存分析的 neutral 结果放在更显著的位置，说明这是样本量不足的表现而非 PEDF 对生存真的无影响。

3. **在分子机制部分做更系统的下游基因检测**：既然 PEDF 抑制 NF-κB 通路，就应该同时测 VEGF-C 和其他 NF-κB 调控的淋巴管相关基因（FGF-2、HGF、PDGF-A、IGF、MMPs），来判断 PEDF 的 anti-lymphangiogenic 效应是否主要通过 VEGF-C。如果其他基因也受影响，"dual effect"模型需要修正。

DeepSeek
