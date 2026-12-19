# EVA1A/TMEM166 通过自噬调控胚胎神经发生（*Stem Cell Reports*，2016）
证据基础：全文（*Stem Cell Reports*，2016；DOI: 10.1016/j.stemcr.2016.01.011）

## 第三遍：写作、报告规范与可复现性

### 整个 Western blot 方法节没有出现任何一个抗体

"Protein Extraction and Western Blotting" 一节写了裂解液配方、BCA 试剂货号（Pierce NCI3227CH）、上样量、NC 膜、5% 脱脂奶封闭、Odyssey 扫描与 ImageJ 定量，却从头到尾没有列出用了哪些一抗、稀释比是多少、二抗是什么。免疫荧光一节同样只说"the indicated primary antibody"。于是全文十余张免疫印迹（EVA1A、NESTIN、SOX2、β-TUBULIN III、LC3B、SQSTM1、p-mTOR、p-RPS6KB1、p-EIF4EBP1、p-PIK3CA、p-AKT、p-TSC2）所依赖的抗体来源与特异性，读者无从查证。唯一给出货号的是 BrdU 抗体（Bioworld MB6004）。对照之下，同一作者 2017 年在 *Cell Death & Disease* 的心脏敲除论文把每个抗体的货号都列了出来，说明这不是能力问题而是本文的疏漏。

### 主文的核心证据被放在四组补充图里

正文明确标注"Figures S1A and S1B""Figure S2A–S2D""Figure S3""Figures S4A–S4H"：EVA1A 在胚胎脑中的时程表达（S1）、perifosine 的救援（S2）、MP 处理后的电镜自噬体计数（S3）、rapamycin 与 LiCl 的救援（S4）全部不在主文。补充材料只以"Document S1. Supplemental Experimental Procedures, Figures S1–S4, and Tables S1, S2"一行列出，没有分图图注、没有独立的图注列表。这意味着主文的两条关键论证——"自噬体数量确有变化"与"药理诱导自噬可以救援表型"——在正文中只以文字断言的形式存在，读者若拿不到 Document S1，就无法评估其证据形态。

### 时间点在同一段里跳了两次

所有 NSC 都写明"generated from E12.5 embryos"，但在 perifosine 一段，正文写"perifosine-mediated inhibition ... at least partly rescued autophagy deficiency in Eva1a−/− NSCs at E16.5"；rapamycin 与 LiCl 一段又写"rapamycin could increase autophagy both in Eva1a+/+ and Eva1a−/− NSCs at E16.5"。E12.5 取材、体外培养若干天后再处理，与"E16.5 的 NSC"是两种不同的实验设计（后者暗示再次从 E16.5 胚胎取材）。同一段里两种时间点并存而不加区分，读者无法知道救援实验究竟用的是哪一批细胞，也无法知道不同批次的细胞是否经历了相同的传代次数——方法只写"cultures of less than ten passages"。

### 图注承担了它没有能力承担的信息

Fig. 2I、2J 的图注给出"500 or 1,000 cells per well""three independent experiments""∗∗∗p < 0.001; t test"，格式是规范的；但 Fig. 5D 的分隔写"∗∗∗p < 0.01"，三星对应 0.001 而此处写成 0.01；Fig. 3G 写"Three independent experiments were performed. Data are means ± SD ∗∗∗p < 0.001"，缺分隔符；Fig. 6B、6D 声明用"one-way ANOVA with Tukey's post hoc test"，却没有说明比较了几组、每组来自几只胚胎。Fig. 2D 的图注写"Eva1a+/+ and Eva1a−/− littermate mice"，而方法节从未提及窝别配对或同胞对照的选取规则，两处对同一批动物的描述不一致。

### 亮点句与摘要的用词高于正文数据

作者亮点第三条写"Methylpyruvate, perifosine, and rapamycine restore neurogenesis in Eva1a−/− NSCs"，"rapamycine"拼写有误（应为 rapamycin），而"restore neurogenesis"在正文中对应的是体外分化 6 天后 β-TUBULIN III 阳性细胞比例与带神经突细胞比例的变化，不是神经发生的恢复。Teaser 写"substantially rescued Eva1a−/− NSC neurogenesis deficiency"，同样把体外的分化指标升格为"neurogenesis"。摘要末句"Our results have potential implications for understanding the pathogenesis of neurodevelopmental disorders caused by autophagy dysregulation"用了"potential implications"这一较为克制的措辞，但全文没有任何疾病模型，这句话与数据之间隔着一整条街。

### 人类与小鼠的命名混用，数值精度与样本量不匹配

摘要用 "Eva1a/Tmem166"（小鼠斜体基因名），正文对蛋白一律写全大写 EVA1A，对基因写 Eva1a，这一点大体自洽；但摘要首句把 EVA1A 描述为"an autophagy-related gene"后又写"Eva1a depletion"，读者需自行判断哪一处指基因、哪一处指蛋白。数值方面，正文给出"from around 31.66% to 14.33%""from around 15% to 25%"这类两位小数的百分比，来源于"three independent experiments"与五张切片、十个视野的计数，精度明显高于其变异程度；作者同时用"around"一词修饰，说明自己也清楚这不是精确值，那么更合适的写法是给中位数与四分位距，或直接给原始计数。这类写法不会改变结论，却会让读者高估测量的精细程度。

### 报告规范、伦理与数据可得性

本文未声明遵循 ARRIVE 或任何动物实验报告清单，也没有给出小鼠只数、排除标准、福利终点。伦理部分只写"approved by the Biomedical Research Ethics Committee of Peking University"，没有批准号（对照同一作者 2017 年的论文给出了 LA 2010-048）。作者贡献按 Conceptualization、Methodology、Analysis、Resources、Writing 分列，写得比多数同期论文清楚；资助来源（2011CB910103、2015CB964501、NSFC 31571052、81272432、81570235、北京市自然科学基金 5162014）完整列出。缺口是：没有数据可得性声明，没有利益冲突声明，腺病毒 Ad5-Eva1a 只写"prepared by SinoGenoMax"而未给滴度或 MOI，感染 12–16 小时这一条件无法换算成实际感染强度。

### 无法核实（需补充材料）

小鼠与胚胎的实际只数、每张图的 n 与统计单元（切片、视野还是细胞）；切片计数与分型判读是否盲法、由几人完成；Western blot 各一抗的厂商、货号与稀释比；E12.5 取材与"E16.5 的 NSC"两批细胞的关系与传代数；Document S1 的分图图注与原始电镜图；腺病毒滴度与 MOI；伦理批准号；数据可得性与利益冲突声明；参考文献条目（抽取文本未含参考文献表）。以上各项均未在所据文本中出现。

## 版本与同行评审状态

本文在 `metadata/papers_北医.jsonl` 中没有 `peer_reviewed` 字段记录，无法据此确认同行评审状态。所据文本是 PMC/Europe PMC 的 JATS 全文，含摘要、亮点、正文、实验程序、作者贡献、致谢与补充材料清单，正文末尾有"Published: February 18, 2016"一行，可据此确认出版日期，但无法确认该文本是出版方排版版本还是接收稿。期刊的评审类型在正文中没有任何交代，也没有审稿历史或评审报告随文发布。全文未见预印本、勘误或更正的引用，也无法核实是否存在后续版本更新；以上均不作推断。

DeepSeek
