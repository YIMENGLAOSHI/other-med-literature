# 葡萄糖胺引发的独特细胞壁合成反应决定致病相关真菌细胞分化（*PLoS Genetics*，2021）
证据基础：全文（*PLoS Genetics*，2021;17(10):e1009817；DOI: 10.1371/journal.pgen.1009817）

## 第二遍：证据强度、偏倚与结论边界

### 标题的"致病相关"与作者自己引用的文献方向相反

Introduction 明确写道 "yeast morphology is essential for its infection, whereas hyphae are rarely observed in the clinical setting"，并接着引述 "hyper-activation of hyphal formation by overexpressing Znf2, the master regulator of filamentation, not only abolished cryptococcal virulence but also induced efficient host immune protection against fatal yeast infection"。按这两句，菌丝形态在感染过程中罕见，且过度菌丝化是减毒表型。文章却把体外 2% GlcN 琼脂上长出的菌丝（GIF）命名为 "pathogenicity-associated fungal cellular differentiation"，摘要与作者摘要反复使用 "pathogenicity-related dimorphism"、"pathogenicity-associated"。全文没有任何感染实验：无动物播散模型、无真菌负荷、无生存曲线、无组织病理。因此"致病相关"是一个引用层面的定位，不是本文测到的属性；而当所引文献本身指向"菌丝与致病性负相关"时，这个定位还需要额外论证才能成立。

### Znf2 的上下游关系被两条方向相反的推论合并

一条线是：znf2Δ 中 GlcN 不再诱导细胞壁基因（"we did not detect any GlcN-induced cell wall-related gene that displayed signiﬁcantly differential expression"，S3D），据此认为细胞壁反应不依赖 Znf2。另一条线是：用 CR 压制细胞壁反应后 "the expression of ZNF2" 显著下降（Fig. 2J），据此认为细胞壁反应在 Znf2 上游。两条推论的前提不同（一条是缺失 Znf2、一条是化学抑制），合起来被写成 "the cell wall synthetic response is upstream of, and required for, the activation of ZNF2"。可是 CR 是一种会结合几丁质的染料，1% 浓度下（见 Fig. 2H、2J 与 TEM 方法所述）对细胞的普遍影响无法排除；若 CR 只是普遍压低转录，ZNF2 下降就不构成"上游"证据。真正能切开这个结的是时序实验（细胞壁基因诱导与 ZNF2 诱导谁先出现）或上位性实验（在 znf2Δ 中过表达细胞壁通路看能否绕过），两者都没有。

### Gis1 从"必需"走到"指示"缺一步

Gis1 的证据分三层：gis1Δ 在 GlcN 下细胞壁变薄且 GIF 减弱（Fig. 3I、3B），说明它必需；FACS 分选 mCherry 高/低各 10% 后，高表达群细胞壁更厚（Fig. 3H），说明表达量与壁厚相关；Gis1-mCherry 在丝状生长阶段下降（Fig. 3E），说明它是前丝状期富集。要把它当作"指示分子"（indicator），还需要一步：表达量能否定量预测壁厚或分化进程。现有设计里，分选本身按荧光强度分组，高表达群可能同时富集了体积更大、细胞周期更晚或代谢更活跃的细胞；作者用壁厚/直径做了归一化（"normalized cell wall thicknesses (cell wall thickness/cell diameter) were calculated"），这一处理是对的，但仍未排除分选造成的状态差异。反向实验——过表达 GIS1 是否足以在无 GlcN 时加厚细胞壁——也没有做。因此 Gis1 目前是"必需的表面蛋白"，"指示分子"这一功能定位略高于数据。

### 磷酸化位点的功能结论缺蛋白丰度这道最基本的对照

对 Skn7 的论证是：磷酸化蛋白质组显示 Mpk1 缺失后 Ser335 磷酸化下降，把该位点突变为丙氨酸后不能回补 GIF（Fig. 6D），而回补野生型可以。缺口在于：全文没有给出 Skn7-S335A 蛋白的表达量或稳定性检测（无 anti-Skn7 免疫印迹），因此"不能回补"可能只是因为突变蛋白折戟、被降解。对 Crz1，作者自己报告 S569A 不影响 GIF（S7 Fig），却仍写 "Mpk1 likely phosphorylates Crz1 in a direct manner (Fig 5B)"，紧接着又说该磷酸化"is not important for its function"——"直接磷酸化"与"磷酸化不重要"并列，读者无法判断这条修饰到底承担什么。更根本的是，全文没有任何体外激酶实验（纯化 Mpk1 加底物肽），"direct"一词完全由磷酸化蛋白质组加基序推断；基序富集（Fig. 5C 的 +1 位脯氨酸）是群体层面的统计特征，不能替代单个位点的生化验证。

### "在不同隐球菌病原中保守"只覆盖两个种、三项表型

摘要写 "the ability of Mpk1 to coordinate the cell wall response and GIF activation is conserved in different Cryptococcus pathogens"，讨论写 "conserved cell wall biosynthesis-dependent fungal differentiation commitment mechanism"。实际数据是：C. neoformans H99 为主，C. gattii 只做了三件事——GlcN 下壁厚增加（S3E）、CR 可阻断 GIF 与壁厚增加（S3F）、mpk1Δ 不能形成 GIF（S3G）。C. gattii 没有转录组、没有磷酸化蛋白质组、没有 Gis1 同源物的功能验证，也没有 Skn7/Crz1 的遗传学。以两个种、其中一种只做表型，支撑"conserved"是可以的；但支撑摘要里"在多种隐球菌病原中保守"的复数表述，证据偏薄。文中还引用了"diverged ... more than 16 million years ago"来强调跨度，跨度的说服力取决于表型数量，而不取决于分化时间。

### 宿主侧的前提完全没有被触碰

整篇文章的生物学意义依赖于"宿主或环境中的 GlcN 能达到实验所用浓度"。实验浓度是 2% GlcN（固体培养基），而全文没有测定感染部位（肺、脑）或土壤、鸟粪等自然生态位中的 GlcN 浓度，也没有讨论 C. neoformans 是否能从宿主多糖降解释放 GlcN。Introduction 只说 GlcN 是"the monomer of cell wall chitosan"，这是化学来源而非生态来源。缺少这一环，"GlcN 诱导的分化在感染中何时发生"就无法回答；而文章标题与摘要正是把这一体外现象直接放进了致病性语境。

### 无法核实（需补充材料）

任何感染模型的毒力数据；CR 处理是否为普遍转录抑制的对照（如其他染料或渗透压对照）；Skn7-S335A 与 Crz1-S569A 蛋白的丰度与稳定性；体外 Mpk1 激酶实验；C. gattii 的转录组或磷酸化数据；宿主组织或环境样本中的 GlcN 浓度；Gis1 过表达是否足以诱导细胞壁加厚——均无数据，本批判无法核实。

DeepSeek
