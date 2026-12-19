# 致癌长链非编码 RNA FAL1 在人类癌症中的作用（*Molecular & cellular oncology*，2015）
证据基础：全文（*Molecular & cellular oncology*，2015；DOI: 10.4161/23723556.2014.977154，PMC 正文 HTML）

## 第一遍：体裁定位与数字口径

### 这是一篇复述自己已发表工作的评论，没有新增分析

正文的第一句结论性陈述是 "Our work reveals that lncRNA FAL1 (focally amplified lncRNA on chromosome 1) is frequently and focally amplified in human cancers and mediates oncogenic functions."，随后 "In our recent study, to characterize the landscape of lncRNA gene SCNAs across cancers we conducted a genome-wide survey..."。全文没有新数据、没有新的再分析、也没有对他人工作的独立评价；它的功能是把一篇原始论文的发现压缩成一篇短文。这在 *Molecular & cellular oncology* 的 "Author's View" 体例里是允许的，但评论的价值应来自原始论文之外的增量：领域定位、方法学反思、未解决问题。本文在这三方面提供的都很薄——领域定位只有一句"我们给这个领域添了一个新成员"（"Our findings add a new player, FAL1, to this field"），方法学反思没有，未解决问题只在结尾转成了一句展望。于是这篇短文的实际信息量约等于原始论文的摘要加一段机制概述，读者若已读过原文，得不到新东西；若没读过，又拿不到可核查的细节。

### 同一个定义在摘要与正文里写了两遍

摘要段写 "Long non-coding RNAs (lncRNAs) are defined as RNA transcripts larger than 200 nucleotides that do not appear to have protein-coding potential."，进入正文后又一次写 "Long noncoding RNAs (lncRNAs) are defined as RNA transcripts that are larger than 200 nucleotides but do not appear to have protein-coding potential."。两句话除措辞微调外完全同义。在不到一万字符的短文里，一段定义性文字占掉两处，说明成稿时没有做过压缩。除了篇幅问题，它还暴露了结构问题：摘要与正文开篇的功能重叠，随后讲 SCNA 背景，接着又重新从 lncRNA 的定义讲起，读者要读到正文中段才进入 FAL1 本身。

### "平均 12.0% 与 7.6%"缺一个最关键的离散度

核心数字是："we conducted a genome-wide survey of single nucleotide polymorphism (SNP) microarray data in 2,394 tumor specimens from 12 cancer types. We analyzed SCNAs of 13,870 lncRNAs... Across the 12 tumor types, we found a high frequency (more than 25% specimens of a given type of tumor) of copy number gain and loss in an average of 12.0% and 7.6% of lncRNAs, respectively. Additionally, lncRNA SCNA profiles were tumor type specific."。这里有三层口径没有交代。第一，"平均 12.0%"是 12 个瘤种各自比例的算术平均，还是按样本量加权的平均，文中未说。第二，既然紧接着强调"瘤种特异"，那么 12 个瘤种之间的分布范围就是最重要的统计量，而文中只给了均值，没有范围、没有最小最大值、没有标准差；一个"平均 12.0%"可以来自 12 个瘤种都在 10%–14%，也可以来自从 2% 到 30% 的剧烈波动，两种情形对"瘤种特异"的支持力度完全不同。第三，"more than 25% specimens of a given type" 是筛选高频事件的阈值，这个 25% 是预先设定的还是事后选的，没有说明；换一个阈值，被选中的 lncRNA 集合会整体改变。

### 两个筛选条件的门槛同样是事后设定的

"we applied 2 more selection criteria for the above lncRNAs with high frequency of copy number gain and loss: (1) the lncRNA is located in a focal amplicon; and (2) the RNA transcript of the candidate is detectable in more than 50% cancer cell lines (a total of 40 lines from the NCI60 cancer cell line panel)."。两点值得追问。其一，"located in a focal amplicon" 需要说明 focal 的判定标准（峰宽上限？相对于臂水平的拷贝数比？用哪种算法如 GISTIC 的 q 值与 broad/focal 分类），文中只给了概念。其二，"detectable in more than 50% cancer cell lines" 的"可检测"依赖表达谱的检测灵敏度与阈值；在 40 株 NCI60 细胞系上设 50% 这条线，等于要求候选 lncRNA 在至少 20 株里被检出，这既筛掉了组织特异的低丰度转录本，也使得最终选出的 FAL1 天然偏向"广泛表达"。广表达本身不是缺点，但它是筛选规则的产物，而不是 FAL1 的独立属性；后文把 FAL1 当作普遍性致癌 lncRNA 时，应当记住这一点。

### 临床关联只有方向，没有强度

"we found that expression and SCNA of FAL1 is associated with clinical outcomes in patients with ovarian cancer."。这是全文唯一的临床陈述，只有方向、没有量：没有风险比、没有生存曲线的分组依据、没有随访时间、没有是否做过多因素校正。对一篇要把 FAL1 推向"informative biomarker"的评论，这句话是全部临床证据，却薄到无法评估。同一段还写 "Concordantly, FAL1 downregulation by siRNA delivery inhibited orthotopic tumor growth in a mouse ovarian cancer model."——"orthotopic" 与 "mouse ovarian cancer model" 说明用了动物，但组数、动物数、给药方案、终点全部没有。

### "拷贝数改变导致表达改变"被写成一条定律

背景铺陈处以 "Normally, SCNA leads to changes in expression levels of the genes encoded by the SCNA loci; depending on gain or loss of the copy number, gene expression level is increased or decreased, respectively."。这是一条过强的因果表述。拷贝数与表达的相关性在基因组尺度上是显著的，但落到单个基因座，大量扩增并不伴随表达升高（受启动子甲基化、增强子可用性、转录本稳定性影响），这也是"拷贝数驱动基因"需要逐个体做功能验证的原因。本文的整个筛选逻辑建立在这条表述上：先找高频扩增，再要求可检测表达，然后认定该 lncRNA 有致癌功能。实际上第二个条件（在超过 50% 细胞系中可检测）恰恰是为了补上"扩增不等于表达"这一缺口，但正文没有把这层关系写出来，于是读者会把"扩增"当成"表达上调"的代理。这一措辞问题会直接影响对后文"FAL1 高频扩增"这一发现量级的理解。

### 无法核实（需补充材料）

12 个瘤种各自的 lncRNA SCNA 比例与离散度；25% 与 50% 两个阈值的设定依据；focal amplicon 的判定算法与参数；卵巢癌队列的样本量、随访与生存分析模型；原位移植瘤实验的动物数、给药剂量与终点；2,394 例样本的平台与来源——正文均未提供，本批判无法核实。

DeepSeek
