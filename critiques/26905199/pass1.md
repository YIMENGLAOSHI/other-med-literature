# EVA1A/TMEM166 通过自噬调控胚胎神经发生（*Stem Cell Reports*，2016）
证据基础：全文（*Stem Cell Reports*，2016；DOI: 10.1016/j.stemcr.2016.01.011）

## 第一遍：研究方法与统计

### 小鼠数与胚胎数从来没有出现

全文所有定量图注都停在"三个独立实验"这一层：Fig. 2D 写"Five randomly selected sections from each mouse were examined. Three independent experiments were performed"，Fig. 2G 写 TUNEL 阳性率取"the mean of ten different fields from each section"再取五张切片，Fig. 3G 同样。问题在于：一只小鼠提供五张切片、每张切片再取十个视野，这些视野在统计上并不是互相独立的观测，把它们与"三个独立实验"并列，等于把切片数与视野数当成了重复数。而真正决定推断的样本单位——每基因型的小鼠只数、胚胎只数、窝数——全篇一次也没有给出。读者无法判断 Fig. 2D 的 P<0.01 是建立在 3 只小鼠还是 3 张玻片上；若只有 3 只，每只取五张切片再把 15 个计数放进 t 检验，标准误被人为压小三倍以上。

### 基因型被写成"敲除"，对照的构成却查不到

方法写的是 Eva1aflox/flox 与 Nestin-Cre 杂交，得到 Eva1aflox/flox;Nestin-Cre；正文与图注一律简称 "Eva1a−/−"，对照简称 "Eva1a+/+"。这种写法丢掉两件事：其一，这不是全身敲除而是 Cre 介导的条件性缺失，缺失的时间窗由 Nestin 启动子决定，而 Nestin 在神经前体之外也有表达；其二，"Eva1a+/+"究竟指野生型、指 flox/flox 而无 Cre，还是指 Cre 阳性而 flox 杂合，文中没有一处说明。Fig. 2D 图注使用了"littermate mice"一词，暗示对照是同胞仔，但方法只提到"PCR analysis of mouse tail DNA"鉴定，没有交代窝别匹配、也没有交代 Cre 单阳性对照是否纳入。Cre 自身的表达水平对神经前体增殖有影响的可能，因此没有被排除。

### 用 BrdU 四小时脉冲代替 NSC 数量，用 TUNEL 的"无差异"代替凋亡排除

BrdU 按 50 mg/kg 腹腔注射、4 小时后取材，标记的是此刻处于 S 期的细胞。NESTIN+BrdU+ 双阳性减少，可以来自 NSC 数量减少，也可以来自细胞周期延长、S 期占比下降或 Nestin 表达下调——文中同时观察到 NESTIN 与 SOX2 蛋白"markedly decreased"（Fig. 2A），提示后一种解释并未被排除，而作者直接把结果读成"the number of newborn NSCs was reduced"。凋亡方面，TUNEL 与 Annexin V 两项都报告"n.s."，作者据此写"excluding the possibility that the defective NSC self-renewal was caused by apoptosis"。以不显著论证等价，需要事先声明等效界值并给出置信区间；本文既无界值也无区间，n 又未报，这个"排除"在统计上不成立。

### 组织特异性只有一句"data not shown"

作者称肝、肺、心、肌四个组织的 EVA1A 蛋白在两种基因型间"no significant change"，随后括注"(data not shown)"。这句话承担的功能很重：它要证明缺失被限制在中枢神经系统，从而把后续所有表型归因于神经前体。可它既没有图，也没有定量、没有 n、没有检测下限的说明。考虑到 Nestin-Cre 在胚胎期的表达并不严格局限于神经管，这条未经展示的证据是整篇文章归因链条上最薄的一环。

### 统计检验的选择与数据结构不匹配

方法只列了 Student 双尾 t 检验与 one-way ANOVA（Tukey 事后），SPSS 18.0。实际使用中，Fig. 7 的四组比较用了 ANOVA（正确），但 Fig. 2I、2J 的神经球数量与直径、Fig. 3K、3L 的分化比例、Fig. 5D 的 LC3B 斑点计数都以 t 检验处理，其中神经球实验在 500 与 1,000 细胞/孔两个密度下各做 8 孔，两个密度与两种基因型构成 2×2 结构，却按两个独立的 t 检验报告。Western blot 的光密度先以对照组归一化为 1，再在归一化值上做 t 检验，没有说明是否对数变换；对照组因此方差为零，检验的实际自由度与文中隐含的不同。Fig. 5D 图注写"∗∗∗p < 0.01"，三星对应 0.01 而非 0.001，星号档位与阈值不对应。

### 形态学指标的报告单位前后不一致

方法"Measurement of Neurite Length"写明用 ImageJ 测量神经突长度，取 30 个随机视野、每组 30 张图；但结果与 Fig. 3L 报告的却是"the percentage of β-TUBULIN III+-differentiated neurons and β-TUBULIN III+ cells with neurites"，即"带神经突细胞的比例"，不是长度。作者用比例数据支撑"neurites were shorter"这一关于长度的判断，中间缺了实际测量值。同样，Fig. 3G 的"31.66% to 14.33%"被描述为"double-positive cells within a 350-μm slab"，图注说的是计数，正文给的是百分比，分母是切片内全部细胞还是全部 BrdU+ 细胞并未定义，两个数字因此无法被任何人重算。

### 神经球实验的"二次"标签与接种密度不匹配

方法写"collected NSCs on culture day 3 and dissociated them ... cultured in 96-well non-coated plates with 500 or 1,000 cells per well. Analyses were performed after 5–7 days"，结果与图注一律称"secondary neurosphere"。可 day 3 收集的是原代神经球，解离后重新铺板得到的是第一次传代的克隆，把它叫"secondary"在术语上已不准确；更实质的问题是接种密度：96 孔板每孔 1,000 个细胞时，孔内细胞间距缩到难以保证克隆独立，两个或多个细胞聚合成一个"神经球"会使计数偏高，而 Eva1a 缺失细胞的聚集倾向是否与野生型相同从未检验。神经球直径同理受接种密度与融合程度影响。作者用"500 与 1,000 两个密度"作为稳健性检查，但两个密度下都是 KO 更低，这只能说明方向一致，不能排除密度依赖的测量偏倚。

### 无法核实（需补充材料）

每基因型的小鼠只数、胚胎只数与窝数；对照的基因型构成（是否 Cre 单阳性）；Nestin-Cre 的缺失效率与脑外组织的定量结果；神经球实验的独立胚胎数；Western blot 每张膜的样本数与重复次数；BrdU 计数的分母定义；神经突长度的原始测量值；Fig. 5D 的 P 值档位——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
