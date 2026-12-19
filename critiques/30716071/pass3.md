# 水介导白纹伊蚊成蚊对低零下温度急性暴露的强保护（*PLoS Neglected Tropical Diseases*，2019）
证据基础：全文（*PLoS Neglected Tropical Diseases*，2019；DOI: 10.1371/journal.pntd.0007139，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要的"more than 100 times"与结果里的 13.6 倍对不上

摘要是这样写的："Median lethal time (LT50) of Ae. albopictus exposed to -15 and -19 oC with water increased by more than 100 times compared to those exposed to the same subzero temperature without water"——严格读，这句只对 -15 与 -19 两档下判断，而 Table 1 给的是 145.1 与 108.7，确实都在 100 以上，所以从字面上它没有撒谎。问题在别处：引言写"Median lethal time (LT50) of adult mosquitoes was increased by nearly 100 times"（没有限定温度），讨论写"LT50 of these adult mosquitoes were increased by 13.6 to more than 100 fold changes"（给出了完整区间），结论段又写"could survive at low subzero temperature even below -10 oC for several hours"。同一组数据在四个位置的表述分别是"more than 100""nearly 100""13.6 to more than 100"与"several hours"，读者很难判断哪一个是本文的正式结论。-9 °C 那一档只有 13.6 倍，却恰恰是最接近自然寒潮的温度，摘要把它排除在外，等于把最保守的那个数字藏了起来。

### 温度符号全文用的是字母 o

正文里所有温度都写作"-9 to -19 oC""-15 oC""72 oC""37 oC"，用的是小写拉丁字母 o 而不是度数符号 °。这在 PDF 转文本时常见，也可能本来就排成了上标。但同一篇里有"at -2 to -5°C""even below -10°C"这样的正确写法，两种符号混用，说明不是统一的转换结果。对一篇通篇是温度梯度的文章，温度单位的排版一致性并非可有可无——Table 1 的表头写"Temperature (oC)"，脚注写"-19oC (-5.0)"，括号内外两个温度之间没有说明关系，读者需要自己推断括号里是冰温。

### 没有伦理声明，而实验用了活体小鼠供血

`Fitness determinants` 一节写"survived mosquitoes that have starved for 24 h were blood fed on mice for 30 min"，Fig 5 与 Fig 6 的全部产卵与孵化数据都建立在这次吸血之上。全文检索不到任何伦理批准、动物使用协议、麻醉或安乐死方法的描述，也没有说明小鼠的来源、数量与处置方式。对一篇发表在 PLoS Neglected Tropical Diseases 上的蚊媒研究，这一项属于必报内容：蚊虫本身通常不涉及伦理审查，但用活体哺乳动物供血属于动物实验。文本中同样没有出现任何福利、麻醉或 3R 相关表述。

### 数据可得性只有一条序列号

`Accession number` 一节全文是"The GenBank accession number of hsp70 mentioned in the text is JN132155.1"。这是本文唯一的数据存放信息，而 hsp70 的序列来自公共数据库（该编号是引用的已知序列还是本文测得的，正文没有说清）。全部原始数据——各时间点的存活数、LT50 的拟合结果、甘油与葡萄糖的标准曲线读数、qPCR 的 Ct 值——都没有公开。本文的图全部是汇总曲线与柱状图，没有任何一份原始表，复现的唯一途径是重做实验。

### 图注与表格的符号体系过于复杂

Table 1 用了四套上标：# 表示水在降到零下后立即出现的高零下温度，¶ 表示在该高零下温度下暴露的 LT50，* 表示加水与不加水相比的倍数，§ 表示扣除降温时间后的倍数。四套符号叠加在同一个单元格里（例如"-9 (-2.0#) 21.4 ± 1.58 (85.4 ± 1.39¶) 292.2 ± 6.56 13.6* (2.7§)"），读者要来回翻脚注才能读懂一行。表格的自明性要求是"不看正文也能读懂"，而这张表即使读了正文也需要三次换算。Fig 3 的图注写"The mini-thermometer with ice was removed from subzero temperature at 12h after exposure and the ice was naturally melted"，这句描述的是操作而非结果，属于方法内容放错了位置。

### 拼写与语法错误的分布

可以指出的有："3 groups of 20 adult mosquitoes with 3- to 5-day-old"（应为 aged 3–5 days）；"Comparison of the percent of mosquitoes imbided a blood meal"（imbibed）；"Fig 5A"图注里"imbided"重复出现；"This is the first report that adult Aedes mosquitoes cold also cope with low subzero temperature"（could 写成 cold）；"Such widespread distribution of Ae .albopictus"与"the cold hardiness of Ae .albopictus"（属名与种名之间多一个空格，全文多处）；"cold exposure after a blood meal also have no detrimental impact"（has）；"Thus far as we knew"（as far as we know）。这些错误里有三处落在核心论点句上（首次声明、跨物种普适性、吸血后无影响），使读者在阅读最关键的三句时都要停顿一次。

### 结果部分的小节标题直接写成结论，而其所指的证据是间接的

Results 的五个小节标题依次是"Survival of adult mosquitoes experienced acute exposure to low subzero temperature with water""A rapid cold-hardening response of adult Ae. albopictus was induced when exposed to low subzero temperature with water""Fitness costs of female Ae. albopictus exposed to low subzero temperature with water"与"Hsp70 expression in adult Ae. albopictus exposed to low subzero temperature"。第一、第三是中性描述，第二却是一个完整的结论句，且用了"was induced"这样的确定语气。读者按目录浏览时会带走"本文证明了 RCH 被诱导"这一印象，而该节的实测内容只是"存活率高于对照"加上"降温速率与文献区间相符"。同一段里还出现一个从未定义的缩写："NTC were mosquitoes maintained under normal rearing condition and fed on a blood meal"——NTC 在 Fig 5 的图注里才第一次被展开，此前的正文与图 6 图注都直接用"NTC"指代，读者要在两处之间来回找。小节标题与缩写都是读者建立索引的入口，这两处的不严谨会让"哪些是结论、哪些是观察"更难分辨。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录；所据文本为 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为出版方定稿还是接收稿。正文未交代期刊采用的同行评审类型，文本中也没有审稿意见、作者答复或编辑决定记录。文中未见预印本、勘误、更正或版本更新的声明，是否存在这些记录无法核实。可确认的是：`Accession number` 给出 hsp70 的 GenBank 编号 JN132155.1，文本中另有序号标注的补充材料（S1 Fig）；伦理声明、资助信息与利益冲突段落均未出现在本次抽取的正文中。

DeepSeek
