# IgG Fc 亲和配体及其在抗体相关药物递送中的应用（*Pharmaceutics*，2023）
证据基础：全文（*Pharmaceutics*，2023；DOI: 10.3390/pharmaceutics15010187）

## 第一遍：研究方法与统计

### 表 1 把二十余种配体的 Kd 排成一列，却没有测量条件与抗体亚类

表 1 的构成是四列：Category、Name、Source、Kd、Binding Site。二十余条记录，每条配一个引用，Kd 从 Z domain 的 1 × 10−9 M 到 ApA 的 1 × 10−4 M 一字排开，正文据此写道"the various affinity ligands exhibit a wide range of affinity abilities, with Kd ranging from 1 × 10−9 M to 1 × 10−4 M, which means that different ligands can be selected according to different application scenarios."

问题在于这一列数字不可横向比较。第一，没有测量方法与条件：表面等离子共振、等温滴定量热、平衡透析给出的 Kd 在数值与不确定度上并不同质，而表 1 未标注任何一项；缓冲液 pH 与盐浓度对蛋白 A 与 IgG 的结合影响极大，这类信息在表中完全缺席。第二，没有抗体亚类：正文说蛋白 A（pA）与蛋白 G（pG）"high affinity toward different classes of IgG"，但表 1 只给了一个 Kd 值，未说明测的是 hIgG1 还是混合多克隆 IgG，而 pA／pG 对 hIgG3 的亲和力差异正是下游工艺选型的核心依据。第三，"wide range"被当成优点来陈述：跨五个数量级的亲和力对"按场景选配体"是合理的资源，但对于非共价抗体偶联物，1 × 10−4 M 与 1 × 10−9 M 之间不是"可选择"，而是"能不能用"的差别，这一点正文未做区分。

### "Fc 亲和配体"这个分类被表 1 自己推翻

标题、关键词与第二节的核心定位是"Fc 亲和"：正文写"most of the affinity ligands are proteins and peptides, and the binding site is mainly the Fc region of antibodies"。但表 1 的 Binding Site 一列给出的却是另一个画面：Protein A 同时列出"Fc region (CH2–CH3 interface)"与"Fab region (VH domain)"；Protein G 同时列出"Fc region"与"Fab region (CH1)"；MEP 一栏写"Fc region and Fab region conserved binding sites"。

正文对 MAGNET 的描述进一步确认了这一点："three conserved high-affinity binding sites on the antibody scaffold: two on the light chain of the Fab region and one within the heavy chain of the Fc region"——三个位点里两个在 Fab。而第六节又写"it is crucial that the Fab region of the antibody should not disturbed"，把"不扰动 Fab"当作一条技术要求。于是同一篇文本里存在三套互不相容的表述：标题称 Fc 亲和，表 1 显示多个配体同时结合 Fab，第六节要求 Fab 不被扰动。

这不是命名洁癖。若配体结合 Fab 的可变区，抗体的抗原结合能力可能被直接削弱；若结合 CH1，可能干扰轻链配对。综述把"Fc 特异"当作普适前提去论证"universal"与"broad-spectrum"（正文原词），却在表格里给出了反例而未加辨析。

### 表 2、表 3、表 4 缺的正是做比较所需的列

三张表的标题都很明确：表 2 为"Antibody Delivery by Different Peptide Sequences"，列为 Affinity Ligand、Sequence、Application；表 3 为"Non-covalent antibody–drug conjugates by different linkers and their applications"，列为 Antibody、Linker、Drug、Application；表 4 为"Different active targeting drug delivery carriers and their applications"，列为 Carriers、Linker、Application。

缺的东西高度一致：没有给药剂量、没有偶联比、没有稳定性或释放动力学、没有体外／体内标注、没有动物种属与模型、没有终点与效应量。表 3 尤其刺眼——对非共价 ADC，"药物／抗体比（DAR）"及其分布是判断"均一性"的唯一量化指标，而正文恰好把均一性当作本策略的首要优势（"it can quickly conjugate drugs to site-specific Fc regions to obtain homogeneous non-covalent conjugates"）。一句话主张了均一，三张表里却没有一个 DAR 数值。表 4 更有一行落在本文范围之外：金纳米颗粒一行的 Application 写的是"immunoassays for the detection of target antigens"，属检测而非递送。

### 唯一一个体内药代数字没有出处

第六节写"there are still some achievements that are something to be proud of, such as the half-life of non-covalent ADCs in blood after intravenous injection being equivalent to that of antibody, nearly 7 days."

这是全文唯一一个体内药代动力学数值，而它没有附任何引用（该句所在段落的下一个方括号出现在讨论聚集问题时），没有说明是哪种动物、哪个抗体、哪条偶联物、几只动物、给药剂量多少。"nearly 7 days"这个量级与小鼠体内完整 IgG 的半衰期相符，但文本未标种属，读者无法判断它来自小鼠还是更大型动物，也无法判断它是单次研究的观测还是多研究的概括。作为一个以"非共价结合的稳定性"为核心卖点的综述，把唯一的稳定性量化证据写成一句无出处的插入语，是方法学层面最实质的缺口。

### 疗效比较只有一个倍数，没有统计量

第四节对 MAGNET 的转述是："The efficacy of ADCs was subsequently tested in a mouse model of human lung cancer. The cetuximab-gemcitabine conjugate inhibited tumor growth twice as much as cetuximab, but both bound tumors to a comparable extent, suggesting that the difference in tumor growth inhibition was a direct result of the drug payload."

"twice as much"是全文唯一给出效应量级的疗效比较，但没有样本量、没有 P 值、没有"tumor growth inhibition"的计算方式（是瘤体积变化、还是相对对照的抑制率），也没有说明两组结合的"comparable extent"是如何量化的。"a direct result of the drug payload"这一因果判断，依赖的正是那个未被量化的"comparable binding"。综述在转述原始研究时省略统计量是可以理解的，但当这个数字被用来支撑"非共价偶联不损害抗体靶向性"这一全文论点时，省略就变成了论证缺口。

### 四个氨基酸推出"免疫原性无需考虑"

第二节写"the shortest affinity peptide contains only four amino acids, which means that its immunogenicity does not need to be especially considered when applied in vitro and in vivo."

这是一条没有引用、也没有实验支撑的推论。肽的免疫原性不由长度单独决定：能否被 MHC 提呈、能否形成多价重复表位、是否与载体蛋白形成新抗原，都与长度无关。表 1 中确有四个四肽（DWHW、CEWW、HEYW、RRGW），但表里没有任何一项免疫原性数据。更矛盾的是，同一篇的第六节承认"aggregated antibodies may trigger an immune response when they enter the body, bringing about greater side effects"，摘要也把"favorable toxicity and immunogenicity profiles"列为 Fc 亲和配体的三项既有优势之一。于是"免疫原性无需考虑"这句既是无据推论，又与本文其他两处的谨慎表述冲突。

### 无法核实（需补充材料）

文献检索的数据库、检索式与时间窗；表 1 各 Kd 的测定方法与缓冲条件、所测抗体亚类；各配体对 hIgG1／2／3／4 的亚类选择性数据；表 2、表 3 的给药剂量、偶联比与 DAR；"half-life ... nearly 7 days"的种属、抗体、剂量与出处；"inhibited tumor growth twice as much"的样本量与统计量；四肽免疫原性的支持数据；金纳米颗粒一行与本文主题的关系——正文与可见材料均未提供，本批判无法核实。

DeepSeek
