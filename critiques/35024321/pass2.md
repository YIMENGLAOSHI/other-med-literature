# TMEM16A 经 WNK1 依赖途径抑制血管紧张素 II 诱导的基底动脉平滑肌细胞迁移（*Acta pharmaceutica Sinica. B*，2021）
证据基础：全文（*Acta pharmaceutica Sinica. B*，2021；DOI: 10.1016/j.apsb.2021.04.013，PMC 正文 HTML）

## 第二遍：机制链与关键测量

### 全篇没有一次通道活性测量

TMEM16A 的身份是钙激活氯通道，本文的所有干预却都停在表达量层面：腺病毒过表达（"BASMCs were infected with Ad-TMEM16A when the cells reached 50% confluence"）、siRNA 敲低（"silence of TMEM16A by 20 nmol/L siRNA"）、平滑肌特异转基因小鼠（"vascular smooth muscle-specific TMEM16A transgenic mice (SMTg)"）。全文没有膜片钳记录的氯电流，没有细胞内氯离子荧光成像，没有用通道阻断剂（如 T16Ainh-A01、Ani9）做的药理学验证，也没有孔道失活突变体的回补。这意味着实验所能支持的命题只是"改变 TMEM16A 的蛋白量会改变 AngII 诱导的迁移信号"；而标题与摘要写的是"TMEM16A 抑制迁移"，讨论里进一步写成"通过氯通道改变细胞内氯浓度"。一个膜蛋白过表达会改变膜 trafficking、内质网应激、与其他膜蛋白的相互作用，这些都与通道活性无关。要区分"通道功能"与"蛋白存在"，一次电流记录加一次阻断剂实验就够了，两项都没有。

### 氯离子是全文机制的枢纽，却从未被测过

Discussion 里有一段完整的假说："Given that TMEM16A is a Cl– channel, we propose that alteration in intracellular Cl– concentration via TMEM16A might activate some Cl–-sensitive kinases, subsequently leading to the activation of migration-related signaling cascade."。这段话是本文从"通道"通向"WNK1"的唯一桥梁，而桥的两端都没有测量：既没有 [Cl−]i 的实测值，也没有证明 TMEM16A 过表达真的改变了 [Cl−]i。文中用 "we propose"、"it is possible that"、"may serve as the mediator" 三处措辞把它标为推测（"WNK-1 may serve as the mediator between TMEM16A chloride channel and migration-related signaling activation. However, whether other mechanisms are also involved in this process deserves further exploration."），这是诚实的；但摘要写成 "TMEM16A may exert this effect by suppressing the RhoA/ROCK2/MLCP/MLC20 and integrinβ3/FAK signaling pathways via inhibiting WNK1"，标题更直接写 "in a WNK1-dependent manner"。推测在正文里，结论在标题上，两者强度不匹配。

### p-WNK1 的抗体不在试剂表里

Fig. 7A–B 报告的是 "The effect of TMEM16A on AngII (67 nmol/L, 2 min)-induced WNK1 activation... phospho-WNK1 was upregulated in response to AngII stimulation, which was significantly suppressed by overexpression of TMEM16A (n = 6)"，并写 "The total WNK1 expression was comparable in each group."。然而 "Reagents" 一节逐一列出的一抗中，没有 WNK1，也没有 p-WNK1：列表覆盖 MLC20、p-MLC20、MLCK、p-MLCK、TMEM16A、integrin β1、FAK、p-FAK、ROCK1、ROCK2、p-ROCK1、p-ROCK2、p-MYPT1、RhoA、MYPT1、integrin β3、β-actin、GAPDH、α-tubulin，唯独缺了本文结论所依赖的那一个。抗体不给，磷酸化位点也不给：WNK1 有多个自磷酸化与调节位点，不同位点反映不同的激活状态，只写 "phospho-WNK1" 无法判断测到的是什么。在这两点补齐之前，Fig. 7A–B 不能被当作"TMEM16A 抑制 WNK1 活性"的证据。

### 把"表达升高"当作"通路激活"

"AngII caused a significant increase in the expression of integrinβ3 but not integrinβ1... accompanied by an elevated downstream signal focal adhesion kinase (FAK) phosphorylation"，随后结论是 "integrinβ3/FAK/F-actin signaling pathway was responsible for the inhibitory effect of TMEM16A"。整合素的"激活"在细胞生物学里有明确含义：由内向外信号引起的构象改变，使 β3 的配体结合位点暴露（常用 PAC-1 类抗体或纤维蛋白原结合实验检测）。整合素总蛋白量的升高与整合素被激活是两件事，前者需要新转录或蛋白稳定性改变（时间尺度以小时计），后者在分钟级发生。本文用 24 小时的 AngII 处理看到 integrinβ3 总蛋白升高，这在时间上更像转录反应，而不是迁移所需的快速黏附周转。把总蛋白量写成"通路激活"，会让读者误以为看到了功能性整合素。

### p-MLCK 没有给位点，"不受影响"因此无法解释

"analysis of MLCK phosphorylation revealed that its level, although was also increased by AngII, was not affected by TMEM16A overexpression (Fig. 3E and F), suggesting that MLCK might not be responsible"。MLCK 的活性主要受 Ca2+/钙调蛋白调控，其磷酸化（如 Tyr464/465 等位点）可正可负地影响活性，具体取决于位点。文中只写 "p-MLCK"，没有位点、没有抗体货号对应的表位信息。在这个前提下，"AngII 升高 p-MLCK 而 TMEM16A 不影响它"这一阴性结果既不能说明 MLCK 未被激活，也不能说明它不参与。阴性结果要成立，前提是测量本身有效。

### 体内部分没有测量重构，却下了重构的结论

摘要与结论写 "TMEM16A suppressed AngII-induced BASMC migration, thus contributing to the protection against cerebrovascular remodeling during AngII-infused hypertension"。而本文的体内数据只有四类：转基因鼠来源 BASMC 的迁移（Fig. 6C–D）、基底动脉切片上 p-MYPT1 与 p-MLC20 的免疫荧光（Fig. 6E–F）、integrinβ3 与 p-FAK 的免疫荧光（Fig. 6G–H）、以及 TMEM16A 在培养细胞中的表达验证（Fig. 6A–B）。全文没有一处测量血管壁厚度、管腔直径、中膜/管腔比或胶原沉积——也就是"重构"本身。重构的数据来自作者自己前一篇论文（"In our recently published article, we have demonstrated that TMEM16A expression is down-regulated in basilar artery of AngII-induced hypertensive mice accompanying by increased vascular remodeling"）。把前文的表型与本文的信号变化拼在一起讲因果，是这篇论文结论强度最弱的地方：迁移到重构这一步从未在本文中被检验。

### 基线条件下操纵 TMEM16A 什么都不改变

Results 开篇有一句很关键的限定："overexpression or knockdown of TMEM16A expression did not affect cell migration at the basal condition."。也就是说，只有在 AngII 存在时 TMEM16A 的效应才显现。这与 Fig. 8 的模型图并不完全一致：示意图把 TMEM16A 画成对两条通路的持续抑制者。更准确的表述应是"TMEM16A 设置了 AngII 反应的增益"，而不是"TMEM16A 抑制迁移"。这个区别在转化上很重要——若基线无关，那么以 TMEM16A 为靶点的干预只在 AngII 升高的病理状态下才可能有效，而这恰恰是作者在讨论末尾自己承认的（"TMEM16A may exert a more prominent effect on BASMC migration under pathological conditions"）。

### 无法核实（需补充材料）

是否有氯电流或 [Cl−]i 的测量；是否用过通道阻断剂；p-WNK1 与总 WNK1 抗体的货号与磷酸化位点；WNK1 激酶活性测定；integrinβ3 的构象激活实验；p-MLCK 的位点；血管重构的形态学定量；SMTg 小鼠的构建策略与表达水平定量——正文与可见图注均未提供，本批判无法核实。

DeepSeek
