# 靶向七肽重复序列与融合肽的纳米颗粒疫苗经鼻内免疫诱导抗 SARS-CoV-2 变异株的黏膜免疫（*Journal of Nanobiotechnology*，2025）
证据基础：全文（*Journal of Nanobiotechnology*，2025；DOI: 10.1186/s12951-025-03582-w，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 同一张图的面板编号在正文与图注之间对不上

`Fig. 4` 的图注把版面切成"（A-D）Administering two doses of the vaccine ... （E）Immunization schedule ... （F-G）Omicron (F) and Delta (G) RNA copies"。正文描述两剂实验时写"when challenged by BA.2- and BA.5 (Figs. 4A-D)"，描述三剂时写"both FP-HR-NP and Bivalent-RBD-NP exhibited undetectable viral RNA levels (Figs. 4F-G) and no pathological changes in the lung (Figs. 4H-I)"。问题在于 `Fig. 4G` 按图注是 Delta 的 RNA、`Fig. 4I` 是 Delta 的 HE，而正文把 F-G 当成"两个疫苗组"、H-I 当成"两个毒株的病理"，读者的对应关系与图注并不一致。这类错位在 `Fig. 1`、`Fig. 2` 里也有：图注按"（B-C）FP- 或 HR5-specific IgG"顺序排，正文却用"Fig. 2B-C and Supplementary Fig. 2A-B"并列指向同一结果，读者无法判断哪个面板是重复、哪个是补充。

### 动态光散射被写成了 Zeta 电位

正文写"confirmed using negative-staining transmission electron microscopy (TEM) and Zeta-potential distribution analysis (DLS)"，把 Zeta 电位与动态光散射混成一句；`Fig. 1I` 的图注则写"(I) Dynamic light scattering (DLS) analysis of HPF and FP-HR5-NP"。DLS 给的是流体力学直径与多分散指数，Zeta 电位给的是表面电荷，两者是两个仪器读数。读者若照正文去找"Zeta-potential distribution"，会在图里找不到；若照图注理解，则 `Fig. 1I` 只能提供粒径分布，表面电荷这一项到底测没测、值是多少，全文无处可查。同一段还把 SDS-PAGE 结果描述为"a major band between 55 and 75 kDa"，但没有给出 marker 的分子量标注，也没有给出理论分子量（FP-HR5-Sd 与 GV-Ferritin 各自的预期大小），读者无法判断这条带是偶联产物还是未反应的单体。

### 关键配方剂量缺位，偶联条件只有一句"七十小时"

方法写鼻内组"formulated with c-di-GMP (InvivoGen)"、皮下组"with Sigma Adjuvant System (SAS) adjuvant"，两处都没有给佐剂用量；而佐剂剂量恰恰是黏膜疫苗最敏感的参数，c-di-GMP 从 1 µg 到 10 µg 会得到完全不同的局部炎症与 IgA 水平。偶联步骤只有一句"FP-HR5-Sd and GV-Ferritin were incubated in Tris buffer at room temperature. After seventy hours"，没有给摩尔比、没有给浓度、没有给 pH，也没有给偶联效率的定量（`Fig. 1F` 的 SEC 曲线与 `Fig. 1G` 的考马斯染色都只是定性）。内毒素写作"less than 10 EU/dose"，但"dose"对应的蛋白量未定义，10 EU 是对 10 µg 还是对 1 µg 而言，无从判断。方法部分因此不足以让另一个实验室重复出同一批纳米颗粒。

### 统计小节的星号体系写成了教学式说明

统计段落把显著性水平逐级解释："A value of p < 0.05 was considered to be statistically significant and represented as an asterisk (*). Value of p < 0.01 was considered to be more statistically significant ... A value of p < 0.001 was considered to be the most statistically significant ... A value of p < 0.0001 was considered to be extremely statistically significant"。这四句是同义反复，占用了方法篇幅，却没有回答三个真正需要交代的问题：多组比较时"adjusted p"是经 Tukey 校正后的值还是原始值；同一图内十几个亚群的比较族如何界定；以及 `Fig. 2J-M` 中"FP-HR5-specific BRM"与"total BRM"是并列的两个独立检验还是同一批细胞的不同门。另外，"A student's t-test was used"的小写 student's 与图注里的"Student's t-test"并存，属排版不统一。

### 数据可得性只有一句话，等于没有数据

`## Data availability` 全文为"Data is provided within the manuscript or supplementary information files."。本文虽未做测序，但有大量原始流式文件（`Fig. 2`、`Fig. 3` 共十余个门）、ELISpot 读板图、qRT-PCR 标准曲线与 Ct 值、以及攻毒的个体体重（若有）。这些都不在正文与补充材料里，也没有任何存储库编号。ELISpot 的原始斑点计数尤其关键，因为 `Fig. 3A-B` 的结论完全依赖每百万细胞的斑点差，而文中只给了柱状图与误差线。对一个以"候选疫苗"自我定位的研究，原始数据不可得会让后续团队无法复核免疫原性的量级。

### 伦理文件只覆盖动物，人体样本没有批号

`## Ethics approval and consent to participate` 写"The Ethics Review Board of Sun Yat-sen University approved this study. All participants provided written informed consent with the approval of the Ethics Committees."，随后给出的是动物伦理的"Assurance Number: 2017-061"，并重复用于攻毒实验。也就是说，26 例康复者采血、5 例对照采血的伦理批号在全文里没有出现，"with the approval of the Ethics Committees"是一句没有编号的泛指。动物方面，全文未提 ARRIVE 清单，随机化只覆盖感染分组（"Littermates of the same sex were randomly assigned to un-infection or infection groups"），免疫分组是否随机、病理与流式判读是否设盲均未说明；攻毒实验在 BSL-3 完成，但动物在攻毒后的饲养密度、麻醉剂（"anesthetized with isoflurane"）剂量与监测频率也未交代。

### 作者列表与贡献声明互相打架

文首标注"Chaofeng Liang, Rong Li, Zeyu Pu, Ran Chen, Yuzhuang Li and Siqi Chen contributed equally to this work"，共六人并列第一。`## Author contributions` 里却出现三个同姓 Zhang 的不同写法："Yixin Zhang"、"Huan Zhang"、"Hui Zhang"，其中"Hui Zhang conceptualization and funding acquisition"与文首通信作者的关系没有说明；正文中"Y.Z. initiated, designed, wrote and provided overall direction"对应的是张译文。六个共同第一作者加十余位署名者，却没有任何一位对数据完整性负责的声明（data integrity statement），也没有 CRediT 分类。对一篇含人体样本与 BSL-3 攻毒的研究，署名与责任的不清晰会让读者难以判断谁对哪一部分数据负责。

### 单位与数字的写法在同一篇里不统一

`Fig. 4` 的图注写"sublethal dose (2 × 10⁴ FFU)"，方法写"intranasally with 2 × 104 FFU of SARS-CoV-2 viruses"，上标在同一篇里两种写法；`Fig. 1` 的横轴单位是 µg 与 mg 混排，`Fig. 2F` 的稀释倍数写作"expressed as Log10 values"而 `Fig. 2G` 又用"IC50"去指代 FRNT50 的倒数，术语上把 IC50 与 NT50 当成同义词。FRNT50 的定义句写"the reciprocal of the dilution at which nAbs caused 50% inhibition of infection of cells"，这是 NT50；把它标成 IC50 会让读者误以为是药物浓度。同一段的"the number of spots was converted into the number of spots per million cells"没有给出换算所用的活细胞计数方法（台盼蓝还是计数珠），而这直接影响 `Fig. 3A-B` 的量级。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，没有页码、没有期刊页眉页脚，也没有出版方的排版分栏信息，因此无法从版式判断这是出版方定稿还是尚未排版的接收稿。正文没有 `Peer review` 小节，末尾只有 `## Author contributions`、`## Funding`、`## Data availability`、`## Declarations`（含伦理、发表同意与利益冲突）与 `## References`，期刊采用开放评审、单盲还是双盲，文本中没有任何交代。正文未见预印本、勘误、更正或版本更新声明，`## Competing interests` 写"The authors declare no competing interests."。元数据没有 peer_reviewed 记录，也没有随文附出的评审报告或作者回复，故评审过程与评审意见是否公开无法核实。

DeepSeek
