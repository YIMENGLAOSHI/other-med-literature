# lncRNA HULC 多态性与中国南方人群复发性自然流产易感性相关（*Frontiers in Genetics*，2019）
证据基础：全文（*Frontiers in Genetics*，2019；DOI: 10.3389/fgene.2019.00918，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 同一个位点在引言与方法里少写了一位数字

引言写「we aimed to determine the relationship between HULC gene polymorphisms (rs1041279, rs7770772, rs1328868, and rs1714434)」，方法写「The four candidate SNPs (rs1041279, rs7770772, rs1328868, and rs1714434) were genotyped」，而 Results、Table 2 与讨论一律写作 rs17144343。rs1714434 与 rs17144343 是两个不同的编号（前者 7 位、后者 8 位数字）。这个位点恰恰是全文效应最强的一个（GA/AA vs GG adjusted OR=0.526，P=0.0005），其编号在被检对象的名字上出现两种写法，读者按引言去检索会得到另一个变异。同类错误还有一处：结果段写「the rs770772 GC/CC variant」，少了中间一个 7，应为 rs7770772。基因关联研究里位点编号就是数据的坐标，坐标写错在任何一次引用、复现或 meta 分析中都会传下去。

### 表格的列头与脚注不足以让读者独立读懂

Table 3 的列头是「rs1041279 (cases/controls) P OR (95% CI) P」，两个 P 并列，一个对应卡方检验、一个对应 logistic 回归，但表头没有区分，读者只能从数值大小去猜。同一张表的年龄行只有「OR (95% CI)」而没有「Adjust OR」列，流产次数行却出现了「Adjust OR (95% CI) Pa」——即年龄分层给的是粗 OR、流产次数分层给的是校正 OR，两种分层的估计口径不同，表注只写「aAdjusted for age」一句。Table 2 的脚注 d、e、f 分别标注「For additive genetic models」「For dominant genetic models」「For recessive genetic models」，但标 d 的那一行实际是 CC/GC/GG 三组的整体卡方（例如 rs1041279 的 0.0644），三个组别之间的整体检验并不是相加模型；相加模型应当是趋势检验或按 0/1/2 编码的回归。Table 2 与 Table 3 都用加粗表示显著，并各有一句「Bold values are statistically significant」，这种把关键信息编码在字形里的做法在转档、黑白打印与无障碍阅读中都会丢失。

### 没有流程图，也没有任何应答率

本文是一项 610 例病例与 817 例对照的医院为基础的研究，招募期为 2017 年 6 月至 2019 年 6 月。按病例对照研究的通行报告规范（STROBE 第 13 条），应给出从"符合条件者"到"最终分析者"的逐级人数：该期间在该中心就诊的复发流产患者总数、因合并代谢/自身免疫/高血压/内分泌/血栓/子宫异常/肝肾功能异常/胚胎染色体异常而被排除的人数、拒绝参与的人数、基因分型失败的人数。全文一个数字都没有。读者无法判断 610 例是"全部符合条件者"还是"筛选后的剩余者"，也无法判断对照 817 例与病例的时间分布是否匹配。作者也没有声明遵循 STROBE 或任何报告规范。对于一项结论落在"生物标志物"上的研究，样本的代表性正是外部效度的全部来源。

### 缩写与疾病名称在同一篇里并行三套

「RSA」作为病例的缩写只出现在表格标题与 Table 2 的表头（「RSA (N = 610)」），摘要与正文从未定义；正文用「recurrent spontaneous abortion」，讨论与表 1 的标题用「recurrent miscarriages」，引言还出现过「recurrent miscarriage」。同一疾病三种名称交替，读者在跨节阅读时需要自行判断是否指同一诊断。Table 1 的表头「No. of abortion/%」下面列的是人数（361 与 249），不是百分比；「Loc. Promoter」「Loc. Exon」「Loc. 3′-UTR」用「Loc.」这一非标准缩写标注位点位置，首次出现时未定义。正文引述他人工作时用「Wang et al.」「Fenoglio et al.」「Shaker et al.」「Wu et al.」「Fan et al.」的作者—年份体例，而参考文献表只有 115 条标题，既无作者也无年份，正文与文献表之间没有任何编号或年份可以对接，读者无法定位被引用的具体是哪一篇。

### 声明性信息：资助写全了，数据与伦理写得不够

「Funding」列出四项资助（广东省自然科学基金 2016A030313836、广州市医药卫生科技项目 20171A011260、广州市科技计划 201607010011 与 201804010035），但没有一句说明资助方是否参与研究设计、数据分析或投稿决定。「Ethics Statement」写「approved by The medical ethics committee of the Guangzhou Women and Children Medical Center」，批号只在「Study Subjects」里以「(Guangzhou, China, 2018022202)」的形式附在知情同意句后，读者需要自己辨认这串数字是批号而非地名编码。「Data Availability Statement」写「The raw data supporting the conclusions of this manuscript will be made available by the authors, without undue reservation, to any qualified researcher」——没有仓库、没有编号、没有说明"raw data"包含基因型还是问卷。「Supplementary Material」只给了一个 Frontiers 站内链接；正文引用的 Supplementary Table S1（LD 矩阵）不在文本内，而这张表恰恰是判断三个位点是否独立的关键。

### 结论段与局限性段互相抵消

局限性段写得相当具体：样本量偏小、只看了四个 SNP、未检测 HULC 表达、回顾性设计导致生活方式等变量缺失、仅限中国南方人群。这五条都指向同一个方向——结论应当收缩。但紧接着的结论段写「the rs1041279 GG allele, the rs7770772 GC/CC alleles, and the rs17144343 GA/AA allele of the HULC gene are associated with decreased susceptibility to recurrent spontaneous abortion and protect patients against abortion」，用的是"protect"这一机制性动词，且把三个位点并列陈述，没有任何一处回指上面的局限。同一节里"我们承认证据不足"与"这些等位基因保护患者"并置，读者会不知道作者自己认为哪一句是结论。

### 无法核实（需补充材料）

rs1714434 与 rs17144343 是否为同一编号（需勘误确认）；Supplementary Table S1 的 LD 矩阵；基因分型失败与拒绝参与的人数；筛查总数；STROBE 清单是否随投稿提交；资助方在研究中的角色；伦理批号的确切形式；可共享的数据类型；参考文献的作者与年份。以上均无法从所据文本核实。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML 抽取的纯文本，保留了 Frontiers 的结构化板块（Data Availability Statement、Ethics Statement、Author Contributions、Funding、Conflict of Interest、Supplementary Material），说明它对应出版方网页正文，但没有 PDF 的页码与卷期页眉，无法据此判断版式层面的差异。元数据中没有 peer_reviewed 字段，本文是否经同行评审无法由文本确认。正文没有交代该刊的评审类型，也没有出现预印本、勘误、更正或版本更新的说明；考虑到正文存在位点编号缺位与结果段参照组标注错误，是否已有勘误需要另行核对。通讯作者姓名与单位在文本中未保留，责任作者无法确认。综上，本批判只就已见文本立论，不对版本状态作进一步推断。

DeepSeek
