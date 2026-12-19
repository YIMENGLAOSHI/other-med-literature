# 人瘙痒受体 MRGPRX1 的配体识别与 G 蛋白偶联（*Nature Communications*，2023）
证据基础：全文（*Nature Communications*，2023；DOI: 10.1038/s41467-023-40705-z）

## 第一遍：研究方法与统计

### 分辨率只有全局 FSC 0.143 一个数，口袋与界面的局部分辨率没有出现

三个复合物的整体分辨率写作 2.7 Å（BAM8-22–MRGPRX1–Gq）、2.8 Å（CNF-Tx2–MRGPRX1–Gi1）、3.0 Å（BAM8-22–MRGPRX1–Gi1），依据是"gold-standard FSC 0.143"。方法节说明局部分辨率图用 ResMap 计算，但正文没有任何一个局部数值。

这一缺失恰好落在最要紧的位置。全文的核心主张都指向两个区域：一是配体所在的浅表正交位口袋，二是胞内侧的 Gi／Gq 界面。全局 FSC 是整幅重构的平均值，跨膜螺旋通常贡献最好的信号，而肽配体末端、ECL2、ICL3 与 α5 螺旋末端往往是局部最差的地方。作者自己承认"a partial ECL2 segment of MRGPRX1 had weak EM density, and residues M161-W172 were not modeled"，也承认配体密度"could not be unambiguously assigned"，却没有给出这些区域的局部分辨率数值，读者无法判断"密度弱"到什么程度。

同一处还缺模型质量的常规指标：正文没有精修后的 map-model 相关系数，没有 Ramachandran 分布、rotamer 异常率、clashscore 或 EMRinger 分数。这些内容被整体推给 Supplementary Table 1，而正文未转述任何一个数值。对一篇以原子模型为最终产品的结构论文，这些数字不是补充材料，是结论可信度的前置条件。

### 配体在浅口袋里从零建模，CNF-Tx2 的序列登记靠 MD 挑出来

方法节写"The ligands of BAM8-22 and CNF-Tx2 were both built ab initio in Coot."两个肽分别是 22 个与 18 个残基，在一个被本文描述为"浅"且"可塑"的口袋里，于 2.8 至 3.0 Å 的全局分辨率下从零建模，序列登记（register）的自由度很大。

CNF-Tx2 的问题被作者写在了明处："Putative EM densities fitting part of the sequence of CNF-Tx2 could be located in the CNF-Tx2-MRGPRX1-Gi1 complex structure but could not be unambiguously assigned"，原因是其序列中含重复的核心片段 R14F15／R17I18。作者因此拟合了两个模型（F15-R17I18 朝内为模型 1，R12-R17F15 朝内为模型 2），用 200 ns、三次重复的分子模拟判断"model 1 was more stable"，再用 F15A、R17A、I18A 与 C 端截短突变的功能结果反推模式 1 更合理。

这条链条里，结构证据与功能证据是同向的，但两者并不独立：模型的选择依赖模拟，模拟的起点是模型本身，而验证用的突变位点又来自该模型预测的接触面。作者用了"more favored"这样的措辞，态度是谨慎的；但正文随后仍以模式 1 为基础，写出"R17 of CNF-Tx2 participated in charge‒charge interactions and H-bond networks with E1574.60"这类确定性表述，并在摘要里把它并入"structures reveal"的统一叙述。对 BAM8-22 的处理稍好，但同样要注意：两个复合物中 BAM8-22 的 Cα RMSD 为 0.94 Å，而两个模型是用同一套同源模板与几何约束独立建成的，这个一致性有一部分来自建模流程本身，不能单独当作独立验证。

### 功能读出只有 G 蛋白解离 BRET，n = 3，二十四个 P 值写在图注里

全部药理学数据来自 Gαi-Gγ 与 Gαq-Gγ 解离的 BRET 实验，配体浓度范围 10−10 至 10−3 M，每组"three independent experiments"，以 mean ± SEM 呈现，统计为单因素方差分析加 Tukey 检验。受体表达量用抗 FLAG 的 ELISA 归一，"iteratively adjusted by the quantity of transfected plasmids to assure equal receptor expression"。

三点需要指出。第一，读出层面单一：没有 cAMP、IP1 或钙流，没有 β-arrestin 招募，因此"Gi 与 Gq 信号"实际测的是 G 蛋白三聚体解离这一最近端事件，而不是下游第二信使。第二，图注把统计量堆成了长串：Fig. 2c 一次性列出 12 个 ΔpEC50 的 P 值与 12 个 Emax 的 P 值，Fig. 2d 再列 11 加 11 个，Fig. 5d 与 5f 各列一串。以 n = 3 做十余组两两比较，即便用 Tukey 校正，功效也很低；而这些 P 值以文字形式塞在几百字的图注里，读者无法把它们与具体柱状图对应。第三，表达量归一依赖单一 ELISA，且是在转染后"反复调整质粒量"得到的，这一过程没有给出实测荧光值与变异，读者无法判断各突变体的表面表达是否真的齐平。

### 每个复合物只有一套数据，没有重复重构

三个复合物的数据规模是：BAM8-22–Gi1 从 5540 张微图拾取 3,628,139 个颗粒，最终 925,644 个颗粒得到 3.0 Å；BAM8-22–Gq 从 5601 张拾取 11,127,531 个颗粒，最终 1,316,443 个得到 2.7 Å；CNF-Tx2–Gi1 从 3085 张拾取 1,468,249 个颗粒，最终 315,448 个得到 2.8 Å。

问题不在数量，而在"唯一性"：每个复合物只有一次制样、一次上机、一次重构，没有第二个独立数据集，也没有重复网格。3D 分类的过程描述也很简略——BAM8-22–Gi1"about 50% of particles were removed"，最后只取一个类；BAM8-22–Gq 有"three classes showed detailed features for all subunits"，却只报道其中一个（1,316,443 个颗粒）。另外两类是什么、与所选类差在何处，正文没有交代。对于以"构象可塑性"为核心论点的论文，被丢掉的类别恰恰可能是可塑性的直接证据。

### 2×2 设计缺了一格

三个结构覆盖的组合是：BAM8-22 配 Gi1、BAM8-22 配 Gq、CNF-Tx2 配 Gi1。缺的是 CNF-Tx2 配 Gq。

这一格不是可有可无的补充。全文关于"配体如何决定 G 蛋白选择"的推理，依赖的对比是同一受体在两种 G 蛋白下的配体构象差（BAM8-22 的 M15 与 Y17 在 Gi1 与 Gq 中相差约 2 Å，导致与 R246ECL3、L2497.30 的接触减少），以及不同配体在同一 G 蛋白下的接触差（CNF-Tx2 的 R17 与 E157、D177）。缺了第四格，"配体特异性"与"G 蛋白特异性"两种效应对构象的影响无法分离：无法判断 M15／Y17 的位移是 Gq 偶联造成的，还是 BAM8-22 特有的。摘要写"structural features inside the ligand pocket and on the cytoplasmic side of MRGPRX1 are identified as key elements for both Gi and Gq signaling"，这一表述的完整性受制于缺失的那一格。

### "更浅的口袋"与 Fig. 1c 自己标注的距离不一致

正文写"All ligands of MRGPRX1 occupied a shallower ligand pocket than those in most class A GPCRs, with a vertical distance ranging from 12.8 Å to 17.9 Å from the conserved 'toggle switch' position of G2296.48"，紧接着写这一观察"led us to recall a similar binding mode ... to another itch receptor member, MRGPRX2, indicating that a shallower pocket with significant plasticity serves as one of the common features for agonist recognition by MRGPR itch receptor families."

但 Fig. 1c 同时标注了对照结构的距离：PAMP-12–MRGPRX2–Gi1 为 6.9 Å（对应位点为 W2936.48），KCA–CB1–Gi1 为 15.2 Å。若这些数字与 MRGPRX1 的 12.8–17.9 Å 是同一测量口径（配体到 6.48 位残基的垂直距离），那么 MRGPRX2 的肽配体并不处于同等"浅"的位置，反而深了一倍以上。正文给出的区间只涵盖自己的三个结构，却用"common features"把结论扩展到整个受体家族。要么测量口径不同而正文未说明，要么"共同特征"的判断与自己的图不符——两种情形都需要澄清。

### 无法核实（需补充材料）

三个复合物的局部分辨率图与关键区域（配体、ECL2、ICL3、α5 螺旋）的局部数值；map-model FSC、Ramachandran、rotamer、clashscore 与 EMRinger 结果；每个复合物的颗粒角度分布与 3D FSC；BAM8-22–Gq 被舍弃的另外两个 3D 类的性质；CNF-Tx2 模式 1 与模式 2 的密度拟合相关系数；各突变体的表面表达实测值与变异；是否另有 CNF-Tx2–Gq 的数据未发表——正文与可见材料均未提供，本批判无法核实。

DeepSeek
