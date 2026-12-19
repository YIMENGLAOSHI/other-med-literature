# 人体各部位由人内源性逆转录病毒转录的 hervRNA 图谱（*Genome Biology*，2022）
证据基础：全文（*Genome Biology*，2022；DOI: 10.1186/s13059-022-02804-w）

## 第三遍：写作、报告规范与可复现性

### 三处数目在正文里对不上

第一处：部位特异的位点 7,566 个，从 13,889 减去后应余 6,323，但下一段的多部位分析把分母写作 6,196（66.2%，4,106/6,196），相差 127。这 127 只能在“在 ≥40 个部位表达”的那 127 个位点上找补，作者没有明说，读者要自己回推才能让账平。第二处：小脑段落先给 brain-cerebellum 3,848、brain-cerebellar hemisphere 3,881，紧接着写 “among the 4302 cerebellum hervRNAs, 1503 were cerebellum specific”——4,302 既不等于两者之和，也不等于其中任何一个，合并规则没有交代。第三处：HERV_00007673 的例子正文写“6 个脑亚区”，Fig 4a 图注写 “across 7 body sites”。三处都不动摇主结论，但都落在读者最想核对的位置上。

### 图注整段贴错了对象

Fig 4b 画的是 HERV_00003665 在非裔美国人（左）与欧裔美国人（右）中的表达，图注却写 “Except for BRNCTXB, the difference between males and females at each body site was significant (P < 0.01, Wilcoxon rank-sum test)”——这是 4a 的性别比较句子，被原样复制到了族裔面板。照着图注读，读者无法知道 4b 比的是哪两组、用了什么检验、为什么“除外 BRNCTXB”。这是排版层面的事故，但它发生在一张支撑“族裔差异”主结论的图上。

### P 值写到了双精度下限

三处关键 P 值写作 P<2.2×10−16（LTR12C 富集、HERV_00001917 模块富集、GBM 比较）。这是 R 能打印的最小双精度数，说明真实值更小但算不出来，此时应当补效应量：富集倍数、OR、或位点占比之差。全文的富集分析一律只给 P 不给幅度——full-length 富集 P=0.011、嵌合位点富集 P=4.2×10−5——读者无法判断这些富集在生物学上是否值得往下追。

### 定量与半定量验证的报告密度

RT-qPCR 采用 2−ΔCt、单一内参 GAPDH，没有引物扩增效率、熔解曲线、技术重复数与检测下限；RT-PCR 是 30 个循环的 2% 琼脂糖凝胶加 Sanger 测序，属定性。按 MIQE 的最低要求，这几项都是必报项。Fig 3c 只标 “***P < 0.001”，既没有检验名称也没有 n 的说明，而这一格正是“敲低有效”的唯一直接证据。

### 可得性明显好于同类，缺的是版本锁定

数据侧交代得完整：GTEx 经 dbGaP（phs000424.v8.p2）、1,000 Genomes 经 Geuvadis、TCGA 经 dbGaP（phs000178.v11.p8）、ENTEx 经 ENCODE，自产的 HSF RNA-seq 存于 SRA（PRJNA776713）；代码侧给到 GitHub 仓库与 Zenodo DOI（10.5281/zenodo.6540840）。在本批读过的稿件里，这是少见的两头都齐。缺的是一层可复现的锁定：Trinity、TACO、GMAP、RSEM 的具体参数与容器镜像；PEER 因子数为何直接沿用 GTEx 的分档；WGCNA 的 soft threshold 取 6 的依据（正文只给结果，没有 scale-free 拓扑拟合曲线）；置换检验与聚类是否设了随机种子。

### 结构与其他小问题

抽取出的文本里 “Abbreviations” 与 “References” 两节都是空的，参考文献因此无法逐条核对（这是抽取结果，不是作者的问题，但影响本次核查的边界）。正文对 “expressed”（过门槛的位点）与 “detected” 有混用，读者需要反复回 Methods 才能确认某处指的是哪一群。编码潜力的判定写“CPC2、CPAT、Pfamscan 三者重叠”，却未给各自的阈值与版本之外的参数。讨论里 “negative feedback-regulated DNA methylation” 是一个未做实验的机制猜测，用了肯定语气。

### 图注对“多少”的交代不齐

Fig 2a 只说蓝柱是位点数、红点是部位特异比例，没有给每个部位的样本量；Fig 2c 的 MDS 图注给出了 18 个组织编号的对照，却没有写距离度量（正文 Methods 里才写 Spearman 相关、1 减相关）与 stress 值；Fig 5b 写 “shown as the mean ± SD across body sites”，读者需要自己意识到这里的重复单位是部位而不是个体。这类信息放在图注里本该是自明的，现在要靠回翻 Methods 拼出来。

### 术语在 “body site” 与 “tissue” 之间滑动

全文的计数单位是 body site（42 个），但结果叙述里时而写 tissue，Fig 2c 图注一口气列出 adipose tissue、blood vessel、colon 等 18 个组织名，读者无法确认 42 与 18 的对应关系（一个 body site 是否可能包含多种组织，例如 skin 的日晒与非日晒两块被算作两个部位）。摘要的 “13,889 expressed HERVs” 与正文的 “13,889 locus-specific expressed HERVs (hervRNAs or human ervRNAs)” 指的是同一批注释单位，但 “HERVs” 与 “hervRNAs” 混用会让读者误以为前者是基因组元件数。按基因组中 HERV 元件的总量衡量，13,889 只是其中很小一部分，这个比例文中从未给出，读者容易把 8% 的基因组占比与 13,889 个位点直接对应。

### 无法核实（需补充材料）

各 body site 的实际 n；WGCNA 的模块数与拟合参数；随机种子与流程参数文件；Fig 4b 到底用了哪种检验；4,302 这个数的构成；127 个“≥40 部位”位点与 6,323 的对应关系是否在补充表里写明；参考文献的完整条目——正文与可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

本文在元数据中没有 peer_reviewed 字段，但正文本身交代了评审环节：文末有 “Review history is available as Additional file 3”，并有 “Peer review information” 一节写明 Tim Sands 为主编、与编辑部共同管理本文的编辑流程与同行评审。据此可以确认该刊对本文公开了评审历史，但评审的具体形式（是否公开审稿人身份、几轮）需打开 Additional file 3 才能确定，本批判无法核实。所据文本为 Genome Biology 的出版版本（摘要末句写 “The online version contains supplementary material available at 10.1186/s13059-022-02804-w”，正文含完整 Methods 与 Declarations），不是接收稿。正文未见预印本声明，也未见勘误、更正或版本更新的记录。

DeepSeek
