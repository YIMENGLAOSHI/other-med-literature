# PLD1 通过抑制 ADAM10 介导的 N-cadherin 剪切促进树突棘发育（*Scientific Reports*，2017）
证据基础：全文（*Scientific Reports*，2017；DOI: 10.1038/s41598-017-06121-2）

## 第一遍：研究方法与统计

### 统计单元是"细胞"，不是一个培养批次

形态学部分的每个 n 都是细胞数：Fig. 1A 图注 "n = 16, 12 and 16 cells, respectively in columns shown in the graphs"，Fig. 1C "n = 16 and 15 cells, respectively"，Fig. 3A "n = 16, 14, 15 and 14 cells, respectively"，Fig. 3B "n = 17, 14, 16 and 18 cells, respectively"。这些神经元来自同一批 E18 胚胎、同一批铺板、同一批转染，共享培养皿、血清与转染试剂，彼此并不独立。把十余个细胞当作十余个独立观测，等于把皿间变异从误差项里删除，标准误被压小，P 值被推向显著一侧；这一处理在方法学上是以细胞为单位的伪重复。全文没有一处给出独立培养批次数，读者因此无法判断这个差异能否在另一次培养中重现，也无法估计真正的生物学变异有多大。若把批次作为统计单元，n 会从十六降到二或三，多数比较的显著性需要重新评估。

### 图 2 把配对检验用在了彼此独立的培养皿上

Fig. 2A、2B 图注写 "n = 5 (A) or 3 (B), **p < 0.01, paired t-test"，比较对象是不同浓度 1/2-butanol 处理组与对照组。1-butanol 组与 2-butanol 对照是分别处理的皿，两组之间不存在可以配对的个体；配对检验要求同一对象在两种条件下各测一次，而配对所能消去的个体差异在这里根本不存在，剩下的只是把一个并无配对结构的差值当成配对差值。若 n 指的是同一批裂解液的不同泳道，那么 5 与 3 属于技术重复，用它们做显著性检验会把方差估得更小，得到的区间比真实区间窄。Fig. 2C 与 2E 同样标注 "paired t-test"，说明这不是单张图的标注失误，而是整个生物素化部分的默认检验方式。

### 三处关键药剂的浓度在全文都没有出现

正文只写 "treated with different concentration of 1/2-butanol"、"treatment with VU 0155069 led to decreased membrane level of N-cadherin in a dose-dependent manner"，Fig. 5A 只写 "simultaneously treated with different concentration of GI254023X"。1-butanol、2-butanol、VU 0155069、GI254023X 四个化合物的微摩尔数一个都没有给出，Methods 仅注明 "purchased from Sigma Aldrich" 与 "purchased from Tocris"。剂量是药理实验的核心参数：没有浓度，既无法复现，也无法判断所谓剂量依赖覆盖的是选择性区间还是脱靶区间。以 VU 0155069 为例，它对 PLD1 与 PLD2 的选择性本身有限，若所用浓度远高于半数抑制浓度，"PLD1 特异"这一解读就需要重新论证，而读者手里没有任何数字可以做这个判断。更麻烦的是，Fig. 2 与 Fig. 4 把不同浓度画在同一条横轴上，读者即便想从曲线形状反推浓度也无从下手，因为横轴只标了分组名而不标数值。

### 过表达构建体从未被验证

Fig. 1B 的免疫印迹只证明 shRNA 能压低内源 PLD1（"the PLD1 shRNA could effectively reduce the protein level of endogenous PLD1 in neurons"）。PLD1 与 PLD1ci 转染后表达多少、PLD1ci 具体是哪一种点突变，全文没有交代，Methods 只说两个质粒 "were generously provided by Dr. Michael A. Frohman"。于是 Fig. 1A 那组对照——野生型使棘增多、催化失活型使棘减少——所依赖的前提（两个构建体表达相当，只差催化活性）没有任何数据支撑。缺少这一条，"效应依赖酶活性"的推论只剩一半：催化失活型造成的棘减少，同样可以由蛋白过量表达带来的显性负效应、蛋白聚集或折叠异常解释，而作者没有排除其中任何一条。此外，催化失活型若落在催化口袋的关键残基上，其蛋白稳定性往往与野生型不同，这一点也需要一张表达量对照才能澄清。

### 同一批量的比较在不同图注里用了不同检验

Methods 写 "Comparisons between groups were performed using Student's t-test and one-way ANOVA followed by Bonferroni's post-hoc test"，但 Fig. 4 的剂量梯度逐个标注 "n = 3, *p < 0.05, ***p < 0.001, unpaired t-test"，即每个浓度各自与对照做一次两两检验。三个以上剂量各自检验而不做多重比较校正，族错误率随比较次数上升；文中也没有剂量趋势检验，无法回答"是否浓度越高效应越强"这一本可由现有数据直接回答的问题。Fig. 2 的 "paired t-test" 与 Fig. 4 的 "unpaired t-test" 并列出现在同一实验体系，说明检验选择是按图而非按设计决定的，这种不一致会让读者无法预估同类实验应有的分析路径，也让相邻两图的 P 值不可比。按 Methods 的写法，全部比较本应走 ANOVA 加 Bonferroni，而实际执行的检验与声明相差一个层级，属于方法学描述与操作不符。

### 归一化之后的数据仍在做组间检验

Methods 明确写 "For spine area, the experimental groups were normalized to the control groups"，因此 Fig. 1A、1C、3A、3B 的面积数值都是相对值。归一化把对照组均值固定为 1，对照组自身的离散度被人为压缩，随后检验所用的分母不再反映真实测量误差；换句话说，被比较的两组中有一组的方差是先验设定而非测量得来。密度虽以 "average number per 10 μm of dendrites" 报告，但树突段如何选取、每个细胞计数多长树突、分支点是否计入，均无说明，而这些规则直接决定密度值。在棘密度本身只有每 10 微米数个的尺度上，计数规则的一点偏移就足以改变组间差的方向。作者也没有给出归一化前各组面积的绝对值，读者无法还原原始尺度，只能接受一个已被缩放过的差异。

### 动物来源与数量只写到品系一级

Methods 只有 "Sprague–Dawley (SD) rats"、"embryonic day 18 rat embryos of either sex"、"plated onto 35-mm dishes coated with poly-D-lysine ... at an appropriate density"，没有孕鼠只数、每批胚胎数，也没有说明 n = 3 是三次独立胎次还是同一批培养的三次裂解。"at an appropriate density" 对树突棘形态学尤其含糊：低密度是本文形态学分析能够逐细胞成像的前提，密度本身却从未量化，而铺板密度会通过自分泌信号与局部突触竞争影响棘的数目。伦理句写 "All animal studies were approved by the Animal Center of the Peking University Health Science Center"，主体是动物中心而非动物伦理委员会，也没有批准编号。按现有信息，读者既不知道这些神经元来自几只孕鼠，也不知道同窝与跨窝之间是否存在差异，而后者恰恰是原代培养最常见的变异来源。

### 无法核实（需补充材料）

独立培养批次与孕鼠数量；1-butanol、2-butanol、VU 0155069、GI254023X 的具体浓度与处理时长；PLD1ci 的突变位点与两个质粒的表达量对照；树突段选取规则与每细胞计数长度；Fig. 2、Fig. 4 各剂量组的原始灰度值与泳道数；抗体货号与稀释比（文中仅给厂商）；细胞铺板密度；行为学或在体形态学的任何数据——正文未提供，本批判无法核实。

DeepSeek
