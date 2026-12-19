# H3K27me3 负向调控 miR-1275 是胶质母细胞瘤细胞胶质诱导的关键环节（*Molecular Oncology*，2019）
证据基础：全文（*Molecular Oncology*，2019；DOI: 10.1002/1878-0261.12525，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复核性

### 摘要把关键药物的作用方向写反了

摘要有这样一句："In a patient-derived glioma stem cell tumor model, a cAMP elevator and an inhibitor of H3K27me3 methyltransferase inhibited tumor growth, induced differentiation, and reduced expression of miR-1275"。GSK J4 是 JMJD3/UTX 这类 H3K27 去甲基化酶的抑制剂，作用是抬高 H3K27me3，这在 `## Results` 中写得很清楚："we applied the selective H3K27me3 histone demethylase inhibitor GSK J1 and the selective EZH1/2 inhibitor EPZ005687"、"GSK J1 induced increases in H3K27me3 and GFAP"，Figure 6F 的免疫组化也显示给药组 H3K27me3 信号升高。摘要却把它写成"H3K27me3 甲基转移酶抑制剂"，方向恰好相反：抑制甲基转移酶会降低 H3K27me3，而全文的机制主线依赖 H3K27me3 升高。这不是措辞轻重的问题，摘要读者若按字面理解，会得到与论文结论相反的机制图景。同一段的 "a cAMP elevator" 指木犀草素，"an inhibitor of H3K27me3 methyltransferase" 指 GSK J4，两个并列的干预被放在同一句里，错误更难被察觉。

### 单位与拼写的硬错

引言中写 "GBM patients have a median survival of only 12–15 s (Stupp al., 2005; Wen and Kesari, 2008)"。胶质母细胞瘤的中位生存是 12–15 个月，写作 "s" 属单位错误；即便考虑抽取过程中可能丢失字符，"12–15 s" 这样的组合在上下文中无法自洽。同段 "even after this standard regiment" 应为 regimen。qRT-PCR 一节的引物标注写作 "The following amplification primers (Life Technologies) were used (50–30)"，把 5'→3' 写成了 50–30，读者无法判断方向。这类错误的共同点是与数字、符号相关的细节，恰好是分子生物学论文中最不该出错的部分。

还有一类系统性残缺：正文多处出现 "targmRNA"、"targproteins"、"GFAP is a direct targof miR-1275"、"as a targfor therapy-induced differentiation"、"a promising targpathway"、"gene senrichment analysis"、"the PRC2_EZH2_DN.V1_DN gene swas observed"。这些像是把 "target" 与 "set" 截断后与后词黏连，同一形态反复出现十几次，更可能来自排版或文本转换环节而非作者手稿。笔者把它们记在此处，但不作为作者写作能力的判断依据；需要指出的是，本文在 PMC 正文中的可读性因此明显低于同刊其他文章，任何逐字引用都应回到出版方 PDF 核对。

### 方法与图注对统计检验的声明有三处不一致

`## Materials and methods` 的统计段只写 "The data were analyzed with one-way ANOVA or Student's t-test (two-tailed, unequal variance)"。图注里出现了第三种：Figure 6E 写 "Statistical analysis was performed with repeated-measure ANOVA"。同一段方法里也没有提到多重比较的校正方式，而全文的比较族很大（52 个 miRNA 的初筛、多个剂量、多个时点、多个标志物），Figure 1C、1D、2C、2F、4D、4E、5A、5B、5E、5K 分别标注 one-way ANOVA 或 t 检验，没有一处说明 post hoc 方法与校正范围。以 n=3 的独立样本做 Welch t 检验（"unequal variance"），检验力很低，一个 P<0.05 背后的效应量可能相当大，而全文没有报任何效应量或置信区间。

### 结果段的动词与数据不匹配

`## Results` 在描述筛选时写 "we finally identified miR-1275, whose mimic successfully decreased both the proliferation inhibition and GFAP expression"。"decreased proliferation inhibition" 的意思是"减弱了增殖抑制"，即让细胞增殖恢复，这与 mimic 作为分化阻遏物的角色一致，但字面上极易被读成"抑制了增殖"，与上下文相反。同段随后写 "miR-1275 mimics statistically abrogated increased expression of GFAP by dbcAMP (Fig. 2F)"，"statistically abrogated" 是个奇怪的搭配（统计上废除了），而 Figure 2F 的显著性只标到 "*"，即 P<0.05。以 P<0.05 与 n=3 支撑 "strongly indicate that miR-1275 plays a critical role"，动词的确定性强于证据。类似的还有讨论中 "These data were in strong agreement with the data, showing that JMJD3 inhibition ... exhibited potent antitumor activity"，把本文 14 天的瘤体积差异与他人儿童脑干胶质瘤模型的结果称为 "strong agreement"，缺少可比性说明。

### 人体材料与动物伦理的声明不完整

`## Materials and methods` 对动物只写 "Animal experiments were approved by the animal care ethics committees at Zhongshan School of Medicine, Sun Yat-sen University"，没有批号、没有遵循的指南名称、没有人道终点。对人体材料则一句都没有：原代 GBM 细胞与 GSC 由 "Professor Z. Chen" 提供，来源写为 "Department of Neurosurgery/Neuro-oncology, Sun Yat-sen University Cancer Center"，全文没有知情同意声明、没有伦理委员会批准、没有标本使用的授权说明。以患者来源细胞与患者来源 GSC 建立移植瘤是本文体内实验的基础，这一环节的合规声明缺失，属于报告规范上的实质缺项，而不只是格式问题。

### 数据可得性与补充材料

`## Data accessibility` 写 "The accession number for the raw read data of RNA-seq reported in this paper is GEO: GSE89745 and GSE119161"，两个登录号并列，未说明哪一个对应 miRNA 测序、哪一个对应 mRNA 测序，也未说明样本数与分组是否与正文一致。文中引用 Supplementary 材料共三处（Fig. S1A,B、Fig. S1C、Fig. S2 未出现），但没有补充材料清单，读者无从知道还缺什么。Figure 2A 的筛选流程图是理解全文设计的关键，却只有示意图，没有配套的数据表。

### 讨论没有局限一节，结论与摘要几乎重复

`## Discussion` 用五段展开，依次讨论 miRNA 与表观调控、PRC2/EZH2 在 GBM 中的双重角色、PKA 对多个表观酶的磷酸化、以及 cAMP/PKA 作为靶通路，最后是 `## Conclusion` 一段与摘要高度重合的复述。全文没有一句讨论本研究的设计局限：单细胞系、单诱导剂、n=3、无体内因果实验、无患者标本、GFAP 单终点。相反，讨论把外部文献的正面结果逐条引来加固自己的结论（EZH2 过表达、H3K27M 突变、GSK J4 在儿童脑干胶质瘤中的抗瘤活性），形成一种"旁证越多结论越稳"的写法。对一篇机制论文而言，最重要的是说清"哪一步是自己证到的、哪一步是推的"，本文在这一点上是模糊的。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，非出版方 PDF 排版版，故无页码、无期刊页眉页脚，无法据版式判断所见为出版方定稿还是接收后稿件。正文未交代该刊采用的同行评审模式（开放评审、单盲或双盲），也未附评审历史或作者回复，评审过程无法核实。文中未见预印本声明、勘误或更正说明；考虑到摘要中 GSK J4 作用方向的表述与正文相反，若后续存在更正，本批判所据文本未能反映，此项无法核实。可以确认的是文章具备作者贡献、利益冲突与数据可得性声明，构成正式发表版本的常规要素。

DeepSeek
