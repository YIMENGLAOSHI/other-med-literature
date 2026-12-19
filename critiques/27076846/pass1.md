# MicroRNA-874 通过靶向癌睾丸抗原 HCA587/MAGE-C2 发挥抑癌作用（*Journal of Cancer*，2016）
证据基础：全文（*Journal of Cancer*，2016；DOI: 10.7150/jca.13674）

## 第一遍：研究方法与统计

### 42 对配对样本，方法里只写"t 检验"

Statistical analysis 一节全文是 "The data were expressed as mean ± standard deviation (SD), and statistical analysis was measured by SPSS 11.0. The relationship between two groups was analyzed via t-test. The relationship among two more variables was analyzed by One-way ANOVA."。肝癌与癌旁来自同一批患者，Fig. 2A 也以配对连线的方式呈现，属典型的配对结构；但方法只写 "t-test"，未说明是配对 t 检验还是独立样本 t 检验。两者在 42 对样本上的标准误不同，P 值也不同。Fig. 2B 只标 "*** p < 0.001"，没有给出统计量、自由度与检验类型，读者无法复算，也无法判断作者是否用对了检验。配对设计与独立样本在肝癌这类个体差异很大的标本上结论可能相反：癌旁与肿瘤来自同一肝脏，个体间的基线差异本可被配对消去，若误用独立样本检验，标准误被放大，反而更容易出现假阴性；反之若把复孔当个体，则会出现假阳性。作者两头都没有交代。

### 八个 mimic 平行筛，没有一次多重性校正

Results 写 "8 conserved miRNAs (miR-10a, miR-141, miR-200a, miR-375, miR-410, miR-429, miR-495 and miR-874) were selected, and in vitro gain-of-function analyses were performed"。Fig. 1A 与 1B 同时比较八个 mimic 与对照的 mRNA、蛋白水平，正文却只叙述 miR-874 一个阳性结果。八次并行比较中挑出一个 P < 0.05，族错误率已接近三成；若再加上 MAGE-A1、MAGE-A3 两条特异性对照，比较次数更多。文中没有任何校正方法（Bonferroni、FDR 皆无），也没有说明其余七个 mimic 的效应量，读者无法判断 miR-874 是"最强者"还是"唯一过线者"。筛选阶段的多重性问题是这类研究的通病：候选越多，越容易出现"只有一个显著"的格局，而这一格局恰恰最需要校正后的证据来支撑，否则后续所有机制实验都建立在一个可能由抽样波动造成的起点上。

### n = 3 究竟是三次独立实验还是三个复孔

Methods 在 qPCR 一节写 "All experiments were performed independently in triplicate"，MTS 写 "seeded into 96-well plate at 36 h post transfection (5×10³/well cells)" 并在 24、48、72 小时读数，Transwell 写 "seeded into the chambers (8 µm, Corning) containing 60 µg matrigel"。全文没有一处说明每个实验重复了几次生物学重复、每次几个复孔。若 n = 3 只是同一板上的三个孔，处理效应与孔位效应无法分离，标准误会被明显低估；若是三次独立转染，则应报告批间差异。图注统一用 "mean ± S.D."，但 n 从未出现在图注里。这一区分在微小效应上尤其关键：miR-874 对增殖的抑制在 72 小时才明显，若三个复孔同板同批，孔间变异极小，任何细微差别都会"显著"；换成三次独立转染，同样的差别很可能落在 noise 之内。读者无法判断 Fig. 3A、3B 的曲线属于哪一种情形。

### 两处关键结论直接落在 "data not shown" 上

讨论写 "By evaluating the proliferation capacity of A375 cells while performing invasion assay, we excluded the possibility that the inhibitory effect of miR-874 on cell invasion was associated with proliferation inhibition (data not shown)"，另一处写 "which is consistent with the results from knockdown of HCA587 with siRNAs in A375 cells (data not shown)"。前者用于排除"侵袭减少只是细胞长得慢"这一最常被质疑的替代解释，后者用于把 miR-874 与 HCA587 敲低两条线并置。两处都是论证链条的承重点，却都没有数据。以"未展示的数据"承担排除替代解释的功能，在方法学上等于没有排除。侵袭实验尤其如此：Transwell 里的细胞数同时受迁移能力与增殖速度影响，若不展示同一时间点的增殖对照，"侵袭下降"完全可以由"细胞长得慢"解释，而这正是审稿人最常追问的一点。文中把这类数据称作 "data not shown"，实际上它属于"应当展示"的范围：一张同时间点的增殖曲线，就能让"侵袭下降"从"可能是增殖变慢的副产物"变成"独立的表型改变"。

### 只有一条 siRNA，缺回复突变体

Methods 给出唯一序列 "5'-CAAUUGAUACCGCAGAUGA-3'"，全文只用这一条 siRNA 做 HCA587 敲低（Fig. 4A、4B、S2）。单条 siRNA 无法排除脱靶：至少需要第二条针对不同位点的 siRNA 得到同一表型，或用同义突变的重表达载体做回复。文中既没有第二条 siRNA，也没有在 siRNA 背景下回补 HCA587，因此"敲低 HCA587 抑制增殖与侵袭"这一结论，与"某条 siRNA 引起脱靶效应"在证据上无法区分。这一点恰好削弱了 miR-874 与 HCA587 两条线互相印证的效果：若 siRNA 的效应部分来自脱靶，那么"过表达 miR-874 与敲低 HCA587 表型一致"就不再是独立验证，而可能只是两次非特异应激的巧合。补第二条 siRNA 的成本很低，一条针对 3' 端、一条针对编码区中段，只要两者表型一致，脱靶的疑虑就基本消除；作者没有做，读者只能按"单条 siRNA 的证据"来折算本文的结论强度。

### 荧光素酶只用一种细胞、一个时间点，突变体是缺失而非点突变

Methods 写 "3'-UTR of HCA587/MAGE-C2 was cloned from the genome of A375 cells and mutated the putative sites which can bind miR-874"，正文进一步说明突变体是 "a vector encoding the mutant 3'-UTR of HCA587/MAGE-C2 mRNA lacking the predicted miR-874 target site (positions 34-40)"。三个问题叠在一起：从基因组 DNA 克隆 3'-UTR 可能带入内含子序列；用 7 个碱基的缺失而不是种子区点突变，会同时改变局部二级结构；实验只在 HEK293T 中做，而调控关系是在 A375 中发现的。加之只有一个 mimic 浓度、一个读数时间点，这条证据只能说明"3'-UTR 参与调控"。缺失突变与点突变的差别不只是精度：删掉七个碱基可能改变邻近的二级结构，使其他 miRNA 的结合位点暴露或遮蔽，于是"突变体不再被抑制"既可能因为种子区被破坏，也可能因为构象改变。要排除后者，标准做法是只改种子区两三个碱基。

### 组织样本没有任何临床变量，也没有效能估算

Results 写 "we attempted to evaluate the expression level of miR-874 in 42 paired HCC and adjacent normal tissues"，但全文没有分期、病因（HBV/HCV）、肝功能、治疗史与随访信息，也没有说明 42 例是如何抽取的（连续病例还是方便样本）。以 U6 单内参归一化 microRNA 表达是常见做法，但 U6 在肿瘤与癌旁之间本身可能不稳定，文中未用第二个内参或外源 spike-in 校正。样本量 42 对也没有效能依据：若要检出 1.5 倍差异、α = 0.05、power = 0.8，需要多少对并未估算。缺少临床变量还有一层后果：肝癌的病因构成（乙肝、丙肝、酒精）在不同地区差别很大，癌旁组织的炎症与纤维化程度也随之不同，而这些因素都会影响 microRNA 的基线水平。没有这些信息，42 对的"下降"究竟反映肿瘤生物学还是反映癌旁组织的炎症状态，无法区分。

### 无法核实（需补充材料）

42 对样本的临床特征与抽样方式；配对 t 检验还是独立样本 t 检验；八个 mimic 的全部效应量与校正方法；每次实验的生物学重复数与复孔数；两处 "data not shown" 的原始数据；第二条 siRNA 或回复实验；3'-UTR 克隆的序列与突变体测序图；U6 之外的内参；效能估算——正文与所据文本所列补充材料（Fig. S1、S2）均未提供，本批判无法核实。

DeepSeek
