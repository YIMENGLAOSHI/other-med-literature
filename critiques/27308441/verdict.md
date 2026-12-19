# 致癌长链非编码 RNA FAL1 在人类癌症中的作用（*Molecular & cellular oncology*，2015）
证据基础：全文（*Molecular & cellular oncology*，2015；DOI: 10.4161/23723556.2014.977154，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **全文复述自己的原始研究，却从未指名那篇论文（第三遍发现，最要害）**：正文所有实质内容都以 "In our recent study"、"Our work reveals"、"Several functional experiments were conducted" 起头，从头到尾没有给出被复述论文的作者、期刊或编号；`## References` 共 10 条且只有题目，其中 "A Functional Genomic Approach Identifies FAL1 as an Oncogenic Long Noncoding RNA That Associates with BMI1 and Represses p21 Expression in Cancer" 显然就是原始论文，但正文没有建立任何映射。读者因此无法区分哪些是原始数据、哪些是本文作者新增的解释，也无法核对 "FAL1 dramatically enhanced the efficiency of malignant transformation"、"inhibited orthotopic tumor growth in a mouse ovarian cancer model" 这类转述与原文是否一致。

2. **机制链的关键一环只有动词，没有实验（第二遍发现，最要害）**：从 "BMI1... was initially identified and validated as a FAL1-interacting partner" 到 "FAL1–BMI1 association significantly enhanced BMI1 protein stability as well as the level of ubH2AK119" 之间，没有直接结合的证据、没有半衰期测定、没有结合缺陷突变体，也没有催化失活 BMI1 的回补。空间证据只到 BMI1 一侧："BMI1 protein was found to be associated with the promoter regions of these target genes dependent on the presence of FAL1"，FAL1 自身在 p21 启动子上是否有占位从未测量。于是"scaffold 把 BMI1 带到 p21 启动子"与"FAL1 只是维持 BMI1 蛋白池、BMI1 按自身亲和力分布"两种模型无法区分，而两者对治疗策略的含义完全不同。

3. **数字与临床陈述缺口径，结尾承诺超出证据（第一遍与第三遍发现，重要）**：「12 个瘤种」「2,394 例样本」「13,870 个 lncRNA」「平均 12.0% 与 7.6%」四个数字并列给出，却没有离散度、没有 GENCODE 版本、没有 SNP 芯片平台型号；既然紧接着强调 "lncRNA SCNA profiles were tumor type specific"，瘤种之间的分布范围才是最该给的统计量，而它缺席。临床部分只有一句 "expression and SCNA of FAL1 is associated with clinical outcomes in patients with ovarian cancer"，无风险比、无分组依据、无多因素校正；结尾却写 "These data should aid the development of FAL1 as an informative biomarker for cancer, as well as its clinical application based on siRNA delivery targeting lncRNA FAL1 to treat cancer."，从原位瘤敲低实验直接跳到临床应用，中间五道关（递送、组织特异、免疫激活、剂量、毒性）一道未触及。

**可信度评级与判断**

评级：**低**。判断：**有条件可引用**。如需引用，只能这样写：**"该文为作者就其团队关于 lncRNA FAL1 的研究所写的评论，概述了以下要点：在 2,394 例、12 个瘤种的 SNP 芯片数据中，FAL1 位于 1 号染色体焦点扩增区，在多种肿瘤中高频扩增；敲低 FAL1 可减慢多种癌细胞增殖并伴随衰老表型，与 RAS、MYC 共表达可增强原代上皮细胞的恶性转化，原位卵巢癌模型中敲低可抑制肿瘤生长；机制上 FAL1 与 PRC1 核心亚基 BMI1 结合并提高 BMI1 蛋白稳定性与 ubH2AK119 水平，BMI1 依赖 FAL1 结合于 CDKN1A（p21）等靶基因启动子，从而抑制 p21。该文未指名其所复述的原始论文，无统计方法与任何 P 值或倍数，机制环节缺直接结合、半衰期与催化失活回补实验，FAL1 自身在启动子上的占位未测，故只可引用其作为 FAL1–BMI1–p21 轴的概念性概述，不可引用其中任何具体数值、效应量或'可临床应用的生物标志物'这一判断。"**

理由：作为一篇 "Author's View" 短文，它把一条完整的逻辑讲清楚了：从 SCNA 图谱出发筛选候选、用功能实验确认致癌性、用 RNA pull-down 找到 BMI1、用共同靶基因指向 p21、最后回到临床关联。这个叙事顺序是这类评论应有的样子，读起来比多数同类短文更有骨架。筛选逻辑也交代了两条明确标准（"located in a focal amplicon"、"detectable in more than 50% cancer cell lines"），这在同类评论里并不常见。资助信息披露完整（"One Hundred Person Project of Sun Yat-Sen University (XZ), National Natural Science Foundation 81302262 (XZ), the Basser Research Center for BRCA (LZ), the National Institutes of Health R01CA142776, R01CA190415, P50CA083638 (LZ)" 等），利益声明亦有。扣分集中在四处。第一处是溯源：不指名原始论文，使整篇的可核查性依赖读者自行猜测。第二处是转述强度：评论把原始研究的结论以肯定语气重述，却不给任何数字或图号，"dramatically enhanced"、"significantly enhanced"、"remarkable fold change" 三个程度副词没有任何量化对应。第三处是机制完整性：结合、稳定、占位、催化活性四个环节各自缺一个关键实验，尤其缺催化失活 BMI1 的回补，使"经由 PRC1 酶活"成为未验证的假设。第四处是转化表述：唯一插图是一幅龙与石头的隐喻画（"the dragon twines around the stone"、"the pile of stone"），当它是全文唯一的图时，不确定的机制被画成了确定的结构；而结尾的 "should aid the development" 把细胞与小鼠层面的结果直接写成临床前景。

**无法核实清单**

- 被复述的原始论文的具体出处（正文未指名，文献表只有题目）；
- 12 个瘤种各自的 lncRNA SCNA 比例、范围与离散度；
- SNP 芯片平台型号、2,394 例样本来源与 GENCODE 版本（"13,870" 依赖版本）；
- "more than 25% specimens" 与 "more than 50% cancer cell lines" 两个阈值的设定依据；
- focal amplicon 的判定算法与参数；
- RNA pull-down 的反义/无关 RNA 与 beads 对照；
- BMI1 半衰期测定与催化失活突变体回补；
- p21 启动子上 ubH2AK119 的定量与 FAL1 自身的染色质占位；
- 两个敲低实验差异表达列表的大小、阈值与交集显著性；
- 衰老判据（SA-β-gal、p16、EdU 等）与转化实验的灶数、重复数；
- 卵巢癌队列的样本量、随访时间、风险比与多因素校正；
- 原位瘤模型的动物数、给药方案与终点。

**最关键的三条修改建议**

1. 指名原始论文并逐句标注来源：在首次提到 "our recent study" 时给出完整引用，并在每个关键结论后标注对应的图或表（例如"见原文 Fig. 3"），使读者能区分转述与新增解释。这一步是评论体裁的基本要求，也是本文目前最大的可核查性缺口。
2. 把机制链的四个缺口补上或降级表述：若无法补直接结合、BMI1 半衰期、催化失活 BMI1 回补与 FAL1 自身启动子占位，就应把 "FAL1 stabilizes BMI1" 改为 "FAL1 is required for BMI1 protein abundance"，把 "enhances the activity of PRC1" 改为 "is accompanied by increased ubH2AK119"，并在正文明确 scaffold 模型尚未被区分于"维持蛋白池"模型。
3. 给数字配上口径并收回转化承诺：补 GENCODE 版本、芯片平台、12 个瘤种各自的比例范围，以及卵巢癌生存分析的风险比与校正变量；把结尾改为"FAL1 的高频扩增与表达上调使其成为值得进一步评估的候选标志物，其作为分层标志物的灵敏度与特异度尚待队列验证"，删去"临床应用于 siRNA 递送治疗"这一无数据支撑的表述；同时把唯一插图改为数据图，或至少在图注中声明该图为概念示意、不含定量信息。

DeepSeek
