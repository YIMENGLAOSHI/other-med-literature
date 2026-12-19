## 结论汇总

**归属仅到院系/医院级**

本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**三条核心问题**

1. **66 个 CRISPRi hit 在 day 7 中的复现率仅 21%，结果稳定性存疑（第一遍发现，最要害）**：作者声称 day 21 筛选得到 66 个显著 enhancer（FDR < 0.05），但"14 of 66 hits from the A375 day 21 screen were also enriched on day 7"。这个低重叠率的根本原因在于 CRISPRi 筛选在不同时间点有不同背景——day 7 可能捕捉到早期细胞状态改变，day 21 则混合了长期培养中的自发变异和背景扩增。作者用"MAGeCK-RRA 算法 + tiling sgRNA"试图减轻背景，但没有报告 day 7 筛选得到了多少显著 hit、这 14 个重叠 hit 和 52 个只在 day 21 显著的 hit 之间是否有系统性差异（如 DEL vs DUP 类型、细胞增殖速率）。如果大部分 hit 是 day 21 特有的，那么它们可能是培养诱导的假阳性而非真正的功能性 enhancer。

2. **患者样本中 E_349 仅 2/122（1.6%）突变、E_156 零突变，HRR 与实际患者突变率之间存在 10-30 倍差距（第二遍发现，重要）**：E_349 在 WGS HRR 分析中的 recurrence rate 是 30%（90/297），但作者用 Sanger 测序在 122 例患者中只找到 2 例有缺失或广泛突变。E_156 在 WGS 中属于 SV-HRR，但在 122 例中完全没有检出突变。这个巨大差距可能源于 Sanger 测序不能检出大片段缺失（DEL 是 E_349/E_156 的主要 HRR 类型），也可能源于作者只测序了 core region（~900 bp）而非完整 HRR 范围。作者没有解释这个比例差异，也没有在讨论中承认这一关键矛盾——如果最显著的两个 hit 在患者中突变率如此低，那么它们是否真的是"drivers"而非"passengers"？

3. **HiChIP 靶基因注释基于单一细胞系（A375），64/66 个 hit 无任何功能验证（第二遍发现，重要）**：66 个 hit 的 200 个 target genes 全部来自 A375 的 H3K27ac HiChIP data。作者自己在 E_349 案例中发现它 loop 到 MEF2A 而非设计的 IGF1R，说明 enhancer-promoter 配对具有高度细胞系依赖性。A375 是 BRAF V600E 阳性细胞系，其 3D 基因组组织与 BRAF 野生型（如 SK-MEL-2）、RAS 突变、NF1 突变或 Triple-WT 亚型的黑色素瘤细胞可能有显著差异。64 个 hit 没有任何功能验证——仅靠 HiChIP loops 不能证明它们的靶基因是什么、更不能证明它们在其他黑色素瘤亚型中同样重要。

**可信度评级与判断**

评级：**中**。判断：**可引用为"A375 细胞系中基于 CRISPRi 筛选和 HiChIP 鉴定的黑色素瘤增强子候选列表"，不可引用为"黑色素瘤驱动增强子的全面目录"或"可推广到所有黑色素瘤亚型的治疗靶点"。如需引用，只能写作"一项整合 297 例黑色素瘤 WGS、CRISPRi 筛选（A375 和 SK-MEL-2）和功能验证（E_349/MEF2A 和 E_156/PTEN）的研究报告了 66 个具有生长抑制潜力的增强子候选，但 day7/day21 复现率有限、患者样本中突变验证率低、HiChIP 靶基因注释仅基于 A375，结论需要进一步独立队列验证"。

理由：正向面——研究规模大（297 例 WGS、9981 sgRNA 库、完整的 CRISPRi→HiChIP→4C/3C→luciferase→knockout→CDX→患者样本验证链条），方法学规范（Manta+GRIDSS、fishHook、MAGeCK-RRA、HiChIP、FitHiChIP），数据存入 GEO/ICGC，伦理声明完整，作者明确承认了三个主要局限性（不同队列混合、A375 单一细胞系、day7/day21 低重叠）。负向面——(1) SV-HRR 阈值 ≥10 donors 是绝对数而非比例，跨三个异质性队列的假设前提有问题；(2) 筛选范围被限制在已知必需基因 1 Mb 内，天然有选择偏倚；(3) 两个 top hit 在患者中的突变验证率极低（2/122 和 0/122），与 WGS 中报告的 HRR 频率严重不符；(4) HiChIP 靶基因注释不能推广到其他细胞系；(5) 2/66 有功能验证，64/66 完全靠 HiChIP 推断。

**无法核实清单**

- 三个队列分别的 HRR 检出数量（合并 HRR 是否在每个队列中都存在）；
- SV-HRR 阈值 ≥10 donors 的敏感性分析结果；
- MAGeCK-RRA 在 enhancer level 的具体合并算法和 FDR 计算方法；
- day 7 筛选的显著 hit 数量及其与 66 个主要 hit 的完整重叠矩阵；
- 122 例患者的具体来源（是否包含三个 ICGC 队列、亚型分布）；
- E_349 和 E_156 测序的具体覆盖范围（是否完整覆盖 HRR 区域）；
- FitHiChIP 使用的具体参数（peak-based mode、q-value threshold）；
- 所有 survival analysis 的分组阈值、HR 值和 95% CI；
- CDX 实验中小鼠的随机化分配方法和 humane endpoint 标准；
- Fig. S2b 中 r > 0.9 的具体散点图（两组重复间的 sgRNA count 相关性）；
- GitHub 仓库的完整 URL（PDF 抽取中被截断）；
- WGS mutation calls 和 CRISPRi/HiChIP/4C data 的具体 accession numbers。

**最关键的三条修改建议**

1. **做队列敏感性分析并报告患者验证数据**：将三个 ICGC 队列分开分别检测 HRR，报告每个队列独有的和共有的 HRR；对 122 例患者使用 long-range PCR 或 NGS 测序完整覆盖 E_349 和 E_156 的 HRR 区域，同时用 array-CGH 或 WGS 检测大片段缺失——解释 Sanger 检测率与 WGS HRR 频率之间的巨大差距。如果 E_156 在患者中确实无突变，应讨论为什么一个在 A375 中功能显著的 enhancer 在患者中不是 driver。

2. **补做 SK-MEL-2 day21 筛选和更多细胞系的验证**：在 BRAF 野生型、RAS 突变、NF1 突变的黑色素瘤细胞系中重复 day21 CRISPRi 筛选，报告每个 hit 的复现情况；对至少 10 个 hit 在多个细胞系中做 enhancer perturbation 和 target gene expression 验证；将 "cell-type specific" 作为一个明确的分析维度，报告 66 个 hit 中通用的 vs 细胞系特有的子集。

3. **完整报告统计细节并开放代码**：报告所有生存分析的分组阈值、患者数、HR 和 CI；对 Western blot 做定量灰度分析并报告每个实验的 n 值和 t 统计量；在 GitHub 仓库中公开完整的 pipeline（包括 MAGeCK-RRA enhancer-level 脚本、FitHiChIP 参数、突变签名分析的 Palimpsest 配置）和 raw count matrices；补全所有 GEO/ICGC accession numbers。

DeepSeek
