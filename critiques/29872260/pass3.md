# 川崎病中的未成熟血小板与阿司匹林抗血小板治疗反应（*Drug Design, Development and Therapy*，2018）
证据基础：全文（*Drug Design, Development and Therapy*，2018；DOI: 10.2147/dddt.s163705，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 正文开头整段重复了一次，结构等于写了两遍

文章一开头就是「Kawasaki disease is a kind of systemic vasculitis …」，其后依次出现「Introduction」「Materials and methods」「Results」「Conclusion」四个小标题，各自只有一段，内容与后文高度重叠；紧接着正文又从「Introduction」重新开始，把同样的内容以更长的篇幅再写一遍。也就是说，「Introduction」与「Materials and methods」这两个小标题在这篇文章里各出现了两次。第一次出现的四个小节实际上是结构化摘要，却没有摘要的标题，也没有被排版为摘要块；第二次出现才是正文。这种重复在成稿中不应存在，它使读者在阅读前两屏时无法判断哪一段是摘要、哪一段是正文，也使"Materials and methods"里的第一句「Blood samples were collected from 44 patients with Kawasaki disease before aspirin treatment and 7 to 10 days after treatment」与后文方法节的同一描述形成两个版本。

### 采样时窗有三个互不相同的写法

关于治疗后采血的时点，全文给出三种表述：开头的方法摘要写「7 to 10 days after treatment」；「Sample collection and clinical examination」写「before and 7 to 14 days after aspirin treatment」；结果一节写「patients whose treatment with aspirin was longer than 7 to 14 days」。三个区间的下限一致（7 天），上限分别是 10 天、14 天与"长于 7 至 14 天"。这个时窗之所以重要，是因为 IPF 的半衰期只有数天，血小板更新率的变化在 7 天与 14 天两个时点上完全不同；把不同患者在不同时点采的血混在一起做配对比较，会把时间效应叠加到治疗效应上。文中没有给出每位患者的实际采血日，也没有按时窗做敏感性分析。

### Table 1 的单位与离散度有多处不能按字面读

Table 1 报告「PDW (%) 0.36±0.08 0.40±0.10 0.40±0.13」——血小板分布宽度以百分比表示时应是十几到二十几的量级，0.36 配一个"%"既不是百分数也不是常见单位，最可能是把小数比例与百分数混用了。「MPV (FL) 8.80±0.55 10.16±1.96* 11.20±9.4*」——CAL 组的均值 11.20 配标准差 9.4，意味着分布跨越 1.8 到 20.6，对于平均血小板体积这一变量而言离散度异常，且与另外两组的 0.55 与 1.96 相差一个量级，提示可能存在离群值或录入错误，而表中没有中位数与范围可供核对。P 值列写作「0.00」，三位有效数字的检验结果不应以 0.00 呈现，且该列只对 MPV 给出数值、其余三行写「NS」，读者无法知道 NS 对应的具体 P。脚注「Indicates a significant difference (P<0.05) by comparison of controls.」一句前面缺少上标符号，读者无法判断它对应表中的哪一个星号。

### 图注的显著性标记只覆盖了正文所述比较的一部分

Figure 1 的图注写「**P<0.01, CAL group vs healthy control group」，只声明了 CAL 与健康对照的比较；而正文对 IPF#、H-IPF、IPF% 三项都写「the CAL group and the NCAL group were significantly higher than that of the healthy control group」，即 NCAL 与对照之间也有显著差异。图注没有为 NCAL vs HC 提供任何符号，读者无法从图上区分这两条比较。Figure 2 的图注写「**P<0.01, NCAL group vs CAL group」，而正文同时报告了 CAL 与健康对照、NCAL 与健康对照的差异，图注同样只覆盖一部分。Figure 3 引入了「¶P<0.05, ¶¶P<0.01 CAL group vs NCAL group」这一符号体系，但正文在描述治疗前后比较时完全没有使用 ¶，读者只能从图注反推哪一根柱子对应哪一组。三张图的符号体系各自为政，图注与正文之间没有统一的对照表。

### 作者贡献里出现了本研究没有做过的工作

「Author contributions」写「LP and DC carried out the molecular laboratory work, participated in data analysis, carried out sequence alignments, participated in the design of the study and drafted the manuscript」。"sequence alignments"（序列比对）在本文中没有任何对应的工作：全文没有测序、没有引物设计、没有基因序列分析，实验内容是血细胞计数与三项 ELISA。这一句很可能是从同一课题组的另一篇论文复制而来，它不影响数据，但影响读者对作者贡献声明可信度的判断。同一节后面写「HZL, ML, LJB, and ZZF carried out the statistical analyses; JWL and SYL collected field data」——"field data"用于一项单中心临床研究也属用词不当。

### 伦理、知情同意与资助的表述互相重复或缺失

伦理批准在文中出现两次，批号相同（2014073009）：一次在「Ethics approval and consent to participate」小节，一次在「Study population」末尾「This study obtained the approval from the Ethics Committee of the Guangzhou Women and Children's Medical Center」。知情同意也出现两次且表述不一致：一处写「All the participants gave written informed consent」，另一处写「Written consent to participate in the study was obtained from all the patients' guardians as their representatives」。川崎病患者是儿童，能够给出同意的是监护人而非患者本人，前一句在法律上不成立，后一句才是准确的；两句并存说明作者没有统一这一段。全文没有资助声明——一项 44 例患者、23 例对照、含三项 ELISA 与两次血细胞分析的研究必然有经费来源，而资助方是否参与设计、分析与投稿决定，是读者判断结论的常规信息。全文也没有数据可得性声明，没有说明原始血细胞计数导出文件与 ELISA 标准曲线是否可获取。

### 无法核实（需补充材料）

重复出现的两组小标题哪一组是摘要；每位患者的实际采血日与三个时窗的分布；Table 1 中 PDW 的单位、MPV 的离群值与 NS 对应的具体 P；三张图的符号与正文比较的完整对照；资助来源；数据可得性；伦理批准与知情同意的准确措辞；参考文献的编号、作者与年份（文献表只保留标题）。以上均无法从所据文本核实。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML 抽取的纯文本，保留了「Ethics approval and consent to participate」「Author contributions」「Disclosure」等板块，说明它对应出版方网页正文，但没有 PDF 的页码与期刊页眉页脚，因此无法从版式判断这是定稿还是接收稿；正文开头出现一整套与后文重复的小标题、图表失去编号、参考文献只剩标题，均提示转档或排版环节的信息损减，而非原稿必然如此。元数据中没有 peer_reviewed 字段，本文是否经同行评审无法由文本确认。正文没有交代该刊采用的评审类型（开放评审、单盲或其他），也没有出现预印本、勘误、更正或版本更新的说明。通讯作者姓名与单位在文本中未保留，责任作者无法确认。综上，本批判只就已见文本立论，不对版本状态作进一步推断。

DeepSeek
