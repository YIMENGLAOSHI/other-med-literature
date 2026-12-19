# 黑色素瘤细胞中增强子破坏景观与功能筛选（*Genome Biology*，2023）
证据基础：全文（*Genome Biology*，2023；24:248；DOI: 10.1186/s13059-023-03087-5）

## 第二遍：证据强度与结论边界

### 功能筛选的细胞系特异性

全基因组筛选和 HiChIP 均在 A375（BRAF V600E）和 SK-MEL-2（BRAF 野生型）两个细胞系中进行。作者声称"19 hits shared by either A375 day7 or day21 screens"——但 SK-MEL-2 是 day7 单独做的筛选（没有 day21），且只鉴定出 25 个 hit。从 PDF 文本中无法确认这 25 个 SK-MEL-2 hit 中有多少在 A375 的 day21 筛选中也出现、以及 66 个主要 hit 中有多少在 SK-MEL-2 中复现。如果 66 个 hit 大部分只在 A375 中显著，那么"通用的黑色素瘤增强子驱动因子"这一主张需要降级为"A375 细胞系特有的增强子"。不同黑色素瘤细胞系的染色体结构变异率、3D 基因组组织、H3K27ac 图谱差异很大——作者仅选择两个细胞系是合理的起始点，但将 A375 的 HiChIP 数据用于全基因组 target gene 注释（200 target genes from 66 significant enhancers），等于假设所有黑色素瘤细胞系的 3D 基因组拓扑都是 A375 的拷贝，这个假设没有证据支撑。

### 患者样本中的突变验证比例过低

作者在 122 例黑色素瘤患者样本中验证两个 top hit：E_349（122 例中找到 2 例有缺失或广泛突变）、E_156（"未找到 E156 deletions or extensive mutations"）。E_349 在 HRR 分析中的 recurrence rate 是 30%（90/297），但作者自行扩增 Sanger 测序只检测了 122 例，检出率仅 1.6%。这个巨大差距的可能原因包括：(1) Sanger 测序不能检出大片段缺失（需要 long-range PCR 或 NGS），而 DEL 正是 E_349 的 HRR 类型；(2) 作者可能只测序了 core region（约 925 bp），而 HRR 的范围可能更大；(3) 这 122 例患者是否包含了 MELA-AU、SKCM-US 和 SKCA-BR 三个队列的所有 HRR 阳性样本？如果只是任意抽样，2/122 的数字可能是统计学波动。作者没有解释这个比例差异，也没有讨论为什么 E_156 在患者样本中完全没有突变。

### "tumor-suppressive" 措辞需要限定

CRISPRi screen 的 "positive selection" 意味着抑制 enhancer 促进细胞生长——作者将此解读为 enhancer 具有"tumor-suppressive role"。但"tumor-suppressive gene"这个词在癌症遗传中有精确含义（胚系突变增加癌症风险、体细胞失活驱动癌变），而"tumor-suppressive enhancer"的含义更模糊。作者的 CRISPRi 实验只是在培养细胞中敲低 enhancer，观察到生长加速——这证明 enhancer 对细胞增殖有抑制作用，但不等同于在体内"抑制肿瘤"。对于 E_349（MEF2A）和 E_156（PTEN）这两个被详细验证的 enhancer，CDX 模型确实显示抑制后肿瘤生长加快，但这两个 enhancer 分别只在 BRAF V600E 和 BRAF 野生型细胞系中得到验证——无法确定它们在其他亚型（如 RAS 突变、NF1 突变、Triple-WT）中的作用是否相同。

### 增强子-靶基因的因果证据链

66 个 hit 的靶基因通过 HiChIP（A375 H3K27ac）鉴定出 200 个。对于 E_349，作者意外发现它 loop 到 MEF2A 而非设计的 IGF1R（"designed target gene IGF1R"出现在 Fig. 4c 中）。作者解释这是"enhancers could modulate multiple uncharacterized genes"的例子，但这个观察本身也暴露了 HiChIP 数据在 target gene 注释上的不确定性——如果一个 enhancer 在 3D 空间里可以接触到多个基因的启动子，仅凭 HiChIP loops 无法判断哪个是真正的功能靶基因。作者对 E_349 和 E_156 做了 luciferase、CRISPRi、CRISPR knockout、4C、3C、CDX 等一系列实验来确认靶基因，这些验证是充分的。但其他 64 个 enhancer 的靶基因只靠 HiChIP loops 推断，没有任何功能验证——作者自己也承认"most of the undiscovered melanoma driver genes are out of the regulatory scope"。

### 从 enhancer 干扰到耐药的推断

作者发现 E_349 抑制后"unlock tumor growth potential and promote vemurafenib resistance"。这个结论基于：(1) E_349 是 BRAF V600E 阳性的 A375 细胞中的 hit；(2) 患者 MEF2A 低表达与更差的总体生存相关。但 E_349 的 122 例患者验证中只找到 2 例有突变，且作者没有在 BRAF V600E 抑制剂治疗前后配对的患者样本中检测 E_349 突变。作者也没有测试 E_349 突变的细胞是否真的对 vemurafenib 更耐药——只有体外增殖和凋亡实验，没有 IC50 曲线或体内药物响应。"could promote vemurafenib resistance"的措辞在摘要中被直接解读为临床意义，但作者实际上只证明了 E_349 抑制"在 A375 细胞中促进增殖和抗凋亡"。

### 无法核实（需补充材料）

122 例患者的队列来源和亚型分布；122 例患者中 E_349 测序的具体覆盖范围（是否完整覆盖 HRR）；E_156 在患者中未检出突变的原因分析（测序方法是否能检出 DEL）；66 个 hit 在 SK-MEL-2 中的复现率；HiChIP 数据是否做了重复；200 个 target genes 的完整列表和 loop 显著性阈值；E_349 抑制后的 vemurafenib IC50 曲线；E_156 在 PTEN 野生型 vs 突变型患者中的表达差异。

DeepSeek
