# 将疾病与基因型、表型及环境暴露相关联的计算资源（*Briefings in Bioinformatics*，2019）
证据基础：全文（*Briefings in Bioinformatics*，2019；DOI: 10.1093/bib/bby071，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### Table 1 的表头与 √ 记法

Table 1 的列头依次是"Data resource name / Phenotype/Disease / Genotype / Environmental factors / Drugs/chemicals / Association"，在 Phenotype/Disease 之下又分"Mendelian and Rare / Complex and Trait / Organism model of disorder"，在 Genotype 之下分"Coding / Non-coding / Function annotation of variant"，末尾还有"Types / Score"。这些层级在纯文本里完全塌陷，读者看到的是一串并列的 √。更麻烦的是 √ 的修饰词：图注解释"√ indicates the relevant information provided"，同时又用"√(M)"表示 majority、用"√(F)"表示 few。于是"提供该信息"与"提供大量该信息"两种含义共用一个符号，"√(F)"究竟表示"只覆盖少量"还是"覆盖但不全面"，需要读者自己推断。作为全文唯一的横向对照表，这个记法让最核心的比较变得不可靠。

### 印刷层面的错误集中在两处最要紧的地方

第一处是 URL：Phen-Gen 的在线地址被写作"http://54.173.20.191"，一个裸 IP，既无法长期有效，也无法据此判断服务归属；同一句里工具名被拼成"Pen-Gen"。第二处是日期：Table 2 中 LncRNASNP2 的统计时间写作"Oct 217p"，年份缺一位，而该库的规模数字（697 个 lncRNA-疾病关联、2 859 147 个 LD 区 SNP）是全表最大的数字之一。此外还有基因/数据库名的前后不一：'MGD、MTB、TGD and ZFIN house thousands of disease associations'一句中的 TGD，在同一段落前文对应的资源是 RGD。这些错误单看都是校对问题，但它们落在"读者要据此访问服务"和"读者要据此判断数据新旧"两个位置上，性质就不只是排版。

### "more than 100" 与逐表可数的数量对不上

正文两处用了同一个量级断言："bioinformaticians have developed more than 100 computational resources"与"more than 100 computational resources to integrate the omics data"。若按本文自己的表格清点：Table 1 约 46 个数据库，Table 2 约 51 个（与 Table 1 部分重叠），Table 3 约 24 个工具，Table 4 六个表型驱动工具，Table 5 五个平台，合计约 80 余项，去重后更少。这个数字并非不能达到 100（作者可能把补充材料里的资源也计入），但正文既没有给出计数规则，也没有指向 Supplementary S-Table 1 的统计，读者只能相信这个数。对一个以"帮你在数百个资源中选择"为卖点的综述，连被选资源的总数都无法由文中表格复算，是报告层面的硬伤。

### 摘要、正文与表格三处的"推荐"不一致

摘要承诺的内容是"we systematically review the public computational resources … We briefly describe the development history … followed by the details of the relevant databases and software tools"，没有提到会给出推荐名单；正文却在每一类资源末尾都附了一句"推荐"，涉及 OMIM、Orphanet、DIDA、DiseaseMeth、Lnc2Cancer、NSDNA、HGMD、ClinVar、CIViC、COSMIC、dbSNP、Kaviar、1000 Genomes、CTD、ChEMBL、DrugBank、PharmGKB、eXtasy、Phen-Gen、Exomiser、Phevor、PhenogramViz 等二十余项；Table 3 与 Table 4 则完全不含推荐列。也就是说，读者若只看摘要与表格，拿不到任何推荐；若只看正文，则要自己把散落在各段末句的推荐拼起来。这类"建议"本应汇总为一张带判据的表。

### 文章体裁与信息组织

作为 Briefings in Bioinformatics 的综述，本文的体例是完整的：有 Abstract、Introduction、按数据类型分节的主体、Discussion、Key Points、Funding 与作者简介，参考文献以编号列表给出。Key Points 五条准确概括了全文结构，这一点值得肯定——很多综述的 Key Points 只是摘要的复述，这里的五条各自对应一个可核查的陈述（资源数量、七个分组、工具的驱动方式）。不足之处在于 Discussion 部分：四段里有三段在讲"未来需要什么平台"，只有一段回到已有资源的比较，而 Figure 2 描述的是一个尚不存在的综合平台框架。对读者而言，Discussion 的落点是"愿景"，不是"取舍"。

### 可复现性与可核查性

本文不需要实验数据，其可核查性完全取决于两件事：每个数字能否追溯到具体版本，以及每个网址能否访问。前者的处理方式是 Table 2 的"Date of statistic"加 p/w 标记，这个设计是正确的，问题在执行一致（见前述日期与 CTD 数字）。后者则完全交给"Supplementary S-Table 1"与"supplementary file"（"The URLs of the databases can also be found in the supplementary file"），正文一个网址也没有给出，只有 Phen-Gen 那个裸 IP 例外。对一个资源清单类综述，把全部 URL 放进补充材料是可以接受的，但正文至少应给出一两个关键资源的入口，否则读者需要先找到补充文件才能开始使用。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录；所据文本为 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为出版方定稿还是接收稿。正文未交代期刊的同行评审类型（开放评审、单盲或未声明），文本中也没有审稿意见、作者答复或编辑决定记录。文中未见预印本、勘误、更正或版本更新的声明，是否存在这些记录无法核实。可以确认的是：本文有明确的 Funding 段（2016YFC0901604、31771478）与作者简介，但没有利益冲突/竞争利益声明。

DeepSeek
