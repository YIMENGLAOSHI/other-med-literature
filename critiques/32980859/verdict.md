# RNF115 缺失抑制自噬体成熟与胃癌生长（*Cell Death & Disease*，2020）
证据基础：全文（*Cell Death & Disease*，2020;11:810；DOI: 10.1038/s41419-020-03011-w）

## 结论汇总

**三条核心问题**

1. **只有一条 shRNA，且肿瘤表型没有回补，整条"敲低—抑瘤"链条依赖单一试剂（第一遍发现，最要害）**：Methods 仅给出靶序列 CGTCTGAATAGAATTAATT，Fig. 1a 以一次 RT-PCR 加 Western 认定其"有效"；回复实验只做到 SQSTM1（Supplementary Fig. S2b），Fig. 5d–f 的荷瘤与腹腔种植没有任何 rescue。叠加接种量在 Methods 的 "3 × 10^6 cells/mouse" 与 Fig. 5 图注的 "4 × 10^6 cells/mouse" 之间不一致、n = 6 无样本量依据、"randomized" 一词之外无随机化方法与盲法记录，肿瘤表型能否重复无法从文本判断。文中另有 "3 × 10^3 cells/well; ﬁve replicates" 与 "three independent experiments" 并存，细胞学与动物学两端的样本量都只给结论不给依据。

2. **自噬阻断与肿瘤抑制是两组平行观测，中间没有实验桥（第二遍发现，最要害）**：全文没有 STX17 回补、没有 ATG5/ATG7 敲低对照、没有用自噬抑制剂复制表型；而 RNF115 作为 E3 连接酶与其底物稳定性之间的因果被 Supplementary Fig. S5 自己的结果否掉（"did not signiﬁcantly affect either ubk48-linked or ubk63-linked STX17 polyubiquitination"），作者以 "another mechanism may be involved" 收尾。半衰期实验（CHX 50 μg/ml，Supplementary Fig. S4）同样没有时间点、没有定量、没有拟合值，"stability" 这一关键词全文没有对应的数字。于是"RNF115 通过自噬促进胃癌生长"里的"通过"二字没有实验支撑，Discussion 末段的 "requires further elucidation" 也承认了这一点。

3. **"tumorigenesis/metastasis"与实测过程不是同一件事，临床段又只有方向没有效应量（第二遍与第三遍共同发现，重要）**：皮下注射已建系 BGC823 测的是异种移植生长，腹腔注射后计数结节测的是种植定植（作者自己写 "peritoneal homing"），两者都不等于肿瘤起始或转移级联。临床端 Kaplan–Meier Plotter 的 876 例只给方向，无 HR、无 CI、无截点定义、无多因素校正，Discussion 却称 "potential independent prognostic factor"；组织芯片的免疫组化只有 "moderate or high"、"diffuse expression pattern" 两句定性描述，没有例数、评分标准与统计；引言里 "evolutionarily conserved" 一句用的是纯人源细胞系，没有任何跨物种数据，也属同一类形容词超前于证据的写法。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**。如需引用，只能这样写："在 HeLa 与 HEK293T 细胞中，RNF115 敲低可导致 LC3B-II 与 SQSTM1 累积、GFP-LC3 与 LAMP1 共定位减少，提示自噬体—溶酶体融合受阻；RNF115 与 STX17 存在共免疫沉淀并影响 STX17 丰度。该文关于 RNF115 抑制胃癌生长与转移、以及其作为胃癌预后因子的结论，因仅用单一 shRNA、缺肿瘤表型回补、且以异种移植生长与腹腔种植代替转移，不宜作为疗效或靶点证据引用。"

理由：立得住的部分是"缺陷定位在融合步骤"。LC3B-II 累积（Fig. 1b, c）、CQ 后不再进一步升高（Fig. 2a, b）、mTagRFP-GFP-LC3 黄色斑点增多（Fig. 3a, b）、GFP-LC3 与 LAMP1 共定位下降（Fig. 3c, d）四条证据指向同一环节，方向一致；ZFYVE1/DFCP1 标记的 omegasome 无变化（Supplementary Fig. S3a, b）说明作者主动排除了"形成阶段"这一竞争解释，这个对照做得对；STX17 的共免疫沉淀与半衰期变化（Fig. 4a–g、Supplementary Fig. S4）把分子身份落到一个具体 SNARE 上。扣分集中在往下游走的两步：把 E3 连接酶身份与 STX17 稳定性之间的因果留空，把细胞表型直接外推为胃癌的成瘤、转移与预后。这两步各用一句话完成，却构成标题与摘要的主体。还要算上一处结构性失衡：全文 5 张主图里有 4 张在讲自噬，肿瘤相关的只有 Fig. 5 一张，而 Fig. 5 恰恰是缺对照最多的那张——证据的重心与主张的重心不在一处。最后是公开性：没有数据可得性声明、没有作者贡献声明，人源组织的伦理信息完全缺失，这些不是"锦上添花"的条目，而是读者判断"这项结果能否被独立复核"的入口。以"自噬融合机制"引用，本文可用；以"胃癌靶点"引用，本文不够。

**无法核实清单**

- 第二条 shRNA 或基因敲除验证：全文未见
- CQ 实验的 ΔLC3B-II 数值与巴弗洛霉素 A1 平行实验：未提供
- STX17 半衰期的拟合值与 CHX 实验重复次数：Supplementary Fig. S4 仅称 "promoted the decay"
- 荷瘤实验的随机化方法、盲法执行、肿瘤重量原始数值与 P 值：正文无数字
- 腹腔种植的结节计数、分布与统计：仅称 "few or no tumor nodules"
- 各细胞系中敲低效率的定量比较：仅称 "signiﬁcantly decreased"
- Kaplan–Meier Plotter 的截点、HR、95% CI 与校正变量：未提供
- GEPIA 肿瘤/正常比较的样本数与检验方法：Supplementary Fig. S6a 无数字
- 组织芯片的例数、评分标准、阅片者一致性及其伦理批件：未提供
- 正常人胃上皮细胞中敲低 RNF115 的影响：未做
- 胃癌组织中 RNF115 与 STX17 蛋白是否同步：未做
- 图 2e 与图 4g 是否做过定量与统计：仅有无标注的印迹
- 统计软件与版本：方法节未写
- 补充图 S1–S7 的原始图像与重复次数：未随文提供

**最关键的三条修改建议**

1. 补第二条独立 shRNA（或 CRISPR 敲除），并在 BGC823 荷瘤模型中做 RNF115 回补；同时统一接种量、给出两组肿瘤重量原始值与 P 值、写明随机化单位与盲法执行方式、报告样本量估算依据。这一项决定 Fig. 5 能否作为表型证据。
2. 做"自噬依赖性"的桥接实验：在敲低细胞中回补 STX17，或以 ATG5/ATG7 敲低作对照，检验肿瘤生长是否随融合功能恢复而恢复；同时给 CHX 追逐设定 0、2、4、8 h 时间点、做条带定量并拟合半衰期，把"stability"落成一个数字。若不做，摘要中"经阻断自噬抑制肿瘤"的因果表述必须删除，只保留两条并行观察。
3. 重写临床段：把 "metastasis""tumorigenesis""independent prognostic factor" 三处措辞改为与实验一致（腹膜种植、异种移植生长、与预后相关），并补 HR、95% CI、截点定义与多因素模型；组织芯片补例数、评分标准与阅片一致性；若补不出，删除预后主张与摘要末句。

DeepSeek
