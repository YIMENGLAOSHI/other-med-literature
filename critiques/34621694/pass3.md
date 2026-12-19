# 轮虫的分子鉴定及其在双脐螺生物防治中的潜在用途（*Frontiers in Cellular and Infection Microbiology*，2021）
证据基础：全文（*Frontiers in Cellular and Infection Microbiology*，2021；DOI: 10.3389/fcimb.2021.744352，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 两处空括号把该有的引用位置留成了空白

`Phylogenetic Analysis` 一节写"the sequences obtained from sequencing and the National Center for Biotechnology Information (NCBI) databases () were aligned"；`Species Identification of Rotifer` 一节写"The sequence similarity between these two clusters was greater than 97% according to the BLAST results ()"。两处括号里本应是一个补充表号或补充图号，发表版中却是空的。第一处关系到参考序列从哪里取、取了多少条；第二处关系到"97%"这个数字的出处——而 97% 正是把样本定到属的唯一量化依据。一个读者若想核对 97% 是与哪条序列比出来的，会发现自己没有可查的编号。

### 图注与表格标题里出现了把对照写反的句子

Fig 4A 的图注是"Pictures of juvenile B. straminea being exposed to rotifers (right) and control group with rotifer exposure (left)"——对照组被写成"with rotifer exposure"，与整段"with or without rotifers"的二分直接矛盾。`Rotifer Exposure Affects the Fecundity and Sexual Maturation Time of B. straminea` 这个小节标题断言"影响繁殖力"，而该节第一句就是"We found no significant differences in the number of egg masses per snail per day ... the number of eggs per snail ... or the number of eggs per mass"，三句之后又写"Our study showed that there was no significant difference in the fecundity"。标题与内容是反的。Table 2 的标题写"Mean ± SEM"，正文写"median life span"；Table 3 的数值方向与正文相反。四处错位都出现在承载主要结论的图表上，读者若只看图表会得到与只看正文不同的理解。

### 方法里写了"cDNA"，而提取的是基因组 DNA

`Amplification and Sequencing` 一节写"The PCR amplification system for the target gene comprises 1 μl of cDNA, 12.5 μl of a mixture, 1 μl of forward primer, 1 μl of reverse primer, and 9.5 μl of double deionized water"，而上一节 `DNA Extraction` 明确说的是"Total DNA was extracted separately from approximately 30 mg of head–foot or the entire rotifer"，全文没有任何逆转录步骤。以 cDNA 指代模板 DNA，会让读者以为做了 RT-PCR；这不是术语宽容的问题，而是模板类型被写错。同一节还有"12.5 μl of a mixture"——混合物的成分（缓冲液、dNTP、聚合酶）完全没有交代；"The PCR products were detected on 3% agarose gel"对一个约 750 bp 的产物而言浓度偏高，通常用 1%–1.5%，正文没有说明为什么用 3%。这些细节决定别人能否重复出这条带。

### 数据可得性与凭证标本

`Data Availability Statement` 写"The data presented in the study are deposited in the GenBank repository, accession number (OK156495-OK156499). Please contact the author for additional data requests."五条序列对应轮虫与螺的 coxI，这一点是达标的；但支撑"molluscicide effect"的全部实验数据——各组的存活曲线、壳径测量、产卵计数、孵化率——没有任何公开表格，只留了一句"联系作者"。分类学方面，正文给出了"Philodina sp. sz1"与"sz2"两个代号，却没有凭证标本编号、没有保藏机构、没有活体培养物的存放信息；对一项提出新代号的描述性工作，这使其他研究者无法获得可比对的实物。

### 生物安全与实验材料来源

本文涉及在中国实验室里维持曼氏血吸虫生活史（"Each snail was exposed to 10 S. mansoni miracidia"），而曼氏血吸虫在中国并非本地流行种。全文没有出现任何生物安全等级、虫株来源（哪一株、来自哪个机构）、螺的引入许可或实验室废弃物处理的说明；也没有说明这批 B. straminea 是野外采集还是实验室传代，若为野外采集，采集是否涉及保护区或入侵种管理规定。本文不涉及脊椎动物实验，因此不需要动物伦理批准，但寄生虫生活史的实验室维持在中国有明确的管理要求，一段话的交代是必要的。

### 单位、缩写与数字的一致性

正文在"We selected the 2-week-old Biomphalaria snails for S. mansoni-infected experiments"与"we selected 5-week-old snails for further studies"之间切换；寿命的起点因此不是同一个发育阶段，而 Table 2 的 401 天与 334 天没有说明从孵化算起还是从 5 周龄算起。摘要写"we collected two samples of rotifers from Shenzhen"，方法写"we collected about 100 snails from each sampling site"，两个采样点的螺数与轮虫样本数之间没有对应关系。Fig 2B 的图注写"Marker: about 750 bp"，而正文全程未给出 coxI 扩增产物的预期长度。这些都不影响结论方向，但它们累加在一起，使一篇以"鉴定 + 效果评估"为双重目标的小篇幅论文在复现性上留下大量空白。

### 一篇小篇幅论文装了两件事，摘要的 Results 段堆了八个结论

摘要的结构是 Background / Results / Conclusions 三段，其中 Results 一段内连续给出：采到两个轮虫样本、发现红黑两种表型的螺、按 coxI 归入 Philodina 属、不影响孵化率、促进幼螺死亡、不影响繁殖力但繁殖表现更低、壳径变小、寿命下降 16.61%、感染螺死得更快、B. glabrata 结果类似。十个陈述压在一段里，没有一句给出样本量或效应量。这种写法在结构上把"物种记录"与"效果评估"两件事混成一件，读者很难分辨哪一条是本文的主要发现，哪一条只是顺带观察。结论段则把落点全部放在应用上（"may be a potential use and supplement in controlling snail-borne schistosomiasis transmission"），而数据最扎实的那部分——形态与分子鉴定、两个采样点的分布记录——反而只在结论的前半句一笔带过。对一篇实际核心是"深圳双脐螺壳上轮虫的分类学记录"的文章，摘要与结论的重心分配是反的。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录；所据文本为 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为出版方定稿还是接收稿。Frontiers 通常在文章页面标注评审类型与评审者姓名，本抽取文本中没有这一板块，因此其同行评审类型无法核实；文本中也没有审稿意见或作者答复。文中未见预印本、勘误、更正或版本更新的声明，是否存在这些记录无法核实。可确认的是：序列已存入 GenBank（OK156495-OK156499），文本末尾给出 Data Availability Statement，但资助与利益冲突段落未出现在本次抽取的正文中。

DeepSeek
