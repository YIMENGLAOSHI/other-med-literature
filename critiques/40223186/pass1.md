# CXCR4 在促进埃博拉病毒入胞与靶向过量糖蛋白经网状噬降解以提升病毒适应性中的双重作用（*Autophagy*，2025）
证据基础：全文（*Autophagy*，2025；DOI: 10.1080/15548627.2025.2492877，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 九株敲除细胞，零个回补实验

方法节「Construction of CRISPR-Cas9 knockout (KO) cell lines」列出十株敲除细胞：HEK 293T 背景的 CXCR4、HGS、ITCH/AIP4、TRIM21、ATG3、ATG5、SQSTM1/p62、RETREG1、LAMP2、RNF185，以及 HeLa 背景的 CXCR4。选克隆的方式是「Single cell clone was subsequently identified by sequencing of PCR product and western blotting」，即测序加免疫印迹确认缺失。这条路线本身没有问题，问题在于全文没有任何一株做过回补（add-back / rescue）：从 CXCR4 介导的入胞、GP 降解，到 HGS、RNF185、RETREG1、ATG3/5、SQSTM1、LAMP2 的参与，全部结论都建立在「敲掉之后表型减弱」之上。单克隆 CRISPR 细胞常见的克隆间差异、脱靶与长期培养漂移，只有回补实验能把因果收回到目标基因本身。尤其是 ATG3 与 ATG5 这类自噬核心基因的敲除会改变细胞整体蛋白周转，此时观察到的「GP 降解减少」无法区分是特异通路被切断，还是细胞的大范围降解能力下降。

### 所有关键表型都是「部分」减弱，而没有任何量化

结果节的措辞高度一致：HGS 敲除「could partially alleviate the CXCR4-mediated GP degradation」，ATG3 或 ATG5 敲除「could partially alleviate」，SQSTM1/p62 敲除「partially blocked」，RETREG1 敲除「partially blocked」，LAMP2 敲除「also found to partially block」，RNF185 敲除「could partially block」。六个关键分子，六次「部分」。全文没有一处给出「部分」的量化定义——减弱了多少百分比、与对照相比的灰度比是多少、是否具有统计学差异（Fig. 6 图注只写「Two tailed Student’s t test was used. ****p < 0.0001」，没有各面板的具体比较）。当每一个被敲掉的基因都只造成方向相同、幅度不明的减弱时，这既可能说明通路存在冗余（作者在讨论中确实这样解释），也可能说明所有敲除都在削弱细胞的整体降解能力；要区分两者，必须有剂量—反应与回补，而两样都没有。这样的结果在任何方向上都无法被证伪。

### 共定位只有图，没有系数

Fig. 1O、Fig. 5C、Fig. 6B 的核心论点是「GP 与 CXCR4 共同进入早期内体」「GP 与 LAMP1 共定位增加」「GP 与 LC3 共定位增加」，方法节「Immunofluorescence and confocal microscopy」写「Colocalization analysis was carried out using image pro plus 6.0 software and imageJ software (version 1.53a)」，但既没有说明计算的是 Pearson 系数、Mander 重叠系数还是面积重叠率，也没有给出任何数值、细胞数或视野数。补充图 S3A–S3E、S5A–S5B、S7A–S7B 被引作定量，正文却未引述其中任何一个数字。共定位是本文「囊泡运输」这条主线唯一的形态学证据，以图代数的写法使读者无法判断绿色与红色信号的重叠是否超过随机水平。

### 「入胞」的判定是抗胰酶 RNA，不是融合或感染性

「Evaluation of viral attachment and entry」一节把入胞定义为：37 °C 感染 2 h 后「followed by PBS washing and 0.05% trypsin-EDTA (Gibco 25,200,056) digestion to remove the membrane-bound viruses」，然后测 GP 与 VP40 的 RNA。这个读数能排除贴在表面的颗粒，但不能区分「已与内体膜融合并把基因组释放到胞质」与「仍滞留在抗胰酶的内体腔内」。真正的入胞终点应当是融合报告（如内容物释放、β-内酰胺酶或染料标记）、NPC1 依赖性或下游报告基因的表达；本文的双荧光素酶只用于确认 trVLP 感染系统成立（Fig. 1B），没有进入 Fig. 2 的入胞判定。因此 Fig. 2D、2E、2G、2I、2L、2M 所测的其实是「抗胰酶结合的病毒 RNA 量」，把它称为 entry 需要额外的验证，而这正是作者在讨论中承认「need further confirmation on authentic virus」的那一层。

### 全部实验用的都是 trVLP 与过表达质粒，没有真病毒，也没有原代靶细胞

方法节「Production of EBOV trVLPs and infection」显示，所有感染实验都基于四质粒（NP、VP35、VP30、L）加 minigenome 报告基因的 trVLP 系统；所有相互作用实验则是在 HEK 293T、HeLa、Huh7 中瞬时转染 2 μg 的 pCAGGS-GP 与 pCAGGS-CXCR4。这带来两个具体后果。其一，病毒滴度以「1 × 10⁶ copies/mL」表示，是颗粒拷贝数而非感染性滴度（TCID₅₀ 或 FFU），不同批次之间的感染性无法比较，而 Fig. 2 的所有比较都跨批次。其二，EBOV 在体内的主要靶细胞是单核细胞、巨噬细胞与树突状细胞，本文用的是胚肾上皮来源的 293T 与宫颈癌细胞 HeLa，二者的 CXCR4 表达水平、内吞途径与干扰素背景都与靶细胞不同；文中的内源性 CXCR4 实验还特意换到 Huh7，理由是「the endogenous level of CXCR4 in HEK 293T cells was relatively low」，可见作者清楚细胞背景会决定结论，却没有在原代靶细胞上重复任何一步。

### 抑制剂只有单一浓度，且只测了一个方向

Fig. 2J–M 用 20 μmol/L 的 motixafortide（CXCR4 拮抗剂）处理，Fig. 2N、2O 用 15 μg/mL 的 12G5（中和抗体）处理，各只有一个浓度、没有剂量梯度，也没有给出这两种处理对细胞活力或 CXCR4 表面丰度的影响。更不对称的是：拮抗剂同时测了附着与入胞（Fig. 2J–M），中和抗体只测了附着（Fig. 2N、2O）。若 CXCR4 真是入胞因子，12G5 在入胞实验中的效果才是最关键的一条；缺了这一条，抗体数据只能说明「封闭 CXCR4 降低了病毒结合」，与「CXCR4 介导内化」之间还差一步。

### 统计描述与实际比较结构不匹配

「Statistical analysis」一节写「Comparisons between two groups were analyzed by two-tailed Student’s t tests. Comparisons among groups were analyzed by one-way ANOVA and post hoc Tukey tests, and a P-value less than 0.05 was considered statistically significant」。但 Fig. 1 的多数面板比较的是「转染 CXCR4 与转染空载体」这一对，却同时存在浓度梯度（Fig. 1N 的 100 ng、400 ng、1.6 μg）与多种基因型（野生型与 CXCR4 KO，Fig. 1P），图注却统一写「Two-tailed Student’s t test was used」。浓度梯度与三基因型比较用 t 检验会抬高 I 类错误；反之，Fig. 3D、4D、4H、4J 用 one-way ANOVA 加 Tukey，但每组 n 仅为三次独立实验，图注亦未给出具体两两比较的对象。全文没有效应量、没有置信区间、没有对同一图内多终点的校正，所有显著性只用星号表达。

### 无法核实（需补充材料）

trVLP 批次的感染性滴度与批间一致性；GP 与 CXCR4 在转染细胞中的表达量相对于真实感染时的倍数；共定位分析的系数类型、数值、细胞数与视野数；各敲除细胞株的回补验证；20 μmol/L motixafortide 与 15 μg/mL 12G5 的剂量选择依据与细胞毒性；LC-MS/MS 的重复次数、对照孔设计（control IgG 还是空白珠）与非特异结合蛋白的排除规则；IL6 之外的其他细胞因子与干扰素刺激基因数据；所有 P 值与效应量。以上信息在正文与可见补充材料中均未给出，本批判无法核实。

DeepSeek
