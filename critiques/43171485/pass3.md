# HADHA 乳酸化开关使其由组蛋白去乙酰化酶转为 FAO 激活因子，从而阻止心脏再生（*Science Advances*，2026）
证据基础：全文（*Science Advances*，2026；DOI: 10.1126/sciadv.ady7392，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### Fig. 7 的图注把子图字母 (N) 用了两次

Fig. 7 的图注末尾按顺序列到 "(M) Heatmap and pileup of ATAC-seq signals ± 3 kb around TSS in WT mice treated with AZD 3965 and H4K5R" 之后，紧接着是 "(N) Selected genome views for ATAC-seq and genome views are on the same vertical scale. (N) mRNA expression of cell cycle–related genes in hearts of WT and H4K5R mice were detected by quantitative reverse transcription (qRT)–PCR"。

子图字母 (N) 出现了两次，而正文引用这张图的最后一条数据时写的是 "the mRNA expression levels of these genes were markedly up-regulated in heart tissues from H4K5R mice (Fig. 7O)"。也就是说，正文认为存在一个 (O)，图注里却没有 (O)。读者要么找一个不存在的子图，要么把两个 (N) 中的一个当成 (O)——而这两者（ATAC-seq 基因组视图与 qRT-PCR 柱图）是完全不同的数据，弄混之后，"染色质可及性升高"与"mRNA 升高"之间的对应关系就无法核对。

同一张图的图注在统计说明里列了 "(D), (F), and (O)" 三处用 two-way ANOVA，其中 (O) 同样是图注里不存在的字母。这处错位说明图注与正文的编号没有做过一次统一校对。

### 拼写与术语的错漏集中在讨论段

讨论在总结机制时写 "This functional switch increases HAK5ac, reduces chromatin accessibility at cell cycle loci, and enforces CM proliferative arrest"。HAK5ac 应为 H4K5ac——把最核心的效应分子名写错了，而这句话正是全文机制的总括句。

同一个机制段落里还有两处："whereas week binding energies were predicted between HADHA and histone H3"（week 应为 weak）；"11 unique peptides corresponding to 10 proteins shown incresead lactylation in MCT1 cKO hearts"（incresead 应为 increased）。乳酸化组那一段的数字（1004 个肽、452 个蛋白、11 个肽、10 个蛋白）是全文筛选的起点，偏偏出现在这句有拼写错误的句子里。

术语层面有一处混用值得指出：全文交替使用 "CM"（cardiomyocyte）、"NMCM"（neonatal mouse cardiomyocytes）、"ACM"（adult cardiomyocytes），三者在 Methods 里都有定义，用法基本规范；但 "CM-specific MCT1 knockout" 与 "MCT1 cKO" 在正文里指同一批小鼠，而 Fig. 3 的图注又把同一批小鼠写成 "MCT1 cKO and wild-type (WT) mice"，同一节里对照组的名字在 "MCT1f/f" 与 "WT" 之间来回切换。对一个以 floxed 同窝为对照的实验，对照组被叫作 WT 会造成误解——它们不是野生型，而是带两个 loxP 位点的同窝对照。

### 组学图注完全没有 n 与阈值

Fig. 4 的图注在列出 (G) 到 (N) 之后，统计说明只写 "two-way ANOVA with q values adjusted for FDR [(A), (K), (N), and (L)], unpaired Student's t test [(D) and (I)], and one-way ANOVA with q values adjusted for FDR (F)"。

其中 (J) 是脂质组（"Log2 fold changes in lipid species"），(H) 是六份样本的 PCA，两者都没有统计说明；(I) 与 (K)、(L) 的 n 写作 "n = 3 mice each group"，而 (H) 的 "six extracts" 是否对应三对三，图注没有说。(M)、(N) 是 [U-13C] 乳酸的 TCA 标记，图注完全没有给 n——这一组恰是"乳酸是信号而非燃料"这一判断的唯一依据。

Fig. 5 的图注同样：乳酸化组与蛋白组的散点图 (B)、韦恩式计数 (C)、通路富集 (D)、位点表 (E) 四张子图没有任何统计参数，没有说每组几只、重复几次、肽段鉴定的 FDR 阈值是多少、差异乳酸化的判定标准是倍数还是检验。以 452 个蛋白这一数字作为筛选前提的图，其判定规则必须写在图注或方法里。

### 数据与材料可得性的声明在可见文本中缺失

Science Advances 的体例通常在正文末尾设 "Acknowledgments" 与 "Data and materials availability" 两节，交代基金、作者贡献、利益冲突与数据存放位置。本批判所据文本（自标题至 References 之前）中没有出现这两节：既没有基金编号，也没有蛋白组、乳酸化组、ATAC-seq 的存放编号（ProteomeXchange、GEO 或类似仓库），也没有说明自建的 H4K5R、HADHA K415R/T 小鼠品系是否可以索取。

这一点对本文影响不小。全文的起点是"452 个蛋白乳酸化下降"的筛选，终点是 HADHA K415 这一个位点；从 452 到 1 的选择过程（阈值、通路富集、pFKla 预测、抗体可用性）如果没有原始数据与判定规则，任何人都无法复核"为什么是 HADHA 而不是别的蛋白"。而 H4K5R、K415R/T 这三个自建品系，正是后续全部功能实验的基础，能否获取决定了这些实验能否被重复。

需要说明的是，这一缺失可能是文本抽取造成的（该刊的这两节有时排在参考文献之后），本批判只能就所见文本作判断。

### 伦理与动物报告的完整性

动物伦理这一处写得比本批多数论文规范：Methods 给了明确编号 "approved by the Animal Care and Ethics Committee of Sun Yat-sen University (SYSU-IACUC-2021-000857)"，并注明遵循 "the National Institutes of Health Guidelines on the Care and Use of Animals"；品系来源也逐一写明（MCT1 flox/+ 来自 GemPharmatech，编号 T009176；α-MHC-Cre、α-MHC-MerCreMer、R26R-Confetti 由 N. Cao 提供）。

缺的是三样。其一，2021 年的批件覆盖的是当时已有的实验方案，而本文包含多个 2024–2025 年才构建的定点突变品系与新的诱导方案（如 4 周龄他莫昔芬诱导后在 8 周龄做 LAD 结扎），批件是否涵盖这些后续方案，正文没有说明。其二，全文没有出现 ARRIVE 的字样，也没有随机化、盲法、样本量依据与 humane endpoint 的描述——而这是一篇有六个在体模型（新生鼠给药、成体给药、AR、MI、MCT1 cKO、MCT4 cKO、三个突变品系）的论文。其三，手术细节写得偏少：LAD 结扎的麻醉、通气、开胸方式、结扎位置确认、术后镇痛均未交代；心尖切除（AR）的比例（切除多少）也没有写，而 AR 的切除量直接决定再生应答的幅度。

### 无法核实（需补充材料）

基金来源与资助方角色；蛋白组、乳酸化组、ATAC-seq 的数据存放编号；自建小鼠品系的可获取性；各图 P 值与 q 值的对应关系；组学分析的重复数、鉴定 FDR 与差异判定阈值；(J)、(H)、(M)、(N) 四张子图的 n；谱系追踪的切片与视野计数规则；动物随机化、盲法与样本量依据；ARRIVE 条目；LAD 结扎的麻醉与术后管理、AR 的切除比例；IACUC 批件对新增品系与方案的覆盖；同行评审的具体形式。以上在可见文本中均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法从版式判断所见是出版方定稿还是接收稿。文本中没有出现任何同行评审信息——既没有致谢审稿人的段落，也没有评审文件可获取的说明，因此该刊对本文采用何种评审形式（单盲、双盲或发表评审记录）无法核实。正文与可见部分中未见预印本、勘误、更正或版本更新的文字；`## Competing interests` 之类的利益冲突声明与基金清单在可见文本中同样缺席（见上一节），因此利益冲突与资助来源均无法核实。图中信息显示"Created in BioRender. J.T. (2026)"的图示授权，说明图片经过专业重绘，但不涉及版本信息。

DeepSeek
