# 癌睾抗原 MAGE-C2 结合 Rbx1 并抑制泛素连接酶介导的 cyclin E 降解（*Oncotarget*，2015）
证据基础：全文（*Oncotarget*，2015；DOI: 10.18632/oncotarget.5973）

## 第三遍：写作、报告规范与可复现性

### 摘要里有一句在逻辑上自我抵消

摘要写 "Ablation of endogenous MAGE-C2 decreases the level of cyclin E and accelerates cyclin E turnover by inhibiting ubiquitin-mediated proteasome degradation"。这句话同时说了两件互相排斥的事：一方面"加速 cyclin E 的更新"，另一方面"抑制泛素—蛋白酶体降解"。按定义，抑制降解只会让更新变慢。结合全文语境可以推断作者想说"敲低 MAGE-C2 之后，cyclin E 的降解不再被抑制，因此更新加快"，但字面读到的是因果倒置。摘要是一篇论文被引最多的一段，这处错误会被后续文献原样继承。全文对"turnover"与"degradation"两个词也没有稳定区分。

### 拼写与用词错误密度偏高

按出现顺序可列：Fig. 1 图注 "immunoprecipitaed"（应为 immunoprecipitated）；Fig. 2 正文 "endogeneous Rbx1"（endogenous）；Fig. 6D 正文 "as shown in Figue 6D"（Figure）；Fig. 5 的总标题写 "promotes the progression through the G1 to S phase"，而 5B 的分图标题写成 "attenuates cell cycle progression from G-S phase"，同一细胞周期阶段在同一张图里出现 "G1 to S" 与 "G-S" 两种写法；Methods 里 "Stable tranfectants"（transfectants）、"Forth Military Medical University"（Fourth）；"pRK-FLAG" 与 "pRK-Flag"、"pcDNA3.1-myc" 与 "pcDNA3-myc" 混用。这些单看都是小错，但集中出现在质粒名称与图号上时，读者复现实验会直接卡住——质粒名少一个字符，序列就可能不是同一个。

### 引用格式在同一段里出现两种体例

Methods 的抗体一节写 "Anti-MAGE-C2 antibodies have been described previously (25)"，用的是圆括号数字；同一篇的其余引用全部用方括号，如 "[32]""[21]""[13]"。圆括号在生物医学写作中通常指作者—年份或图注分图，出现在这里会让读者一度以为是指第 25 号参考文献以外的对象。此外，正文引用编号排到 [33] 附近，而所据文本在 "SUPPLEMENTARY FIGURES" 与 "FINANCIAL SUPPORT" 处结束，参考文献表未包含，因此无法核对任何一条引用的准确性，包括 MAGE-C2 的首次克隆归属（"[1–2]"）与 SCF 组成的基础文献。

### 人组织研究没有任何伦理与知情同意表述

Fig. 7 使用的是商业组织芯片 "melanoma tissue array (ME481a, US Biomax, Rockville, MD, USA)"，32 例人黑色素瘤标本。全文没有伦理审查声明、没有知情同意说明、没有说明该芯片是否附带供者同意与伦理批件，也没有说明标本来源国的法规遵从。以商业芯片规避伦理陈述在 2015 年并不罕见，但 *Oncotarget* 的作者指南要求人体材料研究给出伦理声明。这一项缺失，读者无法判断这 32 例的采集是否合规，而它恰恰是全文唯一的"临床相关性"证据。

### 免疫组化的判读缺一致性统计与阴性对照

Methods 写 "Immunohistochemistry evaluations were performed by one pathologist and one trained reader who were blinded to the experimental data"，双人盲法读片是好设计。但随后没有任何一致性指标（Cohen κ 或 ICC），也没有报告两人分歧时如何裁定。H-score 的分级阈值（weak ≤100、moderate 100–200、strong ≥200）只引了一条文献 [33]，未给出该阈值的来源依据或本队列的分布。Fig. 7A 展示了阳性例子的染色图，没有同片段的 IgG 阴性对照图，也没有说明抗原 retrieval（1 mM EDTA、10 mM Tris、pH 9.0、95℃ 60 分钟）在两套抗体上是否相同。

### 统计只报"P<0.05"，无精确值、无软件

统计一节全文为 "All the experiments were repeated at least twice or three times. Quantitative results are presented as mean ± SD. Comparisons between two independent groups were made by Student's t test. Differences were considered statistically significant at P < 0.05." 没有统计软件与版本，没有正态性检验，没有多重比较说明（Fig. 4A 一次比较六个蛋白、Fig. 3 两个方向），没有效应量与置信区间。全文正文与图注中找不到一个精确 P 值，读者无法判断哪些比较处在 0.04、哪些在 0.001。对一篇有十余个"显著"结论的论文，这是报告规范上的实质缺口。

### 图注与正文对同一实验的描述不齐

Fig. 6 图注对 A 与 B 都写 "The mean and standard deviation of triplicate measurements are shown"，但没有写独立实验次数；正文对 Fig. 6C 只说 "knockdown of MAGE-C2 reduced the ratio of Brdu-positive cells"（BrdU 拼写也不统一），没给百分比。Fig. 5B 的正文写 "harvested at 12 hr and 18 hr after adding mevalonic acid respectively"，图注却写 "At the indicated periods thereafter"，两处时点信息不一致。Fig. 3 的图注只描述操作，没有一句解释 A 与 B 两个方向（先 IP cyclin E 再 IB HA，与先 IP HA 再 IB cyclin E）各自要排除什么，读者需自行推断。

### 数据可得性完全为空

全文没有数据共享声明、没有补充材料的可得性说明（正文引用 Supplementary Figure S1–S5，但所据文本只有 "[SUPPLEMENTARY]" 占位）、没有原始印迹图、没有质粒测序或序列文件、没有组织芯片的原始评分表。所据文本为 XML 全文形态，正文、图注、Methods、资助与利益冲突声明齐全，但补充材料与参考文献表未随文本提供，属抽取范围的限制而非原文缺失。对一篇以蛋白相互作用为核心的文章，缺原始印迹意味着所有"结合/不结合"的判断都无法复核。

### 无法核实（需补充材料）

Supplementary Figure S1–S5 的实体内容；Fig. 3 泛素化印迹的定量；各图独立重复次数；双人读片的一致性统计；组织芯片的伦理与知情同意文件；IgG 阴性对照图；统计软件与版本；参考文献表的完整著录——以上均无法核实。

## 版本与同行评审状态

元数据中没有 peer_reviewed 字段，本批判不把"已通过同行评审"当作既有事实。所据文本是 XML 全文形态（PID 头标注 SOURCE: xml），含 ABSTRACT、INTRODUCTION、六个 RESULTS 小节、DISCUSSION、MATERIALS AND METHODS（十个小节）、SUPPLEMENTARY FIGURES 占位与 NOTES（利益冲突、资助），图以 "[FIG] Figure 1 ..." 的行内文本出现而无图文件本体。文中没有任何评审信息：没有评审人致谢、没有评审报告、没有 "Peer review" 小节，也没有编辑姓名。可以确认的只有资助号（NSFC 81071708、81171974）与"无经济利益冲突"的声明。*Oncotarget* 在 2015 年采用常规同行评审但不公开评审记录，因此评审轮次、评审人身份与严格程度在本批判可及的文本中无法判断。文中未见预印本声明，未见勘误、表达关注或撤稿记录；该刊后续的收录状态变化是否波及本文、是否另发过更正，本批判无法确认。是否存在同行评审、以何种形式进行，均无法确认。

DeepSeek
