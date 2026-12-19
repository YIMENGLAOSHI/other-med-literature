# TRIM28 在肿瘤细胞中转录后调控癌睾抗原 MAGEC2 的表达（*BMC Cancer*，2018）
证据基础：全文（*BMC Cancer*，2018；DOI: 10.1186/s12885-018-4844-1）

## 第一遍：研究方法与统计

### 三句话的统计小节覆盖不了全文十余种比较

Statistical analyses 一节全文只有三句："All experiments were repeated at least three times with consistent results. Quantitative results are presented as mean ± SD ... The p-values were calculated using a two-tailed Student's t-test. Differences were considered statistically significant at P < 0.05." 但实际的比较至少包括：两种细胞系之间的基线差异（Additional file 1: Figure S1）、siRNA 三组并排（Fig. 3c）、五种 MAGE 家族蛋白在同一张膜上的相对量（Fig. 2c、2d）、以及抑制剂处理的多条件组合（Fig. 5a、5c）。这些情形里既有三组以上的单因素比较，也有二因素（siRNA × 抑制剂）设计，全部用两两 t 检验处理会放大一类错误。全文没有正态性、方差齐性说明，也没有多重比较校正。更实际的问题是效应量缺席：所有比较只以 "significantly" 或星号呈现，没有给出倍数变化与置信区间，读者无法判断正文所称的 "a dramatic decrease in MAGEC2 expression" 到底是降了五成还是八成。

### 相关系数只给 P 值，不给 ρ、不给 n、不给区间

摘要与正文都把相关分析压缩成一个数字："expression levels of MAGEC2 and TRIM28 are positively correlated in MAGEC2-positive human hepatocellular carcinoma tissues (p = 0.0011)"，Fig. 4b 图注同样只写 "p = 0.0011"。缺少的三项恰恰是判断这一结果分量的关键：Spearman 相关系数本身有多大、参与相关的样本数是多少（正文只给"26/53 例 MAGEC2 阳性"）、以及 ρ 的 95% 置信区间。在 n 约为 26 的样本里，p = 0.0011 对应的 ρ 大致在 0.6 上下，但读者不该靠反推；同一篇文章里没有任何一处给出效应量，这与它用 H-score 做半定量评分的努力不匹配。若 ρ 实际只有 0.4 上下，p = 0.0011 说明的是样本量足够，而不是关联足够强，两者在解释上是两件事。作者在讨论中把这一相关称为 "correlates positively"，语气的强度恰好与所缺的效应量成反比。

### 先在 MAGEC2 阳性子集里筛，再在该子集内求相关

作者的分组逻辑是：53 例中 26 例 MAGEC2 阳性，相关性只在这 26 例内计算；同时 Supplementary Fig. S3 显示 MAGEC2 阳性与阴性两组的 TRIM28 平均分"no significant difference"。这意味着 MAGEC2 的取值被限制在阳性一侧，变异范围被人为截断，相关系数会被系统性压低或抬高，且"在结局上分层后再求相关"属于对撞分层，容易产生与总体不同的关联方向。要说明 TRIM28 与 MAGEC2 的剂量关系，应当报告全部 53 例的相关（含阴性样本），或明确说明为何只在阳性层内分析，并给出两层的分层结果。此外正文写 TRIM28 "was observed in almost all tumor samples"，若该变量近乎恒定，相关分析实际依赖极小的变异。

### 免疫组化的评分没有盲法、没有重复评分、没有一致性统计

H-score 的构造写得清楚：强度 0–3 乘以各强度档的阳性百分比，合计 0–300，并引用了方法学出处。但评分过程的三个要素全缺：谁读片、是否知道 MAGEC2 结果、同一张切片是否由第二人独立复评。26 例阳性判定又直接决定后续相关分析，任何一次误判都会同时改变两轴。H-score 虽然比单纯"阳性/阴性"精细，但它仍然依赖人对强度分档的主观锚定，没有参照切片（如已知强阳性组织）时，不同批次间的分档阈值会漂移。抗体侧同样薄弱：抗 MAGEC2 单抗是 "provided by Prof. Boquan Jin"（ref 33），没有在本文中做 IHC 特异性验证；作者此前已建立 MAGEC2 敲除细胞（ref 36），本可以用作阴性对照组织或细胞块，却没有使用。TRIM28 抗体的 IHC 浓度与抗原修复条件（1 mM EDTA + 10 mM Tris，95 °C，15 min）虽已给出，但未给稀释比。

### 蛋白酶体抑制剂能救回条带，不等于测到了降解速率

Fig. 5a 与 5b 的设计是：转染 siRNA 24 h 后加 MG132（20 μM）或 PS-341（10 μM）8 h，再检测 MAGEC2。恢复条带说明 MAGEC2 的减少依赖蛋白酶体，这一步是有效的；但它不能说明 TRIM28 改变了降解速率。要证明"保护其不被降解"，至少需要环己酰亚胺追踪测半衰期，或放射性脉冲追踪，比较敲低组与对照组的衰减曲线；本文两者都没有。此外 MG132 处理 8 h 本身会诱导热休克蛋白与凋亡，整体蛋白稳定化可以非特异地抬高许多短半衰期蛋白，作者没有给出同批膜上其他短半衰期蛋白的对照，以证明恢复是 MAGEC2 特异的；也没有报告抑制剂处理后细胞的存活率，8 h 的 20 μM MG132 已足以让部分细胞进入凋亡。

### 方法里列了五条 siRNA，每张图用了哪一条从未交代

Methods 给出 "si-TRIM28-#1 (UGACCAAGAUCCAGAAGCA), si-TRIM28-#2 (CACTGAGGACTACAACCTT), si-TRIM28-#3 (GGAGAUGAUCCCUACUCAA), TRIM28-#4 (GCAUGAACCCCUUGUGCUG), TRIM28-#5 (GCGAUCUGGUUAUGUGCAA)"，命名本身就不统一（前三条带 si- 前缀，后两条不带），序列写法也不统一（第 2 条用 DNA 式的 T，其余用 U）。正文与全部图注只说 "TRIM28-specific siRNAs"，从未指明 Fig. 2a 到 Fig. 5c 各自使用的是哪一条，也没有"多条序列给出同一结果"的并列展示。对一篇以敲低为核心手段的论文，这一项缺失使读者无法判断结果是否由单一序列的脱靶效应造成。si-NC 序列 (CAAUUGAUACCGCAGAUGA) 也没有标注与人类转录组的匹配情况，而阴性对照的有效性同样决定"敲低特异"这一前提。若正文只用过其中一条，其余四条列在方法里反而增加了"做过验证"的错觉。

### 5-aza 诱导实验只有一条细胞系，敲低在第 4 天是否仍有效未验证

Fig. 3a 的流程是 "TRIM28 specific siRNAs or control (si-NC) were transfected into A549 cells for 12 h, followed by adding 5-aza (10 μM) for 4 days"。siRNA 只转染一次，而检测在第 4 天之后，中间没有复转或敲低效率的时程确认；48 h 后 siRNA 效应通常已衰减，若第 4 天 TRIM28 已回升，则"MAGEC2 诱导被阻断"可能只是时间错配的结果。同一实验在 AsPC1 中未做，因为 5-aza 不诱导该细胞的 MAGEC2（作者在讨论中承认），于是"去甲基化诱导依赖 TRIM28"这一支只有一个细胞模型、一个时间点、一种药物浓度支撑。若要把它写成一般规律，至少需要两条细胞系与两个 5-aza 浓度，并在收样时同时展示 MAGEC2 与 TRIM28 的蛋白量。作者在讨论中已注意到 AsPC1 不被诱导这一反例，却没有给出解释（如该细胞中 MAGEC2 启动子的基础甲基化状态不同），反例因此被搁置。

### 两种降解抑制剂的处理时长不同，比较并不等价

Fig. 5 的蛋白酶体与溶酶体两支用了不同的处理时长："cells were treated with PS-341 (10 μM), MG132 (20 μM) or vehicle (DMSO) for 8 h"，而氯喹一支是 "treated with CQ (20 μM) or vehicle (DMSO) for 24 h"。作者据此得出"溶酶体抑制剂不影响 MAGEC2、故调控是蛋白酶体依赖"的结论，但 8 h 与 24 h 的暴露不等价：CQ 需要更长时间累积才能显现自噬流阻断（文中用 p62 蓄积作为阳性对照，正说明它依赖时间），而 MG132 8 h 已足以稳定底物。若把 CQ 的处理缩短到 8 h，p62 未必蓄积；若把 MG132 延长到 24 h，细胞毒性会掩盖蛋白量的变化。要支持"仅经蛋白酶体"这一排他性结论，两支应当在同一时长、同一毒性水平下比较，并给出各自的阳性对照。

### 无法核实（需补充材料）

三次重复的具体含义与每组 n；Fig. 4b 的 Spearman ρ 与置信区间；53 例肝癌的分期、病因、治疗与随访；H-score 的读片者数量、参照切片与一致性统计；抗 MAGEC2 单抗在 IHC 与印迹中的特异性验证；五条 siRNA 与各图的对应关系及敲低效率定量；5-aza 处理第 4 天时 TRIM28 的残余表达；MAGEC2 半衰期的任何测量；同批膜上其他短半衰期蛋白的对照；抑制剂处理后的细胞存活率；实时 PCR 的 Ct 值与扩增效率——正文与四个补充图均未提供，本批判无法核实。

DeepSeek
