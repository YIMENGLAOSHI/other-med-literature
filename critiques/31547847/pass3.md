# 具有新活性的重组 Sj16 蛋白经 M2 巨噬细胞减轻日本血吸虫诱导的小鼠肝肉芽肿炎症与纤维化（*Parasites & Vectors*，2019）
证据基础：全文（*Parasites & Vectors*，2019；DOI: 10.1186/s13071-019-3697-z，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 一处图号指向了另一张图

`rSj16 protein and Sj16 peptide increased M2 macrophages in liver` 一节的正文写"there were significant increases in the percentage of F4/80+CD206+ (4-fold) in the liver of Sj16 peptide (Fig. 6b; F(3, 19) = 12.142, P = 0.003) and PZQ + Sj16 peptide-treated mice (> 8-fold, Fig. 5b; F(3, 19) = 12.142, P < 0.0001) compared with the PBS group (Fig. 6b)"。同一句里，同一个数据先引 Fig. 6b、再引 Fig. 6b，中间夹了一个 Fig. 5b；而 Fig. 5 是体外巨噬细胞极化的图（"peritoneal macrophages ... stimulated with LPS, GST, rSj16, Sj16 peptide, or medium alone"），不含任何体内肝脏数据。读者按图号翻过去会看到一张完全无关的图。同一句里 F(3, 19) = 12.142 也被用了两次，配了 P = 0.003 与 P < 0.0001 两个值，与第一遍提到的统计报告问题同源。

### 拼写与符号错误的分布，以及一处明显的单位问题

可以逐处指出的有：`rSj16 protein and Sj16 peptide alternatively activate M2 macrophages` 的图注写"Peritoneal macrophages obtained from BABL/c mice"（应为 BALB/c），正文同一段也写"peritoneal macrophages isolated from normal BABL/c mice"，两处都错；蛋白分子量在摘要写"16-kDa"、正文写"16 KDa"（K 应小写）；"Affinity PakDetoxi-Gel Endotoxin Removing Gel"两处单词粘连；Fig. 4 的图注里"&&&P 0.001"缺了小于号，"&P < 0 .05"多了一个空格；"Fig. 3a,)"括号与逗号的位置颠倒。单位方面，`Macrophage isolation and culture` 一节两次写"streptomycin (100 mg/ml)"，而链霉素的常用工作浓度是 100 µg/mL，相差三个数量级；这个浓度对细胞是有毒的，若真按 100 mg/mL 配制，腹腔巨噬细胞的存活与表型都会受影响，而 Fig. 5 的全部体外结论都建立在这批细胞上。

### 补充材料的引用没有清单，数据可得性也没有声明

正文引用了"Additional file 1: Table S1"（血清细胞因子原始值）、"Additional file 2: Table S2"（虫负荷与虫卵数）、"Additional file 3: Table S3"（联合治疗的细胞因子）、"Additional file 4: Figure S1"（Sj16 在尾蚴、成虫、虫卵中的表达）四份材料，但 `Supplementary information` 一节下面紧接着就是 `## Abbreviations`，没有任何条目、文件名或标题。也就是说，读者拿到的这一版文本里，四份被正文当作证据引用的附件没有索引。同时，全文没有 Data Availability 段落，重组蛋白的序列、引物、抗体货号（部分给出）与原始图像都没有公开渠道。

### 缩写表与正文的覆盖不匹配

`## Abbreviations` 列了 14 条（Th1、PZQ、rSj16、LPS、GST、SDS-PAGE、i.p.、ig、H&E、FITC、DAPI、CBA 等），但正文高频使用且未列入的至少有：FCM（流式）、M1/M2、Arg-1、CD206、CD16/32、TGF-β、Th17、PBS、BSA、SEM。反过来，表里给了"ig, intragastric injection"这一条，而正文相应的表述是"administered by oral gavage"与"by an intragastric injection"，两种说法并存，缩写与正文用词不统一。缩写表的作用是让非本领域读者一次查到，覆盖不全时它反而增加了查找成本。

### 结构上把方法与图注混在一起

`Experimental design` 一节的起始内容其实是 Fig. 1a 的图注："rSj16 protein and Sj16 peptide alleviated hepatic granuloma in S. japonicum infected mice. a The experiment flow chart. Infected BALB/c mice were respectively injected with PBS, GST protein (50 µg/d), rSj16 (50 µg/d), Sj16 peptide (50 µg/d) for 7 consecutive days before the animals sacrificed at 6, 8 and 10 weeks post-infection. b H&E staining ... Similar results were obtained in two repeat experiments"。图注被排进了方法节，随后才是真正的分组描述。这种混排在抽取文本里尤其明显：读者会以为"4–5 mice per group"是方法的设定，而它其实是 Fig. 1c 的图注文字，与方法的"Five mice were assigned"并不一致。同样的混排出现在 Fig. 2、Fig. 3、Fig. 4 之前，四张图的图注都在方法或结果段落之间游离。

### 三张图对"重复了几次"给出两个答案

Fig. 1c 与 Fig. 2 的图注都以"Similar results were obtained in two repeat experiments"结尾，而 Fig. 3 的图注写"Similar results were obtained in three repeat experiments"。同一课题、同一批动物、同一套处理，细胞因子那一组据称做了三次重复，病理那两组只有两次。这在逻辑上并非不可能——不同指标的重复次数可以不同——但正文没有解释为什么，也没有说明"两次重复"是指两批独立感染还是一次实验内的两批取材。Fig. 6 的图注又给出第三种口径："Results are expressed as the mean ± SEM of 2 independent experiments (n = 6)"，把"两次独立实验"与"n = 6"并列。三种表述分散在四张图的图注里，读者要拼出"这篇到底做了几批动物"需要把图注逐条读完。

### 结论段的"for the first time"没有任何检索支撑

结论写"these data demonstrate for the first time the anti-inflammatory and anti-fibrotic effects of Sj16 in schistosomiasis using a mouse model"，讨论开头也写"the results of the present study provide the first evidence that the anti-inflammatory protein rSj16 has significant protective effects in S. japonicum-infected mice"。这两句的限定是"in schistosomiasis"与"in S. japonicum-infected mice"，从字面上很难被推翻，因为 Sj16 是这个团队自己发现并命名的分子，别人不太可能先做过。但"first"在学术写作中通常需要有检索声明支撑，例如"据我们所知，截至某年某月检索 PubMed/CNKI 未见报道"。本文只写"To our knowledge"（讨论）与"for the first time"（结论），没有给检索范围。对一篇以新分子为核心的论文，这类声明的成本很低，缺失则会让读者在引用时不得不自己加限定。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录；所据文本为 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为出版方定稿还是接收稿。正文未交代期刊采用的同行评审类型，文本中也没有审稿意见、作者答复或编辑决定记录。文中未见预印本、勘误、更正或版本更新的声明，是否存在这些记录无法核实。可确认的是：`## Ethics approval and consent to participate` 写明"Animal experiments were reviewed and approved by the Institutional Animal Care and Use Committee of Sun Yat-sen University (Permit No: 2016-104)"并遵循《实验动物福利国家指南》，`## Abbreviations`、作者贡献与 Springer 的 Publisher's Note 均在文本中，并列明 Jia Shen 与 Lifu Wang 为共同第一作者。

DeepSeek
