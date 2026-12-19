# 帕纳替尼通过抑制脂肪组织巨噬细胞炎症调节肥胖小鼠的代谢表型（*Frontiers in Pharmacology*，2022）
证据基础：全文（*Frontiers in Pharmacology*，2022；DOI: 10.3389/fphar.2022.1040999，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 统计方法段与实际检验对不上，还留了一个从未使用的检验

「Statistical analyses」写「unpaired two-tailed Student's t-test or one-way analysis of variance (ANOVA) followed by Bonferroni's multiple comparisons post hoc test with a 95% confidence interval. Correlation analyses were performed using the Pearson correlation test」。全文结果部分没有任何一处相关分析，既没有报告 r，也没有报告 P，Pearson 这一句因此是悬空的（或者是某张被删掉的图留下的尾巴）。图注一侧的问题更具体。Figure 1 的图注写「Statistical comparisons were performed with RM two-way ANOVA with Bonferroni's multiple comparisons test. (G–I) and one-way ANOVA (B–J) followed by Bonferroni's multiple comparisons post hoc test」，括号的位置使读者无法判断 (G–I) 是指"RM two-way ANOVA 用于 G 到 I"还是别的；而 GTT 与 ITT 的时间曲线是 G 与 I，对应的曲线下面积是 H 与 J，把面积柱状图放进"RM two-way ANOVA"的范围里在方法上说不通。Figure 5 的图注写「(C–E) IL-1β, IL-6, and IL-10 mRNA transcription」，统计句却写「one-way ANOVA (B–D)」，漏了 E 而多算了 B。Figure 3 用「# p < 0.05, ### p < 0.001」表示与 ob/ob + vehicle 的比较，而组间只有两组的 t 检验却沿用了四组图的符号体系，读者需要反复回到图注才能确认每个符号指向哪一组。

### 同一批动物，n 在五张图之间跳了三次

在体实验写明「divided into four groups randomly with five animals per group」，即每组 5 只、四个组共 20 只。图注却给出至少三种不同的样本量：Figure 2 为「n = 5」；Figure 4 的 B、C 为「n = 5」而 D–K 的炎症因子 mRNA 为「n = 4」；Figure 6 的 A–D 为「n = 6」，Figure 7 的 C 为「n = 6」而 D–I 为「n = 4」，Figure 8 为「n = 4」。同一批 20 只动物，mRNA 检测少了一只、细胞实验又多出两只，全文没有任何一句解释样本量为何变化，也没有说明细胞实验的 n 是独立生物学重复还是同一批细胞的复孔。Figure 4 与 Figure 2 用的是同一批脂肪组织，一份 RNA、一份切片，n 却不同，最可能的解释是某份 RNA 质量不合格被剔除，而这类信息按惯例必须写在图注或结果中。样本量在图注之间不连贯，是审稿最容易发现、也最容易弥补的一类问题，它出现在五张图里，说明全文没有做过统一的 n 核对。

### 基因与蛋白的书写方式在同一段里换了三种

Figure 6J 的图注写「verify FGR, HCK, Lyn, CSFR, Fyn, FGFR, and ABL mRNA expression levels」，正文对应句写「we confirmed the expression of Abl1, Fgr, Hck, Lyn, and Csf1r gene in BMDM; furthermore, except of Fgfr1, which was expressed in adipose tissue, the rest of these targets could hardly be detect in adipose, liver or skeletal muscle tissues」。同一批数据，图注用全大写（人类基因命名法）、正文用首字母大写（啮齿类命名法），二者混用；「CSFR」在正文里是 Csf1r，「FGFR」在正文里是 Fgfr1；而图注里的「Fyn」在正文中完全没有出现，正文里也没有对应的检测结果。基因命名不统一在读图时会造成实质障碍：读者无法确定"CSFR 阳性"指的是 Csf1r 还是某个 CSF 受体家族成员，也无法知道 Fyn 的结果是被漏写还是被合并。对一篇以"靶点谱"为核心论证的文章，靶点名字的准确性就是论证本身。

### 方法描述的用词与单位有多处需要校对

「Histology and immunohistochemistry staining」开头写「Four% paraformaldehyde-fixed paraffin-embedded murine tissues」，规范写法是 4% paraformaldehyde；「Biochemistry analysis」写「centrifuged at 1000 x g for 20 min」，相对离心力应写作 ×g 且需说明转子；「Western blot」写「ImageJ4.1 software was used to quantify the immunoreactive bands」，ImageJ 的版本号通常写作 1.4x 或 1.5x，4.1 既非 ImageJ 也非 Fiji 的常见版本号；「Cell culture」写「At day 8–12, mature adipocytes can be identified by 60% Oil Red-O solution」，油红 O 的工作浓度一般表述为 0.5% 母液按 3:2 稀释（即约 60% 稀释度），直接写"60% 溶液"会被读成 60% 质量浓度的染液；「qPCR」段写「The fold change … was calculated using the 2−ΔΔCT method」，上标在转档中丢失，但正文也没有用文字说明是 2 的负 ΔΔCt 次方。Figure 6 的图注两处把 vehicle 拼成「vehical」，Figure 3 与 Figure 6 的显著性标记「n. s.」中间多一个空格。这些错误单看都是校对付出的成本，但集中在方法部分时，会让读者对该部分的每一句都产生怀疑，包括那些本来写得准确的句子。

### 声明性信息齐备但都不实质

「Data availability statement」全文为「The raw data supporting the conclusions of this article will be made available by the authors, without undue reservation」——没有仓库地址、没有编号、没有代码，也没有说明"raw data"包含哪些层面（原始 western 胶片、流式 fcs 文件、切片全景扫描）。「Ethics statement」为「The animal study was reviewed and approved by Sun Yat-Sen University Animal Care and Use Committee」，没有批准编号，也没有说明是否遵循 ARRIVE 清单；正文虽然引用了 GB/T 35892-2018 并写了安乐死方式（戊巴比妥钠 200 mg/kg 腹腔注射），但缺随机化实施记录、盲法判读记录与 humane endpoint 定义。「Author contributions」与「Funding」写得较完整，资助来源多达十余项，但没有一句说明资助方在研究设计、数据分析或投稿决定中是否起作用。「Supplementary material」只给了一个 Frontiers 站内链接，Supplementary Table S1（引物）与 S2（靶点 qPCR 的 CT 值）不在文本内；对一篇把"靶点表达谱"作为机制支点的论文，引物序列与 CT 值恰恰是最需要随文公开的两张表。

### 摘要、讨论与结论三处的强度不一致

摘要与结论的语气是完成时与确定性的：摘要写「Here we discovered」「These results suggested」，结论写「These data provided unequivocally evidence to support the therapeutic effect of ponatinib in obesity-related metabolic disorders」。讨论的语气则是限定性的：「Unfortunately, this study could not further explore the effect of ponatinib on NASH due to the limitations of the ob/ob mouse model」「there are still some counterproductive targets in the target list of ponatinib」。同一篇文章里，讨论承认模型无法评价 NASH、承认靶点谱内部存在相互抵消的成分，结论却用 unequivocally 一词收束，中间没有过渡句解释这些限定如何被吸收。此外，图形摘要被编号为「Figure 9」并在结论句中被引用（「Figure 9, Graphical abstract」），而正文的八张图都是有数据的图，把示意图排进图序会让"图 9"在检索与引用时产生歧义。

### 无法核实（需补充材料）

Pearson 相关分析对应的数据与图（正文无）；各图 n 差异的原因与剔除记录；细胞实验 n 的性质（生物学重复或技术复孔）；Fyn 的检测结果；Supplementary Table S1 的引物序列与 S2 的 CT 值；动物伦理批准编号；随机化与盲法的实施记录；资助方在研究中的角色；原始数据与代码的存放位置。以上在正文与可见材料中均缺失，本批判无法核实。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML 抽取，含 Frontiers 特有的「Publisher's note」「Ethics statement」「Data availability statement」等结构化板块，说明它对应的是出版方网页版本的正文，但没有 PDF 的页码与卷期页眉，因此无法据此判断是否存在排版层面的差异。元数据中没有 peer_reviewed 字段，本文是否经同行评审无法由文本确认。正文没有交代该刊采用的评审类型（Frontiers 常见的是署名互动评审，但本文未声明评审人姓名或评审报告），也没有出现预印本、勘误、更正或版本更新的说明。通讯作者、单位与投稿日期在文本中均未保留，责任作者无法从所据材料确认。综上，本批判只就已见文本立论。

DeepSeek
