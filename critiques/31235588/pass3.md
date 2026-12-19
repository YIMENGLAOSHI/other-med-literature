# LINC00673-v4 通过激活 WNT/β-catenin 信号促进肺腺癌侵袭（*Proceedings of the National Academy of Sciences of the United States of America*，2019）
证据基础：全文（*Proceedings of the National Academy of Sciences of the United States of America*，2019；DOI: 10.1073/pnas.1900997116，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 参考文献第 36 条是一篇关于喙鲸的海洋生物学论文

讨论有一句：「Moreover, DDX3 promotes cellular stemness and epithelial–mesenchymal transition and inhibits the sensitivity to EGFR-TKI in NSCLC cells (36)」。按文末的文献表，第 36 条是「Tyack P. L., Calambokidis J., Friedlaender A., Goldbogen J., Southall B., Formal comment on Schorr GS, Falcone EA, Moretti DJ, Andrews RD (2014) First long-term behavioral records from cuvier's beaked whales (Ziphius cavirostris) reveal record-breaking dives. PLoS ONE 9(3): e92633 … PLoS One 10, e0142287 (2015)」。这是一篇关于柯氏喙鲸潜水行为的海洋哺乳动物学评论，与 DDX3、EMT 或 EGFR-TKI 没有任何关系。也就是说，正文这句关于 DDX3 生物学功能的关键陈述，其唯一引文指向了一篇完全无关的论文。这一处的性质需要分清：它可能是引文编号错位（原意应指向另一篇），也可能是文献表在排版时被替换；无论哪种，读者顺着编号核查都会落空，而这句陈述恰恰是本文"DDX3 在 NSCLC 中具有致癌作用"这一背景判断的支点。

### 一处术语解释把 PhyloCSF 的分数说成了"脑脊液评分"

Figure 1B 的图注写：「PhyloCSF analysis was performed to assess the maximum cerebrospinal fluid (CSF) scores of LINC00673-v4 and other known coding and noncoding RNAs」。PhyloCSF 是比较基因组学中用于判断序列是否具有蛋白编码潜力的工具，其输出是一个对数似然比的分数；"CSF"在这里与脑脊液（cerebrospinal fluid）没有任何关系，把它展开为"脑脊液评分"会让读者完全误解这张图在做什么。同一篇里还有一处类似的缩写错误：引言写「coreceptors low-density lipoprotein receptor-related protein 5 or 6 (LPR5 or LPR6)」，正确的缩写是 LRP5/LRP6（low-density lipoprotein receptor-related protein），"LPR"既不是该蛋白的标准缩写，也与文中反复出现的"LDL receptor-related protein"不一致。这两处不影响实验，但都出现在"向读者解释方法/背景"的位置上。

### 治疗实验的名词与写法不统一

结果写「we also utilized an antisense LNA GampeRs for LINC00673-v4」，同一段后文写「The LINC00673-v4 antisense LNA GapmeRs-treated groups」与「LINC00673-v4 GapmeRs represents a potential therapeutic approach」。正确拼写是 GapmeR（LNA GapmeR，一种由 Roche 开发的反义寡核苷酸化学型），文中出现了「GampeRs」「GapmeRs」「GapmeR」三种写法，且单复数混用。这类拼写问题本身很小，但它与另一件事叠加时会带来实际困难：GapmeR 的化学结构与给药特性是这类实验能否重复的关键，而本文既没有给序列，也没有给化学修饰与剂量（见第一遍），读者既拼不出正确名称、也查不到配方。

### 伦理批准只有"获得批准"一句，没有批号

「Study Approval」全文为：「Prior patient consent and approval from the Institutional Research Ethics Committee of Sun Yat-sen University were obtained for the use of these clinical materials for research purposes. All animal procedures were approved by the Institutional Animal Care and Use Committee of Sun Yat-sen University」。人体样本与动物实验各有对应的委员会，但两者都没有批准编号，也没有说明知情同意的形式（书面或口头）、样本是否去标识、以及 119 例存档标本是前瞻收集还是回顾调取。本文涉及 15 对新鲜肿瘤组织、119 例存档组织、患者来源原代细胞（Figure S11）与多批裸鼠实验，样本量与来源都不小，批准编号的缺失使读者无法核对伦理授权是否覆盖了这些用途。

### 数据可得性与补充材料的可及性

「Data Availability」写「All data generated and analyzed in this study are available with the paper and SI Appendix online」。本文的分析主要建立在 TCGA 与 TANRIC 公共数据之上，这部分是可及的；但 119 例队列的 qPCR、ISH 与拷贝数数据、15 对组织的表达数据、以及全部动物实验的原始记录都没有独立存放。更实际的问题是正文对 SI Appendix 的依赖程度：从图 S1 到图 S13、表 S1 到表 S11，几乎每一个关键结论都要读者跳到补充材料才能核对（转录本筛选见图 S1、全长与结构见图 S2、异构体丰度见图 S4、敲低效率见图 S5A、体内结果见图 S6、TCF4/LEF1 的回补见图 S7D–H）。正文七张图承担的是"结论"，补充材料承担的是"证据"。在这种结构下，若补充材料无法获取，正文的大部分论断就不可核查。

### 无法核实（需补充材料）

参考文献 36 的正确出处与正文引文编号是否错位；PhyloCSF 分数的正确表述；LPR5/LPR6 是否为 LRP5/LRP6 的笔误；GapmeR 的序列、化学修饰与剂量；人体与动物伦理的批准编号；119 例存档标本的收集方式与知情同意形式；SI Appendix 图 S1–S13 与表 S1–S11 的内容；119 例队列 qPCR 与拷贝数的原始数据。以上均无法从所据文本核实。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML 抽取的纯文本，末尾保留了「The authors declare no conflict of interest.」「This article is a PNAS Direct Submission.」「This article contains supporting information online at …」三条脚注，说明它对应出版方网页正文；「Direct Submission」指作者经院士通道直接投稿，这一提法本身不等同于评审类型，正文未说明具体的评审过程。文本没有 PDF 的页码与期刊页眉，无法据此判断定稿与接收稿的差异；参考文献保留完整作者、期刊与年份，说明转档保留度较高。元数据中没有 peer_reviewed 字段，本文是否经同行评审无法由文本单独确认。正文没有出现预印本、勘误、更正或版本更新的说明。通讯作者与单位在文本中未保留，责任作者无法确认；综合以上，本批判只就已见文本立论。

DeepSeek
