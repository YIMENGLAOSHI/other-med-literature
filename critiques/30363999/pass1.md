# ABCC4 变异修饰中国南方人群川崎病易感性（*Disease Markers*，2018）
证据基础：全文（*Disease Markers*，2018；DOI: 10.1155/2018/8638096，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 两个方向相反的位点被合成为一个"风险基因型"计数

本文的核心卖点是合并分析：「Compared with the patients with 0–4 ABCC4 risk genotypes, the patients with 5-6 ABCC4 risk genotypes had a significantly increased risk of KD (adjusted OR = 1.63, 95% CI = 1.07–2.47)」。但 Table 2 显示，六个位点里只有两个有统计学信号，而这两个的方向相反：rs7986087 的 CT/TT 是危险型（adjusted OR=1.30，1.05–1.60），rs868853 的 T 携带者是保护型（adjusted OR=0.74，0.59–0.92）。把危险型等位基因与保护型等位基因一起计入同一个"风险基因型"计数，等于在同一个评分里同时加分与减分，两个效应会相互抵消。更关键的是，Table 2 与 Table 3 都没有定义"risk genotypes"具体指哪六个基因型：读者无法知道 rs868853 的 T 是以"危险"还是"保护"入账，也无法复算"5–6 个"这一分层。切点取在 5/6 也没有任何依据——为什么不是 3、4 或 6？在一个每位点贡献微小、且方向上互相冲突的评分里，切点的选择足以决定 OR 的大小与显著性。

### 摘要写的亚组是"冠脉病变"，结果里的显著亚组是"无冠脉病变"

摘要写「this risk was more significant in the subgroups of females, subjects aged 12–60 months, and individuals with coronary artery lesions」。结果 3.3 节写的是：「those carrying 5-6 risk genotypes had a higher risk in the following groups: individuals aged 12 to 60 months old (adjusted OR = 1.65, 95% CI = 1.05–2.59), females (adjusted OR = 2.69, 95% CI = 1.43–5.03), and individuals with NCALs (adjusted OR = 1.77, 95% CI = 1.18–2.63)」。NCAL 是"无冠脉病变"，与摘要的"冠脉病变"正好相反；Table 3 中 CAL 一行的 adjusted OR 是 1.39（0.78–2.47，P=0.2619），CAA 一行是 1.84（0.94–3.60，P=0.0748），两者都不显著。也就是说，合并基因型评分只在"没有冠脉病变"的患儿中显示关联，在有冠脉病变的患儿中不显示。这一结果的含义与摘要所说的相反：它提示评分与"是否发生冠脉并发症"无关，甚至可能方向相反。摘要把 NCAL 写成 CAL，读者得到的是完全不同的结论。

### rs868853 的对比标签与等位基因方向都被写反了

摘要写「the rs868853 T variant genotype was associated with significantly lower susceptibility to KD (adjusted OR = 0.74, 95% CI = 0.59–0.92 for rs868853 CT/CC)」。这里的标签"CT/CC"意为"CT 与 CC 合并后与 TT 相比"，即把 T 纯合作为参照；而句子的主语是"T variant genotype"，读者会理解为"携带 T 者风险更低"。Table 2 的实际结构是：CC 18/18（参照，OR=1.000）、CT 228/181（OR=1.28，0.56–2.54，不显著）、TT 529/575（OR=0.92，0.48–1.80，不显著），"Recessive"一行给出 246/199 与 OR=0.74。三档单独比较没有一档显著，唯一显著的是把 CC 与 CT 合并后与 TT 比较。更麻烦的是，CC 这一参照格在两组各只有 18 人（2.32% 与 2.33%），以 18 人为参照去估计两个 OR，置信区间必然宽到无法解释（0.48–2.54 与 0.56–2.54 正是这种宽度的表现）。这样的位点被写成"与显著更低的易感性相关"，读者不会意识到它其实是一个"参照格只有 18 人、两个单独比较都不显著、只有合并后才显著"的脆弱结果。

### 一处置信区间的上限小于下限

Table 2 中 rs7986087 的 TT 行写「30 (3.87) 37 (4.78) 0.88 (0.54–1.45) 0.6160 0.90 (0.55–0.48) 0.6794」——校正后的 95% CI 是「0.55–0.48」，上限 0.48 小于下限 0.55。这在任何统计软件里都不会输出，只能是录入或排版错误；但它出现在一张承担全部主结果的表里，且同一行的粗 OR 置信区间（0.54–1.45）是正常的，说明错误只发生在校正列。这类错误读者无法自行修正：无法判断正确的是 0.55–1.48 还是 0.48–0.55，也就无法判断该行的 P=0.6794 是否可信。

### 六个位点、四种模型、三个分层变量，没有任何多重性校正

统计方法只写「P values less than 0.05 were considered statistically significant」，没有声明主要分析、没有声明比较次数、没有做 Bonferroni 或 FDR。实际比较的规模是：6 个位点 × 4 种模型（杂合、纯合、显性、隐性）× 2 套（粗、校正）≈ 48 次，加上合并评分的 1 次、分层表 3 个变量 × 3 档 ≈ 9 次，总计近 60 次。在这个量级下，rs7986087 显性模型的校正 P=0.0161 与合并评分的 P=0.0229 都不足以在严格校正后存活；唯一相对稳健的是 rs868853 的 P=0.0067，但它建立在 18 人的参照格上。作者在摘要里把两次 P<0.05 作为两个独立发现并列陈述，没有提及比较次数。

### 位点筛选标准与实际观察到的频率不符

「2.2. SNP Selection and Genotyping」列出三条标准，第二条是「the minor allele frequency (MAF) was reported in HapMap in Southern Chinese descendants and was not less than 5%」。但 Table 2 的实测频率与此不符：rs3765534 的 TT 在病例与对照中各只有 1 例（0.13%），rs868853 的 CC 各只有 18 例（约 2.3%）。以 774 例对照计，2.3% 的基因型频率对应的小等位基因频率远低于 5%，直接违背了作者自己设定的入选门槛。同一节还写「The selected SNPs satisfied most of these criteria」——"most"意味着有些标准并未满足，却没有说明哪一条被放弃、为什么。对于一项以 tag/功能位点筛选为前提的关联研究，入选标准的实际执行情况决定了结果的可解释性：若位点是"事后"从数据里挑出来的，多重比较的问题会更严重。

### 无法核实（需补充材料）

"risk genotypes"具体包含哪六个基因型、rs868853 的 T 以危险还是保护入账；5–6 这一切点的依据；rs7986087 TT 校正 OR 置信区间的正确值；基因分型的 call rate、覆盖深度与变异检出流程；六个位点的实测 MAF 与 HapMap 报告的对比；是否做过 LD 与单倍型分析；筛查总数与拒绝参与人数；CAL/CAA 的 z 评分切点与判读方式；是否做过任何多重比较校正。以上正文与表格均未提供，本批判无法核实。

DeepSeek
