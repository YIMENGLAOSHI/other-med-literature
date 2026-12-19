# TMEM16A 经 WNK1 依赖途径抑制血管紧张素 II 诱导的基底动脉平滑肌细胞迁移（*Acta pharmaceutica Sinica. B*，2021）
证据基础：全文（*Acta pharmaceutica Sinica. B*，2021；DOI: 10.1016/j.apsb.2021.04.013，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **全篇没有一次通道活性测量，标题却把机制写成通道介导（第二遍发现，最要害）**：所有干预都停在蛋白量层面——"Ad-TMEM16A" 过表达、"20 nmol/L siRNA" 敲低、"vascular smooth muscle-specific TMEM16A transgenic mice (SMTg)"，没有膜片钳氯电流、没有 [Cl−]i 成像、没有通道阻断剂（如 T16Ainh-A01、Ani9）、没有孔道失活突变体回补。而讨论的核心桥梁是 "we propose that alteration in intracellular Cl– concentration via TMEM16A might activate some Cl–-sensitive kinases"，[Cl−]i 从未测过。一个膜蛋白的过表达会同时改变膜转运、蛋白互作与应激状态，要区分"通道功能"与"蛋白存在"，一次电流记录加一次药理学阻断即可，两项皆无。

2. **血压测了没有报，这是体内结论最直接的混杂（第一遍发现，最要害）**：方法写 "Systolic blood pressure (SBP) was measured by noninvasive, tail-cuff method... in conscious mice every week"，结果部分却没有任何一处报告 Cre 与 SMTg 两组在 AngII 灌注四周后的血压。若 SMTg 组血压较低，则迁移减少、p-MYPT1 降低、integrinβ3 下降都可以是血压较低的继发结果。同一处设计还有两个对不上的地方：方法说 "(5 in each group)"，Fig. 6C–D 图注写 "(n = 6 for each group)"；方法说小鼠"随机分为两组"，实际分析的是四个组。

3. **结论里的"重构"在本文中从未被测量（第二遍发现，重要）**：摘要与结论写 "TMEM16A suppressed AngII-induced BASMC migration, thus contributing to the protection against cerebrovascular remodeling"。而本文的体内数据只有 BASMC 迁移、p-MYPT1 与 p-MLC20 免疫荧光、integrinβ3 与 p-FAK 免疫荧光以及 TMEM16A 表达验证，没有血管壁厚度、管腔直径、中膜/管腔比或胶原沉积中的任何一项。重构数据出自作者前作（"In our recently published article, we have demonstrated..."），把前文表型与本文信号拼成因果，"迁移→重构"这一步在本文内没有检验。

**可信度评级与判断**

评级：**低**。判断：**需修正后引用**。如需引用，只能这样写：**"该研究在小鼠基底动脉平滑肌细胞中报告，AngII 以浓度依赖方式促进迁移（EC50 约 67 nmol/L），腺病毒过表达 TMEM16A 可减弱 AngII 诱导的迁移与 MLC20 Thr19 磷酸化、MYPT1 Thr696 磷酸化、RhoA 活化、ROCK2 Ser1366 磷酸化以及 integrinβ3 表达与 FAK 磷酸化，siRNA 敲低 TMEM16A 则呈相反变化；ROCK2 敲低可取消 TMEM16A 敲低带来的 MYPT1/MLC20 磷酸化与迁移增强，integrinβ3 敲低可取消 FAK 磷酸化的增强；在平滑肌特异 TMEM16A 高表达小鼠中，AngII 灌注四周后上述磷酸化信号在基底动脉切片上低于对照。该文未测氯电流或细胞内氯浓度，未使用通道阻断剂，p-WNK1 抗体未列入试剂表，体内部分未报告两组血压与血管重构的形态学定量，MLC20 与 MLCK 抗体共用同一货号，故只可引用'TMEM16A 蛋白水平改变可影响 AngII 诱导的迁移相关信号'这一表型观察，不可引用'TMEM16A 通过氯通道—WNK1 途径抑制迁移并减轻重构'这一机制与因果结论。"**

理由：实验的骨架是完整的，某些环节做得比同类研究更细。ROCK2 与 integrinβ3 的两组上位性实验（"the increase in AngII-induced MYPT1 and MLC20 phosphorylation by TMEM16A siRNA transfection was greatly reversed in ROCK2 knockdown cells"；"knockdown of TMEM16A increased the phosphorylation level of FAK in response to AngII, whereas this effect was not observed in BASMCs with integrinβ3 siRNA co-transfection"）是真正把通路串起来的设计，比单纯的相关性观察强得多。MLCK 的排除也做了（虽然磷酸化位点缺失），两条通路的区分（ROCK2 而非 ROCK1；integrinβ3 而非 β1）也是有意设计的对照。动物伦理段落规范（"in accordance with the policies of the Sun Yat-sen University Animal Care and Use Committee"），并主动声明遵循 ARRIVE。扣分集中在五处。第一处是机制测量的缺位：通道活性、Cl− 浓度、WNK1 激酶活性全部没有直接测定，p-WNK1 抗体甚至不在试剂表里。第二处是体内混杂：血压数据测得未报，n 前后不一。第三处是结论外延：重构未被测量却写进结论。第四处是把表达量当作活性（"AngII caused a significant increase in the expression of integrinβ3"被读作通路激活）。第五处是规范：MLC20 与 MLCK 共用货号 ab76092、ROCK2 siRNA 序列中间有空格且长 25 nt、SMTg 在文中分别被称作转基因、敲入与过表达小鼠、"盲法分析"被写成使用 GraphPad Prism、"Merk/Janpan/Bio-Red" 等拼写错误集中在方法与试剂两节。此外还有一句常被忽略的限定：基线条件下操纵 TMEM16A "did not affect cell migration"，说明 TMEM16A 只是改变 AngII 反应的增益，而不是一个持续抑制迁移的分子。

**无法核实清单**

- AngII 灌注四周后 Cre 与 SMTg 两组小鼠的收缩压数值；
- 每组确切动物数（5 还是 6）与是否有动物剔除；
- 是否做过氯电流记录、[Cl−]i 测量或通道阻断剂实验；
- p-WNK1 与总 WNK1 抗体的货号、磷酸化位点与验证方式；
- WNK1 激酶活性测定与 WNK1 敲低后 ROCK2/FAK 磷酸化下降的直接机制；
- integrinβ3 的构象激活实验（如 PAC-1 类探针或配体结合）；
- p-MLCK 的磷酸化位点；
- 划痕与 Transwell 实验中细胞增殖的对照数据；
- 基底动脉重构的形态学定量（壁厚、管腔直径、中膜/管腔比、胶原）；
- SMTg 的真实构建策略（转基因还是敲入）与表达水平定量；
- EC50 的拟合模型与 95% 置信区间；
- 资助来源与原始数据（Western blot 原图、图像原始文件、每周血压记录）的存放。

**最关键的三条修改建议**

1. 补通道层面的证据并把标题降级：至少给出一组膜片钳氯电流（AngII ± TMEM16A 过表达/敲低）与一次通道阻断剂实验，若条件允许再加 [Cl−]i 荧光测定；若这些做不了，标题的 "in a WNK1-dependent manner" 应改为 "is associated with reduced WNK1 phosphorylation"，摘要中 "via inhibiting WNK1" 应改为 "possibly via"，全文删除"氯通道"作为机制解释的表述。
2. 报告血压并重做体内比较：给出两组四周内的收缩压曲线与终点值，说明是否匹配；若血压不匹配，应以血压匹配的亚组重新比较迁移信号，或改为在离体基底动脉上做压力肌动图。同时统一动物数（5 或 6），说明随机化与盲法的具体做法（谁分组、谁读数、何时揭盲），并补血管重构的形态学定量，否则结论中"减轻重构"应删去。
3. 修正试剂与序列并补齐定量：核对 MLC20 与 MLCK 的抗体货号（ab76092 不能同时对应两个蛋白），补 WNK1/p-WNK1 抗体与磷酸化位点，重写 ROCK2 siRNA 序列（去掉空格、说明长度），统一 SMTg 的命名并交代构建策略；补免疫荧光强度的定量方法与阴性对照；补 p-MLCK 的位点；把"用 Prism 做盲法分析"改为真实的盲法流程；补资助声明与原始数据存放。

DeepSeek
