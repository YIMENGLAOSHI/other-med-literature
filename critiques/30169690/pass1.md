# 母婴剥夺经表观遗传编程第二击应激诱导的 Reelin 表达增强成年大鼠情境恐惧记忆（*The International Journal of Neuropsychopharmacology*，2018）
证据基础：全文（*The International Journal of Neuropsychopharmacology*，2018；DOI: 10.1093/ijnp/pyy078，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 窝仔才是实验单位，统计却按个体算

标题为 "MD Procedure (First Stress)" 的一段写 "each pup was randomly assigned to either the MD group or mother‑reared control (MRC) group"，随即又说 "6 same‑sex rats were housed in each cage until PND 90"。母婴剥夺是整窝操作：同一只母鼠的全部幼仔每天同时被移走 3 h，处理施加在窝这一层，而不在幼仔这一层。把同窝幼仔逐一随机分到两组，再以幼仔为独立样本做 t 检验（如测试日 t(15) = 3.00），等于把窝内相关当成零。全文没有给出母鼠（窝）的数量，也没有在任何模型中加入窝作为随机效应。若每窝只贡献 1–2 只幼仔进入同一组，有效样本量接近窝数而非 7–10；若同窝幼仔被分到两组，则两组共享母鼠与笼位，处理效应与窝效应完全混淆。Figure 2 图注写的 "n=7–10 per group" 是幼仔数，不是独立重复数。

### 电生理与形态学把切片当独立样本

"Electrophysiological Recordings" 一段末尾写 "Each group consisted of 4 to 5 slices obtained from 4 rats"，结果却报 "Two‑way ANOVA revealed a significant interaction between MD and the second stress (F(1,280) = 9.64, P < .05)"，并在组间比较中给出 Tukey‑t(280)。280 这一自由度只能来自把每张切片当作独立观测（4 组 × 4 鼠 × 4–5 片）。同一只鼠的多张切片共享动物层面的变异，把它们平铺进误差项会人为放大分母自由度、压低标准误，p 值随之变小。树突棘密度一节同样如此："n=7–19 slices from 4 rats for each group" 却做 F(1,60)。每组只有 4 只动物，本质上是 n=4 的设计，却以 n≈16–20 的切片数做检验；"第二击应激进一步增强 LTP" 这一核心结论的统计基础因此偏薄。正确做法是以动物均值作为观测值（n=4），或使用嵌套/混合模型把切片作为动物内的重复测量。

### 药理学干预做在了对照鼠身上，不是模型鼠

标题为 "Hypomethylation and Hypermethylation of the Reelin Gene Showed Opposite Effects on Contextual Fear Memory in Adulthood" 的一段明确写 "through performing intra‑CA1 microinjections of zebularine or L‑methionine in adult MRC rats"，"Intra‑CA1 Infusion" 一段也写 "MRC rats received a single infusion every day for 7 consecutive days before CFC"。也就是说，去甲基化抑制剂与甲基供体只给了从未经历母婴剥夺的正常鼠。这能证明"改变 Reelin 甲基化可以改变情境恐惧记忆"，但不能证明"母婴剥夺所致恐惧记忆增强是由 Reelin 低甲基化介导"——后者需要在 MD 鼠身上用 L‑甲硫氨酸把甲基化抬回去、并观察表型是否被逆转。全文没有这一组。缺少"在模型动物中逆转表型"的实验，标题里的 "via epigenetically programming" 就只是一个与数据相容的假设，而不是被检验的机制。

### 药物的剂量、靶点与作用时程都没有验证

"Drugs" 一段只给浓度（zebularine 600 ng/mL、L‑甲硫氨酸 100 μg/mL）与溶剂（10% DMSO 稀释于生理盐水），没有给每侧实际注入的质量，没有剂量梯度，也没有说明这两个浓度为何足以抑制或促进甲基化。"Intra‑CA1 Infusion" 一段写连续 7 天、每天 2 μL、0.5 μL/min，注射后留针 3 min。全文没有任何全局 5‑甲基胞嘧啶水平、DNMT 酶活性或靶基因特异性的验证，也没有 Reelin 敲低/过表达的对照。zebularine 是广谱 DNMT 抑制剂，其行为效应完全可能通过 Reelin 之外的基因实现；在缺少基因特异性操作的情况下，把行为差异归给 Reelin 甲基化是选择性归因。"The effects of drug treatment on Reelin DNA methylation were evident in our results" 一句也没有说明甲基化是在给药后第几天、相对 CFC 的哪个时点测的。

### 冻结行为的测量方法完全缺失

"CFC Procedure (Second Stress)" 一段只说 "all the conditioned rats were returned to the chamber for 5 minutes to test for long‑term contextual fear"，全文没有定义冻结（freezing）的判定标准、采样方式（连续观察还是时间采样）、评分者是否盲法、是否使用自动追踪软件。结果段的 "freezing level"（Figure 2B、Figure 4D）因此没有任何可复现的操作定义。对一篇以冻结百分比作为唯一行为终点的论文，这等于把最核心的测量交给读者想象。

### 统计写法与显著性水平内部不一致

"Statistical Analysis" 一段列举 "an unpaired t test, multiple t tests, ANOVA for repeated measures, 1‑way ANOVA, or 2‑way ANOVA followed by posthoc LSD test or posthoc Tukey test"，未说明何时用 LSD、何时用 Tukey，也未说明 "multiple t tests" 是否校正。结果中多处显著性水平与统计量不匹配：交互作用 F(1,280) = 9.64 报 "P < .05"；F(2,17) = 16.11 也报 "P < .05"；DNMT1 的 t(6) = 5.82 报 "P < .05"，而 Figure 3B 图注写 "\*\*P < .01"；Figure 2B 图注写 "\*\*P < .01"，正文却写 "t(15)=3.00, P < .05"。这些不是排版琐事，它们决定读者能否判断哪几个比较真正达到预设的显著性阈值。此外 "LSD‑t(13)"、"LSD‑t(8)" 这类记号把事后检验的 t 值与 LSD 程序混写，读者无法还原原始输出。

### 无法核实（需补充材料）

母鼠/窝数与每窝进入各组的幼仔数；电生理与形态学的动物层面均值；zebularine 与 L‑甲硫氨酸每侧实际注射质量、在 MD 鼠身上的效果；给药后甲基化检测的时点；全局 5mC 或 DNMT 活性数据；冻结评分规则与评分者信度；Reelin 甲基化所覆盖的 CpG 位点数与引物扩增区域坐标；各图 n 与检验的对应关系——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
