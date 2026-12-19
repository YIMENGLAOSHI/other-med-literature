# 全基因组关联研究在中国人群中识别血吸虫病进展的新风险位点（*Frontiers in Cellular and Infection Microbiology*，2022）
证据基础：全文（*Frontiers in Cellular and Infection Microbiology*，2022；DOI: 10.3389/fcimb.2022.871545，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 动物实验的伦理批准写成了一个"人类研究伦理委员会"

「Ethics Statement」写：「The studies involving human participants were reviewed and approved by Ethics Committees of Fudan University (IRB#2016-TYSQ-03-17). The patients/participants provided their written informed consent to participate in this study. The animal study was reviewed and approved by Human Research Ethics Committee of the Sun Yat-Sen University (No·2016-104)」。第三句把小鼠实验的伦理批准归给"中山大学人类研究伦理委员会"——一个处理人体研究的委员会批准动物实验，在程序上不可能成立，应当是"实验动物伦理委员会"之类的机构。同一句里还有一个排版符号问题：「No·2016-104」用了中文间隔号而非标准的"No."。此外，人体样本由复旦大学的伦理委员会批准，而研究现场在江西鄱阳湖周边九县、作者单位在中山大学，跨机构采集的伦理授权是否覆盖现场调查与样本外送检测，正文没有说明。这些不是文字瑕疵：对一项涉及 984 人问卷、体检、超声与采血的研究，伦理授权的机构、范围与编号是读者判断合规性的唯一依据。

### 数据可得性声明里的"here"没有指向任何地方

「Data Availability Statement」全文为：「The datasets presented in this study can be found in online repositories. The names of the repository/repositories and accession number(s) can be found below: The GWAS summary datasets generated for this study can be found here.」句末的"here"本应是一个超链接或一个具体的数据库编号（GWAS Catalog、NGDC 或 GEO 的 accession），但在文本中只剩下"here"这个词，既没有 URL 也没有编号。前半句说"可在在线仓库中找到"，后半句却没有说是哪一个仓库。对一篇 GWAS，汇总统计的可获取性是复现与二次分析的前提；这条声明在形式上满足了期刊的栏目要求，在实质上没有提供任何信息。

### 结论段开头残留了一个排版标签

正文最后一段的开头是「?A3B2 tlsb-.1pt?>In conclusion, our research highlights six novel loci conferring susceptibility to severe schistosomiasis complications」。这一串字符是排版系统（很可能是 XML 或 TeX 转排过程中）的字体与字距指令，被误当成正文保留了下来。它出现在全文最关键的结论句之前，任何读者第一眼都会看到。这类残留通常是转换流程的疏漏而非作者原稿的问题，但它与另外两处迹象叠加时值得记录：正文多处引用位置只剩空括号（「PLINK v1.9 ()」「GEC ()」「1000 Genomes Project reference panel (phase III integrated release; )」），说明引用标记在成文过程中被剥离；方法中「The unit of total protein is g/L」「the unit of BMI was kg/m2」这类上标也全部平铺为普通字符。

### 基因名与缩写的拼写错误

结果 5q31.1 那一段写「eQTL and chromatin interaction (CI) analyses mapped several genes (including IL3, IL5, 1L13, IL4, IRF1 and CSF2)」——"1L13"应为 IL13（数字 1 替代了字母 I），而 IL13 恰恰是本文引言里重点讨论过的、与血吸虫病纤维化相关的基因，写错会给检索带来直接障碍。Table 2 的表注写「AF phenotypes」而表内用的是「AG」（ascites grade），两者不一致；正文另有「(Px 2 = 1.01 × 10-6)」这样的写法，用"Px 2"表示卡方检验的 P 值，既非标准符号也未定义。Table 1 的表头用「Stat. Method」「Stat. Val.」两个缩写，正文从未解释。这些错误不影响结论，但在一篇需要读者核对十几个 P 值与位点的文章里，符号与基因名的准确性就是可核查性本身。

### 表格与图注的自明性不足

Table 2 用一个表同时承载五个表型的位点，列头是「Phenotype Loci SNP(Minor/Major allele) MAFe Betaf(95% CI) OR g(95% CI) P Valueh Infoi Beta in other phenotypes(95% CI) P value in other phenotypes(< 1 × 10-4)」，其中上标 e、f、g、h、i 与脚注 a–k 交错，读者需要来回对照才能确定某一列是 β 还是 OR、是原始 P 还是其他表型的 P。同一行里既有"其他表型中的 β"又有"其他表型中的 P"，但没有说明这些"其他表型"的关联是否经过多重校正；从数值看（7.73×10⁻⁵、2.61×10⁻⁵、7.83×10⁻⁵），它们都只是提示性水平，而表头用一个"< 1×10⁻⁴"的括号把它们统一归类，读者容易读成"跨表型一致"。Figure 4 的图注写「Bar and error bar represent mean and 95% confidence intervals, respectively」，而正文其他图注写"mean ± SD"或未说明，全文误差棒的定义不统一。

### 参考文献与正文的对应关系整体缺失

文末的参考文献表列出 45 条，全部只有标题，没有编号、作者、期刊与年份。正文则以作者—年份或纯描述的方式引用（「A comprehensive review summarized SNPs associated with schistosomiasis infection」「Previous research has demonstrated that the microRNA miR29c alleviates renal fibrosis via TPM1-mediated suppression of the Wnt/β-catenin pathway」），与文献表之间没有任何可对应的锚点。对于一篇需要读者核对"哪些位点是新的、哪些是既有的"的 GWAS，文献系统尤其重要：讨论中说 14q32.2 是"novel"、说 5q31-33 是"既有"，这两类判断都依赖文献，而文献不可定位时，"新"这一核心主张就无法被独立核实。

### 无法核实（需补充材料）

动物伦理批准的机构名称与批号；人体样本跨机构采集的伦理覆盖范围；GWAS 汇总统计的存放仓库与编号；正文引用位置对应的具体文献；Table 2 中"其他表型"关联是否校正；Figure 4 误差棒的定义与小鼠取材时点；Figure S1–S6 与 Table S1–S18 的内容。以上均无法从所据文本核实。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML 抽取的纯文本，保留了「Data Availability Statement」「Ethics Statement」「Author Contributions」「Funding」「Conflict of Interest」与照录的「Publisher's Note」，说明它对应出版方网页正文，但没有 PDF 的页码与卷期页眉，无法据此判断定稿与接收稿的差异。元数据中没有 peer_reviewed 字段，本文是否经同行评审无法由文本确认。正文没有交代该刊采用的评审类型（开放评审、单盲或其他），也没有出现预印本、勘误、更正或版本更新的说明；考虑到结论段开头残留排版标签、正文多处引用位置只余空括号，成文与转档环节的信息损减较为明显，是否有勘误需另行核对。通讯作者姓名与单位在文本中未保留，责任作者无法确认。综上，本批判只就已见文本立论。

DeepSeek
