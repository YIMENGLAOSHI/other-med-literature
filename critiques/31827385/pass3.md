# lncRNA SOX2OT rs9839776 C>T 多态性提示中国南方人群复发性流产易感性（*Mediators of Inflammation*，2019）
证据基础：全文（*Mediators of Inflammation*，2019；DOI: 10.1155/2019/9684703，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 数据可得性声明与本文做过的事直接矛盾

「Data Availability」全文为：「Data sharing is not applicable to this article because no datasets were generated or analyzed in the current study. Please contact the authors for data requests.」前半句说本研究没有产生也没有分析任何数据集，这与全文正文明摆着的事实相反——570 例病例与 578 例对照的基因型、年龄、流产次数都是本研究报告并分析的数据。后半句又让读者去联系作者索取数据。两句话自相矛盾，而前半句在字面上否定了这项研究的存在基础。这类声明通常是模板化填空造成的，但它出现在一篇以"数据"为全部内容的论文里，读者无法据此判断数据究竟是否存在、是否可获取。同一条声明在多家期刊的模板里都有对应的正确版本（例如"本研究产生的数据可在合理要求下向通讯作者索取"），本文选择了一个不适用于原始研究的选项。

### 表格与参考文献的结构在成文层面就是残缺的

正文中三张表都没有表号：Table 1 以一行题注「Frequency distribution of selected characteristics in recurrent miscarriage and control subjects.」直接跟在段落之后，Table 2 以「Genotype and allele frequencies of SOX2OT in RM patients and controls.」出现，Table 3 以「Stratification analysis for associations between SOX2OT polymorphisms and recurrent miscarriage risk in a south Chinese population.」出现，三者都没有"Table 1/2/3"的字样，而正文却在引用"Table 1"「Table 2」「Table 3」。表注中的「Pa」「P valueb」上标与脚注 a、b 的对应关系在第 1 表中缺失（只写「aTwo-sided χ2 test for distributions between recurrent miscarriage patients and controls.」，而表中还用了未解释的 Pa 列）。参考文献表则完全没有标题行，直接从「Authors' Contributions」段落之后开始罗列条目；条目中有的保留作者（如「Almawi WY and Mahjoub T.」「Wang et al.」），有的只剩标题（如「A genome-wide association study of anorexia nervosa」），既无编号也无年份。正文引述他人工作时用「Tang et al.」「Boraska et al.」「Spisek et al.」「Li et al.」「Wang et al.」的作者体例，与无编号的文献表之间没有任何可检索的对应关系。

### 统计方法段的描述与实际所做检验不一致

「2.4. Statistical Analysis」写「Hardy-Weinberg equilibrium (HWE) for the control group and clinical and demographic characteristics of the two groups were compared using the goodness-of-fit χ2 test」。这句话把两件性质不同的事捆在一个检验名下：HWE 检验是对单一群体基因型分布的拟合优度检验，而两组人口学特征的比较是独立性/同质性检验，两者不能共用一个"goodness-of-fit χ2"。更实际的问题是年龄：Table 1 报告「32.63 ± 5.34 vs. 32.52 ± 5.42 years, P = 0.7278」，均值±标准差之间的比较必然是 t 检验或秩和检验，而方法段从头到尾没有提到 t 检验。此外，方法段只写「logistic regression analysis」与「An odds ratio (OR) with a 95% confidence interval (CI)」，没有说明校正了哪些协变量（Table 2 脚注写「Adjusted for age」，方法段未写）、没有说明遗传模型（相加/显性/隐性）是如何设定的、也没有说明软件版本以外的任何实现细节。读者按方法段无法复算出 Table 2 中的任何一个 OR。

### 聚合酶链反应体系各组分加不到标称体积

「2.3. DNA Extraction and SNP Genotyping」写「PCR amplification was performed in a final volume of 5 μL, which included 0.04 μL of primers, 2.5 μL of 2x Master Mix (Tiangen, Beijing, China, catalog number: FP211), 1.46 μL of ddH2O, and 2.5 ng of DNA」。四项相加为 4.0 μL 加"2.5 ng"——后者是质量不是体积，因此标称的 5 μL 中还有 1 μL 没有归属。同时，TaqMan 体系需要引物对与探针，方法只写「0.04 μL of primers」，探针体积与终浓度未给；探针信息以「rs9839776, C_42766292_10, catalog number: 4351379」三个编号并列给出，其中 C_42766292_10 是 ABI 的 assay 编号、4351379 是产品编号，两者与"引物"的关系没有交代。这些细节使他人无法照方复配 5 μL 反应。相比之下，本文给出了 DNA 提取试剂盒品牌、仪器型号（ABI Q6）、板型（384 孔）与统计学软件版本（SAS 9.4），说明作者有意提供可复现信息，唯独在最核心的反应体系上留下了缺口。

### 措辞与数值表述的疏漏

结果 3.1 节写「more than 44.74% of the patients experienced four or more miscarriages」——44.74% 是 Table 1 中 ≥4 次一档的精确占比（255/570），把它说成"超过 44.74%"在逻辑上多余且在数值上不成立（恰好等于）。同一段前一分句用「approximately 55.26%」，后一分句用「more than 44.74%」，两个并列的占比用了两种不同的限定词。讨论写「However, we do not have to detect the expression level of SOX2OT in recurrent miscarriage patients」，从上下文看想表达的是"我们没有检测"，而"do not have to"意为"不必"，一字之差把"未做"写成了"无需做"。摘要写「we did not observe any significant associations between the recurrent miscarriage risk and the number of miscarriages in different age groups」，把"流产次数"与"年龄组"两个分层变量糅在一句里，读者难以判断阴性结果覆盖的是哪一个分层。这些句子单看都能读懂，但在一篇需要读者精确判断"哪些分析做了、哪些没做"的文章里，措辞的精确度就是信息本身。

### 伦理、作者贡献与报告规范

「2.1. Ethics Statement」给的是「Medical Ethics Committee of Guangzhou Women and Children's Medical Center (Guangzhou, China, 2018022202)」，批号与地名、国名连写在一串括号里，读者需要自行分辨哪一段是批号。「Authors' Contributions」写到「ZZF, SQ, and QFL analyzed the data」「LXY and HM were responsible for performing the experiments」「LL designed the experimental methods」，同时在末尾写「Zhenzhen Fang, Di Che, and Li Li contributed equally to this study」——前半段用姓名缩写、后半段用全名，同一篇文章里两种指称并存，而"共同一作"这一信息在正文首页的作者署名中无法核实（文本未保留署名顺序与单位标注）。「Conflicts of Interest」只有一句「The authors report no conflicts of interest」，没有资助声明——全文没有任何一处列出基金编号，这与一项 1148 人、两年期、含基因分型的研究不相称。全文也没有声明遵循 STROBE 或任何病例对照研究报告规范，无流程图、无筛查与排除人数、无应答率。

### 无法核实（需补充材料）

PCR 反应体系各組分的完整体积与探针浓度；Table 1 中 Pa 列与脚注的对应；三张表的正式表号；参考文献的编号、作者与年份；统计方法中年龄比较所用的检验；校正的协变量；遗传模型的设定依据；资助来源；作者署名顺序与单位；筛查总数与排除人数；基因分型的 call rate。以上均无法从所据文本核实。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML 抽取的纯文本，保留了「Data Availability」「Conflicts of Interest」「Authors' Contributions」等板块，说明它对应出版方网页正文，但没有 PDF 的页码与卷期页眉，无法据此判断版式层面的差异；三张表失去表号、参考文献表失去标题与编号，均属转档或排版环节的信息损减。元数据中没有 peer_reviewed 字段，本文是否经同行评审无法由文本确认。正文没有交代该刊采用的评审类型，也没有出现预印本、勘误、更正或版本更新的说明。通讯作者姓名与单位在文本中未保留，责任作者无法确认。考虑到正文存在 Data Availability 声明与事实相反、以及核心 OR 无法由表内计数复算两处问题，是否已有勘误需要另行核对，本文本身无法提供；综合以上，本批判只就已见文本立论。

DeepSeek
