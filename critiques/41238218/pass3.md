# 肿瘤相关巨噬细胞介导实体瘤对溶瘤病毒 M1 的耐药（*Journal for Immunotherapy of Cancer*，2025）
证据基础：全文（*Journal for Immunotherapy of Cancer*，2025；DOI: 10.1136/jitc-2025-012858，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 两个公式在排版后失去了运算符

Methods 的病毒滴度计算写 "The virus titer was calculated by the Karber method: lgTCID50=L D × (S-0.5) (L: the logarithm of the highest dilution, D: the difference between the logarithm of the dilution, S: the sum of the proportion of positive holes)"。

按 Spearman-Kärber 法的标准形式，公式应为 lgTCID₅₀ = L − D×(S − 0.5)。文本里 L 与 D 之间的运算符丢失，读起来是 L 乘以 D 再乘以括号，与标准公式不同；括号内的减号还在，说明丢失是局部的。

另一处是肿瘤体积："the volume was calculated according to the formula length×width2/2"。这里 width 的上标 2 丢失，读起来是长乘宽乘 2 再除 2，等于长乘宽，与常用的"长 × 宽² / 2"相差一个数量级。全文所有肿瘤生长曲线与 T/C 比都建立在这个公式上，虽然比值类指标（T/C %）对公式的标度不敏感，但绝对体积与"肿瘤达 50–100 mm³ 时随机分组"这一入选标准会受影响。

### 图注把 n 写在给药示意图上，CyTOF 的标志物组合没有列出

figure 2 的图注写 "Mice administration pattern for CD8α-Ab treatment (n=5)"——n 被标注在一张说明给药时序的示意图上，而同一张图里真正呈现数据的子图（肿瘤生长曲线 E、T/C 比 F、生存曲线 G，以及 H–J、M–O 三组）的 n 需要读者到别处找。对一篇把"n 与检验全部下放图注"作为统计策略的论文，这种标注位置会让读者误以为 n 只对示意图成立。

figure 3 的图注列出 "t-SNE plot of CD45+ immune cells. (C) Heatmap of normalized marker expression for each cell clusters. (D) Proportion of each immune cell cluster within the CD45+ population"，但没有说明用哪些标志物定义各细胞簇，尤其是巨噬细胞的 M1-like 与 M2-like 如何在这一套 CyTOF 数据里被区分。表格形式的抗体清单（"CytoAtlas mass cytometry antibodies from Polaris Biology"，含 F4/80、CD3e 等条目）在方法中给出，但图注没有指向它，读者无法从图直接读出亚型定义。

### 缩写与命名在标题、摘要与正文之间不统一

标题用 "TAMs-mediated resistance"，摘要用 "TAMs"，正文段落里 "TAMs" 与 "TAM" 交替出现（例如 "the ratio of TAMs was significantly reduced" 与单数形式的 "TAM"），引言里另有一处引入 TAMCs（"tumor-associated myeloid-derived cells (TAMCs)"）作为上位概念，随后又说 "TAMs, a key constituent of the TME and the main cell type among TAMCs"。三个缩写在相邻段落里并存，读者需要自行维护它们之间的层级关系。

病毒一侧同样：摘要与正文主要用 "OVM"（oncolytic virus M1），但方法、图注与部分段落用 "M1" 或 "M1 virus"。这在与同批另一篇以 "M1" 为唯一称法的论文并读时尤其容易混淆。

一处定义缺失：摘要与正文反复使用 "M1-like" 与 "M2-like"，但全文没有给出这两个词的操作性定义（用哪些标志物、什么阈值、来自蛋白还是转录本）。对一个把亚型归属写进结论的论文，这是术语层面的核心缺口。

### 数据可得性被限制为"向通讯作者索取"

`Data availability` 的原句是 "The sequencing datasets generated in this study have been deposited in the NCBI Sequence Read Archive (SRA) under accession number PRJNA1337651. The data are currently under restricted access and will be made available by the corresponding author upon reasonable request."

这里有编号、有仓库，形式上完整；但"currently under restricted access"意味着读者现在拿不到数据。对一个以转录组为主要机制证据之一（"RNA sequencing analysis revealed upregulation of antiviral and T-cell immune pathways"）的研究，数据受限使这条结论在发表时点不可核查。

限制访问通常有正当理由（患者隐私、专利、后续发表计划），而本文没有给出任何理由。同时，组织转录组的样本构成（每组几只、是否合并）在正文与图注中都没有交代，这使得即便将来数据开放，复算也需要作者的额外说明。

### JITC 的"三问"结构写得规范，但内容与证据强度不匹配

本文采用了该刊要求的结构化摘要（Background / Methods / Results / Conclusions）与三个固定小栏："WHAT IS ALREADY KNOWN ON THIS TOPIC"、"WHAT THIS STUDY ADDS"、"HOW THIS STUDY MIGHT AFFECT RESEARCH, PRACTICE OR POLICY"。这个结构本身是加分项，它迫使作者把"新在哪"单独写出来。

问题在两栏的具体内容。"WHAT THIS STUDY ADDS" 写 "identifies a strong correlation between TAMs infiltration and resistance"——"strong" 这个词对应的是四个模型、四个数据点（见第一遍）。"HOW THIS STUDY MIGHT AFFECT RESEARCH, PRACTICE OR POLICY" 写 "support targeting TAMs—particularly M1-like subsets—as a broadly applicable strategy"，而"broadly applicable"与"particularly M1-like subsets"在逻辑上互相牵制：若真的只与 M1-like 亚群有关，其适用性取决于该亚群在不同肿瘤中的分布，而本文没有测过任何人体肿瘤的该亚群比例。

同时，"PRACTICE OR POLICY" 这一栏本应涉及临床可行性，而本文的两种工具里，氯膦酸盐脂质体无法用于人体；CSF1R 抗体的长期给药受肝毒性限制。这一栏没有一个字提到这些约束。

### 报告规范的整体水平与两处硬性加分

按报告完整性逐项看：随机化有（"mice were randomly grouped"）；盲法有（"Tumor measurements were performed by researchers blinded to the group allocations"）；人道终点有（"Mice were sacrificed when their tumor's longest diameter was over 2 cm"）；样本量的诚实披露有（"There were no statistical methods used to predetermine the sample size and no generated data excluded"）；伦理批件有（"approval ID 2022001429"，中山大学肿瘤防治中心伦理委员会）；细胞来源与培养条件逐一列出，包括 KPC1199 的赠送来源。

缺的是 ARRIVE 的声明与执行细节：动物饲养环境、麻醉与镇痛（尾静脉注射、肿瘤测量在多次给药下涉及操作痛）、以及 CSF1R 抗体首次 1 mg 负荷剂量的依据。全文也没有说明组织取材、流式门控与 CyTOF 聚类的盲法。

### 无法核实（需补充材料）

图注与统计图之间的 n 对应关系；CyTOF 抗体 panel 中用于定义 M1-like/M2-like 的标志物与聚类方法；RNA 测序的样本数、分组与合并方式；M1-like 与 M2-like 的操作性定义；血浆与肝脾的病毒载量；CD8 清除组的瘤内病毒载量；两种清除工具的全身效应（Kupffer 细胞数量）；SRA 数据受限的原因；利益冲突与资助信息（在可见文本中未读到完整小节）；同行评审人的具名情况。以上在正文与可见图注中均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法从版式判断所见是出版方定稿还是接收稿。可确认的信息比本批多数论文更明确：文末的期刊声明栏写有 "Provenance and peer review: Not commissioned; externally peer-reviewed"，说明本文不是约稿、经过外部同行评审；但审稿人是否具名、评审报告是否随文公开，文本中没有交代，无法核实。`Data availability` 一节给出了 SRA 编号 PRJNA1337651，并注明"目前为受限访问，可向通讯作者申请"，这与该刊对数据开放的常规要求之间存在张力，且作者未说明受限的理由。正文与作者贡献中未见预印本、勘误、更正或版本更新的文字；伦理批号为 2022001429，来源为中山大学肿瘤防治中心伦理委员会；利益冲突与资助信息在本批可见文本中未能完整读到，相应内容无法核实。

DeepSeek
