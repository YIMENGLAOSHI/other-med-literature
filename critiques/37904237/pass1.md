# 黑色素瘤细胞中增强子破坏景观与功能筛选（*Genome Biology*，2023）
证据基础：全文（*Genome Biology*，2023；24:248；DOI: 10.1186/s13059-023-03087-5）

## 第一遍：研究方法与统计

### 三个队列的混合使 HRR 检测的前提假设受损

297 例 WGS 来自三个 ICGC 队列：MELA-AU（183 例，澳洲黑色素瘤）、SKCM-US（38 例，美国皮肤黑色素瘤）、SKCA-BR（76 例，巴西黏膜/肢端黑色素瘤）。作者承认不同队列包含不同亚型和人群背景"may confound the identification of true HRR"，但 HRR 检测方法（fishHook Gamma-Poisson 模型）假设所有样本的突变过程同质——至少在协变量校正后应该如此。然而皮肤型和黏膜/肢端型黑色素瘤的突变签名差异显著（BRAF 突变率不同、黏膜型常有 KIT 突变），作者只用了 NHEK 角质形成细胞的染色质可及性、ChromHMM 和 DNA 复制时间作为协变量校正 SNV HRR，没有按肿瘤亚型或 BRAF 突变状态分层分析 SV-HRR。合并分析可能稀释黏膜型特有的增强子 HRR，也可能让皮肤型的高频 HRR 在合并队列中因样本量优势被过度富集。

### SV-HRR 的阈值设定缺乏依据

SV-HRR 检测用滑窗策略：10 kb 窗口、2 kb 步长（DEL/DUP），窗口内至少 4 例、合并后总 recurrence ≥10 例。这个"≥10 donor"阈值是固定数而非基于样本量比例——SKCM-US 只有 38 例，若某 HRR 在 10/38 (26.3%) 中出现，在 38 例队列中已经很显著；但同样的 10 例在 MELA-AU 的 183 例中只占 5.5%。作者没有解释为什么不用比例阈值或泊松分布的显著性检验来定义 SV-HRR 的显著性，而是直接采用绝对数量。这可能意味着 SKCM-US 中小队列的 HRR 被低估，MELA-AU 中大队列的 HRR 被高估。

### 增强子区域定义与 sgRNA 设计的偏倚

从 4645 个 HRR-associated enhancers 中，作者挑选了 665 个做 CRISPRi 筛选——选择标准是"同时有 H3K27ac 和 H3K4me1 信号、且在 190 个 essential 基因的 1 Mb 范围内"。这两个限制条件直接把筛选范围收缩到了"与已知黑色素瘤必需基因相关"的区域——意味着如果存在一个不靠近任何已知必需基因的功能性增强子，它必然被跳过。此外，作者用 FlashFry 为每个 enhancer core region 选"best sgRNA in each bin"，每 bin 100 bp——这个 bin 大小的选择依据不明，且 CRISPRi 对增强子的抑制效率依赖于 sgRNA 在区域内的位置（需要覆盖足够多的增强子活性中心），只用每 bin 一个"best"的 tiling 策略可能遗漏某些 enhancer 的活性位点。

### MAGeCK-RRA 在 enhancer level 分析中的适用性

CRISPRi 筛选的 hit 定义在 "enhancer level"（66 significant enhancers，FDR < 0.05），使用 tiling sgRNAs 合并单个 enhancer 的信号。MAGeCK-RRA 原本是为基因水平设计的（每个基因对应一组 sgRNAs），作者在这里适配到 enhancer level——需要把同一个 enhancer 下所有 sgRNA 的 counts 合并或联合检验。Methods 没有详细说明具体的合并策略：是对各 sgRNA 的 z-score 取平均？还是用 WSA 或其他方法？FDR < 0.05 是基于什么分布计算的？这些方法学细节直接影响 66 个 hit 的可靠性。

### 关键数字的内部一致性

摘要写"66 significant hits which could have tumor-suppressive roles"，正文 Fig. 2c 图注也写"66 significant enhancers with FDR < 0.05"。但作者在 day 21 筛选中明确说"14 of 66 hits from the A375 day 21 screen were also enriched on day 7"，重叠率只有 21%。这个低重叠率本身是合理的（不同时间点筛选有不同背景），但作者没有讨论 day 7 和 day 21 的结果能否互相验证，而是分别报告。更关键的是，66 个 hit 中有多少在 day 7 和 SK-MEL-2 筛选中都能复现？这个复现率决定了 66 个 hit 的可信度下限。

### 无法核实（需补充材料）

三个队列分别的 HRR 检出数量；SV-HRR 阈值 ≥10 donors 的依据（是否做过敏感性分析）；从 4645 到 665 enhancers 的筛选过程（每步排除多少）；每个 enhancer 设计的 sgRNAs 数量分布（均值 11、范围 2-34 的具体分布）；FlashFry 评分阈值；MAGeCK-RRA 在 enhancer level 的具体合并方法和 FDR 计算方式；day 7 和 SK-MEL-2 筛选的 hit 列表及其与 66 个主要 hit 的重叠矩阵；重复 CRISPRi screen 的原始 sgRNA counts 和相关性计算。

DeepSeek
