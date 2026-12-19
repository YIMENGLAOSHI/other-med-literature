# 赖氨酸巴豆酰化的功能与机制（*Journal of Cellular and Molecular Medicine*，2019）
证据基础：全文（*Journal of Cellular and Molecular Medicine*，2019；DOI: 10.1111/jcmm.14650）

## 第三遍：写作、报告规范与可复现性

### 开篇第一句就是化学错误，而它撑着后面全部机制叙述

正文第 21 段写："Lysine is an amphipathic residue with a hydrophobic side chain. Acylation of lysine neutralizes the positive charge of the amino group and may change the conformation of proteins."赖氨酸的侧链是一条末端带氨基的直链烷基，在生理 pH 下该氨基质子化带正电，属亲水残基；"amphipathic"（兼性）用来描述同时具有亲水与疏水区域的整条肽链或蛋白质，不用来描述单个氨基酸残基。这不是无关的措辞：全文对酰化功能的全部解释都建立在"酰化中和正电荷、改变蛋白构象"这一条上，而它的前提描述把"疏水侧链"与"带正电的氨基"并列在同一句里，逻辑上自相矛盾——若侧链是疏水的，正电荷从何而来。综述的第一段定义会被后续引用者原样继承，这类错误的位置比错误的严重程度更值得注意。

### 声明了分类维度，却没有按维度分类

同一段接着说："According to the difference in hydrocarbon chain length, hydrophobicity and charge, the short-chain lysine acylations include the well-studied lysine acetylation and propionylation, butyrylation, 2-hydroxyisobutyrylation, succinylation, malonylation, glutarylation, crotonylation and β-hydroxybutyrylation."这里给出了三个分类维度（碳链长度、疏水性、电荷），随后一口气列了九种修饰，既没有按任何一个维度分组，也没有说明琥珀酰化、丙二酰化、戊二酰化这三种带两个羧基的修饰为何能归入"short-chain"。读者得到的是一份名单，而不是一套分类。对一个以"区分巴豆酰化与乙酰化"为立论起点的综述（摘要首句"structurally and functionally different from the widely studied lysine acetylation"），这句本该是全篇最需要精确的地方。

### 表与正文对不上：两处模型名称在正文中不存在

Table 3 的"端粒维持"一行写"Cell culture | Interventional study | MEF cells | 2018 | 44"，但正文第 138 段关于同一项工作的叙述只提到 Zscan4 激活、T-SCE 水平升高与 CiPSC 克隆形成，从未出现 MEF 细胞。Table 3 的"肿瘤"一行写"In vivo and cell culture | Interventional study | HCC tissues and human hepatoma-derived cell | 2019 | 51"，而正文第 148 段说的是八种癌的免疫组化结果加肝癌细胞的运动与增殖。表把八种癌压缩成 HCC，把一个从未在正文出现过的细胞类型写进模型列，两处都属于表自述一套、正文自述另一套。表的读者通常比正文的读者多，因为它更短、更容易被截图引用。

### Figure 1 声称"所有已报道位点"，却不给总数与截止日期

Figure 1 的图注只有一句："Illustrations of histone crotonylation sites in human. All reported lysine (K) crotonylation sites on histone H1, H2A, H2B, H3 and H4 are shown in different colours."这句话里有三个不可核实的成分：其一，"all reported"需要一个文献截止日期，图注没有；其二，位点总数没有被写出，而正文给了两个不同的数字（28 个人组蛋白肽段、HeLa 细胞 19 个标记），读者无法判断哪一个对应图上；其三，"in human"与正文"human somatic and mouse male germ cell genomes"的物种范围不一致，图是否含小鼠位点无从判断。一张标注位点的示意图，如果没有总数、没有来源、没有功能验证标记，它就只能当插图看，不能当数据看。

### 表格排版与命名的具体缺陷

Table 2 有一行写作"HDAC1 HDAC3"，两个酶名之间缺分隔符，读者会读成一个复合物；同一表中写作"P300"，而正文一律写"p300"，同一蛋白在同一篇文章里出现两种大小写。Table 2 的表头只有"Year"与"Refs"两列，酶名占的是被合并的首列，这种排版使"writers/erasers/readers"的分组只能靠行位置传达，一旦表格被单独复制就完全失去结构。Table 3 的"Descriptive or interventional studies"一列在表头里带"s"，单元格里却写"Descriptive study"，单复数不统一。这些是排版层面的问题，但本文的三张表承担了全文相当一部分论证，表格失去结构就等于论证失去结构。

### 语言与句法：多处需要重写而非润色

可核的有五处：第 64 段"There are three major HATs families, which can be categorized into three major families by their sequence and structural features"——同一句里"three major families"重复两次，且"HATs families"的复数形式不规范；第 103 段"two major families of KDACs have been divided into four classes"——"两大"与"四类"的对应关系没有交代，读者要靠自己补出"锌依赖家族含 I、II、IV 类，NAD 依赖家族即 III 类"；第 148 段"Beside, lysine crotonylation was identified involving in hepatoma cell motility and proliferation"——"identified involving in"不成句；第 183 段"it still exists many limitations"与第 185 段"We can also discovery more sites"——两处均为动词形式错误。此外 Sirt1 与 SIRT7 在同一句里大小写并存（第 105 段）。这些句子在专业读者眼里会被自动修正，但它们出现在一篇被大量引用的综述中，会以原样进入二手文献。

### 声明与可复现性

文末有 CONFLICT OF INTEREST（声明无利益冲突）与 AUTHOR CONTRIBUTIONS，后者为叙述式分工："JHW and HQZ provided direction and guidance throughout the preparation of this manuscript. JHW draw the graph. HYL and JC collected and prepared the related literature."其中"draw"时态与"collected and prepared the related literature"的表述都未说明各人对应的检索范围，读者无法知道谁负责哪几个章节的文献。资助信息列了国家自然科学基金三项（81702780、81730071、81621063）、科技部两项（2016YFC1302103、2015CB553906）、北京市自然科学基金 7171005，以及郑州大学第一附属医院青年创新基金与郑州大学转化医学平台的支撑；而元数据记录的署名单位只有北京大学基础医学院一个，正文没有作者单位列表，资助来源与署名单位如何对应无法核实。全文没有数据可得性声明。

### 无法核实（需补充材料）

Figure 1 的位点总数、文献截止日期与物种范围；Table 2 各行的底物位点与实验体系；Table 3 中 MEF 细胞与 HCC 之外癌种的原始数据；"首次"主张的检索依据；作者单位列表与资助来源的对应；参考文献 1–54 的条目；稿件收稿与接收日期。以上无法从所据文本核实。

## 版本与同行评审状态

本文在批次元数据中没有 peer_reviewed 记录，无法据元数据判定其评审状态。所据文本为 JATS 全文，含摘要、正文七节、三张表、两张图注、利益冲突与作者贡献声明，但没有参考文献条目，也没有收稿/接收/出版日期行，因此无法确认其为出版方版本还是接收稿。期刊的同行评审类型（开放评审、单盲或未声明）在正文中没有任何交代。是否存在预印本、勘误、更正或版本更新，文本中亦无线索，属无法核实。

DeepSeek
