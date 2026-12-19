# miR-181a-5p 与 miR-181a-3p 协同抑制血管炎症与动脉粥样硬化（*Cell Death & Disease*，2019）
证据基础：全文（*Cell Death & Disease*，2019；DOI: 10.1038/s41419-019-1599-9）

## 第三遍：写作、报告规范与可复现性

### 引言末段有一句读不通的话

Introduction 最后一段写 "Here, we provide the evidence that both miR-181a-5p and miR-181a-3p are antiatherogenic miRNAs, miR-181a-5p, and miR-181a-3p that mimics and restrict the development of atherosclerotic lesions through inhibition of vascular inflammation by targeting NF-κB signaling pathway"。逗号之后没有谓语，"that mimics" 的先行词不明，全句无法解析。摘要同类问题更明显："MiR-181a-5p and miR-181a-3p cooperatively receded endothelium inflammation compared with single miRNA strand"，recede 是不及物动词，此处被当作 reduce 使用。这两处都出现在论文自我陈述核心主张的位置，摘要那句还会被 PubMed 与二次数据库照录。

### 拼写、下标与上标错误的密度偏高

可逐一列出的有：摘要与讨论两处的 "passager strand"（passenger）；Figure 3 图注与正文的 "LyG6-positive neutrophils"（应为 Ly6G，同段前文写作 Ly6G）；Figure 3f–i 图注里的 "IL-β"（应为 IL-1β）；"the aoric sinus plaque area"（aortic）；"Eight-week old apoE−/− mice were fed with hight-cholesterol diet"（high-cholesterol）；"HUVECs reveived NC-m or 181a-5p-m"（received，Figure 4c、5c 图注各一处）；"the potencial clinical use"（potential）；"Above envidence uncovered"（evidence）；"the pathphysiology of atherosclerosis"（pathophysiology）；"Western blotting was preformed"（performed）。另有一类排版事故是上标与正文粘连："importin-α molecules ... and miR-181b has been validated to inhibit vascular inflammation by target importin-α323"，"α3" 之后的 "23" 实为文献编号，却与蛋白名连写成了一个不存在的分子 "importin-α323"。读者若按字面检索，会查不到这个蛋白。

### 图 9 的图注只有半句

正文靠一句 "MiR-181a-5p and miR-181a-3p mimetics retard atherosclerosis progression through targeting TAB2 and NEMO, respectively, to block NF-κB activation and vascular inflammation (Fig. 9)" 收束全篇，而 Figure 9 的图注全文是 "A schematic diagram explaining the anti-atherosclerotic effects of miR-181a"，后面没有内容：没有说明图中包含哪些节点、箭头表示激活还是抑制、哪些环节有实验支持、哪些属于推测。对一篇机制图承载最终模型的论文，图注被截断意味着读者无法判断这张图与 Figure 4–8 的数据之间的对应关系。同一页上的 Figure 9 图像也不在文本中，无法核对图中是否画了未被实验检验的通路。

### 讨论里有一处数据归属不清

"Of note, this study also showed that that miR-181a is the second most dominantly expressed miR-181 family member in the aortic intima"。"this study" 指本文还是指所引的 Sun 等 2014（文献 23）？紧接的下一句 "MiR-181a expression is reduced in the aorta intima of apoE−/− mice received HFD23" 带了文献角标，说明前一句很可能也来自文献 23，但本文没有任何一个面板展示 miR-181 家族四个成员在主动脉内膜的相对丰度。以"this study"指代他人研究，会让读者把一条外部结论当成作者自己的新数据；这个数字（"second most dominantly expressed"）恰恰是本文选择 miR-181a 而非已知的 miR-181b 的立论依据之一。

### 效应量的报告方式让读者无法核对

Results 写 "miR-181a-5p and miR-181a-3p mimics administration reduced intercellular cell adhesion molecule-1 (ICAM-1) and vascular cell adhesion molecule-1 (VCAM-1) expression in aortic arch intima by 72 and 61, 64, and 57%, respectively"。四个百分数对两个分子、两个处理组，需要读者自行配对；"respectively" 在这里没有起到消歧作用。同类写法还有 "inhibited ... by 48, 44, and 40%, respectively" 与 "increased ... by 53, 64, and 39%"。统计学报告统一只给星号（*P < 0.05、**P < 0.01），Figure 3 的图注甚至同时给出 "**P < 0.01, ##P < 0.01 vs. HFD + NC-m" 两套符号却指向同一对照，读者无法判断两者的区别。以精确 P 值或效应量加置信区间替代星号，会让这些数字可被复算。

### 数据、材料与伦理披露

本文没有 Data availability 声明，补充材料以 Table S1–S3、Fig. S1–S8 的形式被反复引用（血脂四项、miR-181b/c 表达、oxLDL 与 LPS 刺激、importin-α1/α3、Ad 回补的 mRNA 与 ELISA、NEMO 3′UTR 报告基因等），但所据文本中不含这些补充文件的实体，关键数值因此无法核对。伦理侧只有一句 "This study protocol was approved by the Medical Research Ethics Committee of Sun Yat-sen University"，针对的是 35 份人血浆，没有批准编号；动物实验写 "performed in accordance with the policies of the Sun Yat-Sen University Animal Care and Use Committee"，同样无批号。HUVEC 由作者自行分离（"isolated and cultured as previously described"），脐带取材的知情同意与伦理审批一字未提。正面的一项是参考文献 47 条格式规范、编号连续，可以逐条核对。

### 无法核实（需补充材料）

- 补充表 S1、S2 的血脂原始数值与统计；
- 补充图 S1–S8 的实体内容；
- HUVEC 分离的伦理批准与脐带供者知情同意；
- 动物与临床样本的伦理批准编号；
- Figure 9 的完整图注与图中通路标注；
- 讨论中 "second most dominantly expressed" 一句的原始数据来源；
- 各面板星号所对应的精确 P 值与检验；
- 图像原始文件与斑块定量的读片记录。

## 版本与同行评审状态

本文在 PubMed/MEDLINE 中有收录记录（PMID 31064980），但本库元数据没有 peer_reviewed 字段，本批判不把"已通过同行评审"当作来自元数据的事实。所据文本为出版方 PDF 抽取件，标注 Edited by G. Calin，并给出 Received 16 November 2018、Revised 20 March 2019、Accepted 15 April 2019 三个日期，页码 1–15，结构与参考文献完整。该刊不随文公开评审人姓名与评审报告，文本中也没有预印本、勘误或版本更新的线索，因此本文的评审类型（单盲或双盲）与修回幅度均无法确认，写作层面的判断只能按"已发表版本"对待。

DeepSeek
