# Hsa_circ_0002496 经 miR-433-3p/YWHAZ 级联促进乳腺癌细胞生长、血管生成与干性（*Thoracic Cancer*，2023）
证据基础：全文（*Thoracic Cancer*，2023；DOI: 10.1111/1759-7714.14806，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 方法段的试剂与序列信息大面积缺失

`Materials and methods` 的每个小节都写了"按试剂盒说明操作"，但关键参数缺失：逆转录与 qPCR 的引物序列（circ_0002496 的 divergent primers、miR-433-3p 的茎环引物、YWHAZ 与 GAPDH 引物）一个都没有；RNase R 消化的酶量、温度与时长未给；双荧光素酶载体的突变位点（把哪些碱基改成了什么）未给；si-circ、sh-circ、miR mimic 与 inhibitor 的序列未给。

对 circRNA 研究，divergent primers 的序列是他人重复实验的第一道门槛——没有它，读者无法确认作者测到的确实是环化产物而不是线性前体。这一点在本文尤其重要，因为全文的核心指标就是"circ_0002496 的相对表达"。

### 图注与图中标注不足以独立阅读

Figure 1 至 Figure 8 的图注多为一句"×× was detected by qRT-PCR"或"×× was measured by CCK-8"，没有说明每组 n、误差棒代表 SD 还是 SEM、星号对应的比较对象与检验方法。多组比较的图里，星号常悬在两个柱之间，读者无法判断是"与对照比"还是"组间比"。

Figure 7（体内成瘤）的图注没有小鼠数量，也没有说明瘤体体积的计算公式（长×宽²/2 还是其他）。Figure 8 的 Western blot 只有代表性条带，没有灰度定量，也没有重复次数。

### 句法与术语的损耗影响可读性

正文多处出现难以解析的句子："The histological grade was by following per under the grade 3 standard"式的结构在本文中也有对应："patients with BC included I, IIII and III periods"（"IIII"无法解析）；"MCF-7A"与"MCF-7"混用；"Cell culture can be replenished during the process and cannot be replaced"一句语义不明。

"Circinteractome"与"Targetscan"两处预测工具的写法不统一（后者通行写法为 TargetScan），且没有给出预测的上下文分数与结合位点坐标。对一篇方法学论文，工具名称与参数是可复现性的一部分。

### 新颖性声明与自己的引用相抵

`Introduction` 写"the specific functional mechanism of circ_0002496 in the BC process is not well understood"，随后又写"In this study, the targeting relationship between circ_0002496 and miR-433-3p is discussed for the first time"。而参考文献中包含多篇 miR-433-3p 在乳腺癌或其他肿瘤中作为 ceRNA 节点的工作（例如"Circular RNA circRIMS1 acts as a sponge of miR-433-3p"一类标题）。

"首次"的边界应当写清：是首次报道 circ_0002496 与 miR-433-3p 的结合，还是首次报道该轴在乳腺癌中的功能？前者是一个很窄的声明，后者需要与既有文献逐条区分。文中没有做这一区分，"first time"读起来像是领域级的新发现。

### 伦理、资助与数据可得性

`Ethics` 段写研究经某医院伦理委员会批准、患者签署知情同意，但未见批准编号；动物实验部分写经动物伦理委员会批准，同样没有批准号与许可证号。文末声明部分只保留利益冲突一项，未见独立的数据可得性说明，也没有说明原始数据（qPCR 的 Ct 值、Western blot 原图、小鼠个体瘤体数据）是否可获取。

对一篇包含八组图、数十个比较的机制研究，缺少数据可得性声明意味着图中的星号无法被任何人复算。补充材料是否存在，正文亦未提及。

### 结果段的叙述顺序把因果写在验证之前

`Results` 先描述敲低后的表型（增殖、迁移、侵袭、凋亡），再描述 miR-433-3p 的结合，最后描述 YWHAZ 与 PI3K/AKT。这个顺序在叙事上合理，但每一节的开头都用了因果动词：circ"promoted"增殖、"accelerated"迁移、"inhibited"凋亡。

在敲低实验里，可观察的是"敲低后表型减弱"，而不是"该分子促进表型"。前者是充分性/必要性实验的结论，后者是对生理功能的推断。全文没有做过表达实验（除 miR mimic 外），因此"促进"只能理解为"敲低后减弱，提示其维持该表型"。这一措辞差别在摘要与标题中被放大成了"促进生长、血管生成与干性"。

### 摘要中"干性"的证据链最短

摘要写 circ_0002496 促进"stemness"，支撑这一说法的只有成球实验（且用含血清培养基）。全文没有检测干性标志物（ALDH1、CD44+/CD24−、OCT4、SOX2），没有做有限稀释移植实验，也没有做化疗耐药富集实验。

在乳腺癌干性研究中，成球只是表型之一，且对培养基与传代条件高度敏感。用一项未经标准化的成球实验支撑"干性"，是本文证据链中最薄的一环，而它恰好被写进了标题。

### 无法核实（需补充材料）

circ_0002496 的 divergent primers 序列；RNase R 处理参数；双荧光素酶突变位点；si/sh/mimic/inhibitor 序列；各图每组 n 与误差棒定义；Western blot 的灰度定量与重复次数；小鼠数量与伦理批号；患者伦理批号；数据可得性与补充材料；各比较的确切 P 值——正文与可见材料均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 `peer_reviewed` 记录；所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为定稿还是接收稿。正文未交代期刊采用何种同行评审模式，也没有致谢审稿人的段落。文本中未见预印本编号、勘误或版本更新说明；文末声明只保留利益冲突一项。

这篇 2023 年的文章若在出版后有更正（例如图 7 的小鼠数量、图 4 的回补分组），在这份 HTML 中无法体现。作者是否提交过 ARRIVE 清单（涉及动物实验）与相应的伦理文件，同样无法核实。

DeepSeek
