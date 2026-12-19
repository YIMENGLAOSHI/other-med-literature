# 利用气味结合蛋白 1 第一内含子序列鉴定斯氏按蚊实验室种群的生物型（*PLoS ONE*，2022）
证据基础：全文（*PLoS ONE*，2022；DOI: 10.1371/journal.pone.0263836，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 评审记录随文发表，编辑提出的登录号问题到正文里没有闭环

`## Decision Letter 0` 中编辑的原话是"Make sure that the accession numbers are working. They are not searchable now."，作者在 `## Author response to Decision Letter 0` 里的答复是"after publication, the sequences of our manuscript will be publicly available (with working accession numbers) at NCBI"。也就是说，提交时这些登录号在 GenBank 中检索不到，作者承诺发表后可用。发表版正文里确实列出了一批编号（COI 为 MW012492 与 MZ269698-MZ269705，COII 为 MW431057 与 MZ420723-MZ420730，ITS2 为 MW017363、MW017364 与 MZ269267-MZ269271，AnsteObp1 为 MW013512-MW013520 与 MZ420719-MZ420722），但正文没有任何一段说明这些序列已可公开检索、也没有 Data Availability 段落交代数据存放位置与访问条件。对一篇全部结论都建立在序列比对上的文章，登录号是否可检索不是细节，而是他人能否复核的唯一入口。审稿人 #2 在数据可得性一栏填的正是"No"，这条意见在最终版本中没有得到书面回应。

### 审稿人点名的问题被改成了措辞，证据本身没有变

Reviewer #1 指出三点：该标记 2015 年已提出，不是"new"；本文只用 mysorensis 实验室株，没有野生蚊、也没有 type 与 intermediate；以及"how would you use this marker to separate Type and Intermediate forms from Mysorensis? The answer to this question is not clearly mentioned in the manuscript"。作者的回应分别是：把"new"换成"suitable"；把"three biological forms"换成"An. stephensi mysorensis"；第三点则答"this question has already been addressed in the manuscript in the discussion ... further details may be seen by readers"。三处回应都只动了文字，没有补一次实验。结果是发表版的摘要仍写"we recommend AnsteObp1 as a robust genetic marker for rapid and accurate discrimination ... of the An. stephensi species complex"，而支撑它的仍是一种生物型的 13 条相同序列。审稿意见与最终文本之间的这处落差，本身就可以作为读者判断证据强度的依据：一篇被两位审稿人在技术可靠性一栏同时打"Partly"的文章，最终以"robust"作为结论用词。

### 已点名的语言错误仍有残留

Reviewer #2 逐条列出了摘要与正文的修改项，作者逐条回复"Corrected."。但在发表版里仍能找到未改净的痕迹：摘要第二句"The An. stepehnsi species complex is suspected to have three sibling species"，"stepehnsi"依然拼错（全文共出现四次）；开篇写"Anopheles stephensi Listen (1901)"，命名人应为 Liston；Results 写"13 samples were for AsteObp1"；Fig 6 的说明写"Phylogenetic three constructed based on AnsteObp1 intron I region"，"three"应为"tree"；Discussion 里仍有"AnsteObp1among"这样的连写。这些都不是专业判断问题，而是校样问题，但它们与"逐条回复已改正"的记录并列，会让读者对文本的校对质量产生合理怀疑。

### 两棵树共用一个似然值，图注是复制来的

Fig 2 的图注写"Bootstrap values >70 shown at nodes. Nodes without numbers had a value <70. Final ML Optimization Likelihood: -1252.592081."，Fig 3 的图注一字不差，也是 -1252.592081。COI 比对长 758 bp、COII 比对长 560 bp，两套数据、两个拓扑，最大似然值不可能完全相同；ITS2 树的图注是 -1104.708501，说明作者本来是逐图填写这个数字的，前两处雷同只能是复制未改。图注还承担了本该写在方法里的信息：bootstrap 的重复次数、外群、模型参数一概没有，只给了一个"<70 不标"的阈值。按现在的写法，读者无法判断"三个 clade"是真信号还是低支持度节点的堆叠，而"我们的序列与 sibling C 聚在一起"这一结论恰恰依赖 clade 的稳定性。

### 长度口径三套并存，表格与正文互不相等

Table 1 的 Size (bp) 列给出 COI 877、COII 640、ITS2 650、ANSTEOBP1 845；正文写"The size of sequenced COI ... region of the lab strain was 839 bp and trimmed to 758 bp"，又写"COII sequences (560bp ...)"、"rDNA-ITS2 ... (470bp)"。表里的数与正文的数分别是扩增子、测序读长与比对长度三种口径，正文从未解释这三者的关系，读者无法判断哪一个是"这个标记的长度"。Table 1 还有两处具体缺陷：COII 前向引物写成"ATGGCA ACATGAGCAAATT"，中间多一个空格；四对引物的 Size 挤在同一列，与各自的热循环条件错位排列，抽出的文本里"640"与"650"看不出属于哪一行。对一篇把"protocol"作为卖点的文章（摘要写"the associated protocols"），一张读不出对应关系的引物表是最不该出现的。

### "Supporting information"是一行空标题，而正文引用了五份附件

正文在 Results 与 Discussion 中反复引用"S1 Table"（登录号清单）、"S1 Fig"（COI 树全图）、"S2 Fig"（COII 比对）、"S3 Fig"（ITS2 树）与"S4 Fig"（未在抽取文本中出现，但按序列应存在）。然而"Supporting information"这一行之后直接就是 `## References`，没有任何条目——没有文件名、没有标题、没有说明每份附件对应哪张图。这不必然是作者的疏漏，也可能是 HTML 抽取把附件清单放到了别处；但就读者拿到的这一版文本而言，五份被正文当作证据引用的附件没有任何索引可循。对一篇文章来说，最要紧的两样东西恰好在附件里：登录号清单（S1 Table）与三张系统发生全图（S1–S3 Fig）。正文只给出局部的相似度区间与"三个 clade"的结论，全部细节都在看不见的地方。

### 方法段落把试剂盒步骤当成方法，关键参数缺席

`DNA extraction and PCR` 一节写"using Dongsheng Biotech DNA extraction kit according to the manufacturer's instructions"，随后逐句复述了研磨、孵育 2 分钟、95°C 10 分钟、加 2 μL 中和液的操作，这些是试剂盒说明书的复述，而不是本文的方法贡献。真正影响结果可重复性的参数反而缺席：每个反应投入的模板量（只说"5 μL of this grinding solution"用于提取，未说提取产物取多少进 PCR）、引物终浓度、Mg²⁺浓度、退火温度的唯一性验证、以及测序峰图的质量阈值（只写"double checked with Chromas software version 2.31"）。对一个以"提供优化且易行的 protocol"为第三项目标的文章，这些恰恰是读者最需要抄走的部分。

## 版本与同行评审状态

本文的同行评审记录随正文一并发表：`## Decision Letter 0`（2022 年 1 月 18 日，学术编辑 Igor V. Sharakhov）、`## Author response to Decision Letter 0`（2022 年 1 月 25 日）、`## Decision Letter 1`（2022 年 1 月 28 日）与 `## Acceptance letter`（2022 年 2 月 10 日）四份文件均在文本中，可确认 PLOS ONE 采用了公开评审史的做法，两位审稿人均选择匿名（两处均答"No"）。所据文本为 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，故无页码与期刊页眉页脚，无法据版式判断定稿状态。文本中未见预印本、勘误或更正声明，是否存在这些记录无法核实。

DeepSeek
