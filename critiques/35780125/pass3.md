# 抑制 LIN28B 通过解除翻译抑制使细胞对 p53 恢复性 PPI 治疗敏感（*Oncogenesis*，2022）
证据基础：全文（*Oncogenesis*，2022；DOI: 10.1038/s41389-022-00412-8，PMC 正文 HTML）

## 第三遍：药物命名、合规声明与报告完整度

### 同一个药在三个地方三种拼法

Fig. 6G 的正文写 "We further confirmed these results using another two types of p53–MDM2 PPIs, Siremadin and Idasanutlin (RG7388)"，图注亦写 "treated by various concentrations of Siremadin and Idasanutlin (RG7388)"，而方法节写 "Siremadlin (HY-18658)"。三处指同一化合物，其中 "Siremadin" 缺一个字母。这不是孤立的拼写问题：p53–MDM2 抑制剂这一领域里，Siremadlin（HDM201）与若干名称相近的化合物同时存在，写错一个字母会让读者无法确认实验用的是哪一个。同类问题还有 "MI773"（正文与图注）与 "MI773 (S7649)"（方法），标准写法通常带连字符；"Nutlin3a" 与 "Nutlin-3a" 在文中交替出现。药物名称是转化类论文的核心标识，这类不一致会直接影响他人复用。

### 用了异种移植瘤，却没有伦理声明

Fig. 2D 的图注写 "Representative immunohistochemistry staining image of p53 in LIN28B knockdown (shLIN28B) and overexpression (LIN28B) xenograft tumors. Bar, 100 μm."，正文写 "Immunohistochemistry (IHC) staining of p53 in A2780 and TOV-112D xenograft tumors further supported the observations in cell lines"。这是明确的动物实验：需要动物伦理批件号、动物来源、饲养条件、每组只数、接种细胞数与观察终点。全文没有任何一节涉及伦理或动物使用，也没有说明每组移植了多少只小鼠、IHC 用了几个瘤块、判读是否盲法。一篇涉及活体动物的论文缺这一节，不是格式遗漏，而是可核查链条的缺口；读者甚至无法知道这项动物实验是否获得过批准。

### 数据可得性写成"可向作者索取"

`## Data availability` 一节的原文是 "All data needed to evaluate the conclusions in the paper are present in the paper and/or the Supplementary Materials. The eCLIP-seq dataset was downloaded from GEO database under accession code GSE178259. Additional data related to this paper may be requested from the authors."。三句话里第一句是期刊模板，第二句交代的是别人的数据，第三句是"可索取"。本文自己产生的数据——qPCR 的 Ct 值、CCK8 的原始读数、IC50 拟合、蛋白印迹的未裁剪图像、RNA-IP 的富集倍数——没有任何一项有存放编号或源数据表。对一篇结论全部由这些读数支撑的论文，"可向作者索取"把复核权留在了作者一侧。相比之下，利益声明倒是完整的："The authors declare no competing interests."。

### RNA-IP 用的抗体没有货号

方法节 "RNA-immunoprecipitation (RNA-IP)" 写 "LIN28B antibody (1:75, Cell Signaling Technology), RPL26 antibody (1:50, Abcam) or control IgG was added to protein-A Sepharose beads"；而 Western blot 一节给了完整货号（"LIN28B (1:1000; Cell Signaling Technology, #11965)"、"RPL26 (1:1000; Abcam, ab59567)"）。两节用的是不是同一支抗体，文中没有说；RNA-IP 用的 LIN28B 抗体既无货号也无克隆号。本文关于"LIN28B 结合 TP53 5′UTR"的全部体内证据（Fig. 4A）都来自这支抗体，缺货号意味着这项关键实验无法被独立重复。RPL26 抗体在 RNA-IP 里用的是 1:50、在 Western 里是 1:1000，两个浓度相差二十倍，也未说明原因。

### 三套 sgRNA，没有说哪一套用在哪里

"Virus transduction and generation of stable cell lines" 一节先写 "the cas9, sgCtrl (PGMLV-GM1, ACGGAGGCTAAGCGTCGCAA) and LIN28B sgRNA (PGMLV-GM1, #1ACATCGACTGGAATATCCAA; #2 CATCGACTGGAATATCCAAG) lentiviruses were purchased from Genomeditech (China)"，同段末尾又写 "For CRISPR-Cas9 knockout, the human LIN28B sgRNA (TTCTCAGGCGGGGCTAGCAA) was purchased from Genomeditech."。三套 sgRNA 的序列不同，却没有一句说明哪一套用于构建哪一株敲除细胞、是否做过敲除验证（文中只有 "Efficacy of LIN28B knockdown or knockout were determined by western blots"，即以蛋白缺失代替基因型鉴定）。同时 "put-back of LIN28B in LIN28B-depleted A2780 using CRISPR-Cas9 method (sgLIN28B)" 这句话把两件事并作一件：敲除是 CRISPR 做的，回补是 "pMSCV-neo-hLIN28B retroviral expression vector" 做的，写成"用 CRISPR 方法回补"会让读者误解实验设计。

### 关键数据外置到七张补充图里

正文引用了 Supplementary Fig. 1 至 7 与 Supplementary Table 1、2。其中若干处不是边角料，而是论证的支点："Without camptothecin treatment, only minor induction of apoptosis was observed as indicated by cleaved caspase3 with long exposure in western blots (Supplementary Fig. 1F) and <5% of apoptotic cells in FACS analysis (Supplementary Fig. 1G)"；"Using a concentration significantly higher than the reported IC50 of HY-100692, we found that LIN28B-mediated sensitivity to MI773 remained unchanged (Supplementary Fig. 7A, B)"；以及决定细胞系能否用于 PPI 实验的 p53 状态（"The p53 status of cell lines was listed in Supplementary Table 1"）。这三处分别支撑"凋亡确由 p53 介导"、"机制不依赖 let-7"、"所用细胞系适合 p53 恢复性治疗"三个结论，全部不在正文。补充材料不在本批判所据文本之内，读者在正文层面无法核对它们；而一份把核心对照外置的稿件，其正文的可评估性天然低于表格齐全的稿件。

### 语言与署名层面的疏漏

摘要写 "The level and function of p53 are fine-tuned through multifaced mechanisms"（multifaceted 拼错），讨论写 "the let-7 circuit was likely negligeable"（negligible 拼错），摘要写 "the 5′΄ untranslated region"（prime 与 keraia 混用）。作者贡献声明写 "JS, JHS, and XJ designed the experiments and analyzed results"，而共同一作声明是 "These authors contributed equally: Jiahao Shi, Xiaoliang Jin."——读者无法确定 JS 与 JHS 是否为同一人，也就无法核对谁做了什么。这类问题单看都可修补，但集中出现在一份已有七张补充图、两张补充表的稿子上，说明终稿校对被压缩了。

### 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，故无页码、无期刊页眉页脚，无法从版式判断所读是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，不能据此确认评审状态。正文没有任何关于审稿流程、审稿人或编辑决定的说明，期刊采用何种评审类型（开放评审、单盲或未声明）在本篇文本中无从判断。全文未提及预印本、勘误、更正或版本更新；可确认的只有 DOI 10.1038/s41389-022-00412-8 与 2022 年的出版信息，以及文中引用的公共数据编号 GSE178259、GSE154065、GSE104917。需要说明的是，参考文献只剩题目很可能来自抓取时的字段丢失；但异种移植瘤无伦理声明、数据可得性写"可索取"、RNA-IP 抗体无货号三项属于正文内容本身，不因抓取方式而改变。是否存在后续更正，无法核实。

DeepSeek
