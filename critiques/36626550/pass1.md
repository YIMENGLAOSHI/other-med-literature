# ATOH8 结合 SMAD3 诱导细胞衰老并阻止 Ras 驱动的恶性转化（*Proceedings of the National Academy of Sciences of the United States of America*，2023）
证据基础：全文（*Proceedings of the National Academy of Sciences of the United States of America*，2023；DOI: 10.1073/pnas.2208927120，PMC 正文 HTML）

## 第一遍：研究方法与统计

### p21 与 p27 一次也没有测，而"非依赖 p53/p16/p15"的结论需要完整的排除

引言自己给出了 TGF-β 诱导衰老的经典效应分子清单：「The cytostatic effects during TGF-β–induced cellular senescence are largely mediated by cell cycle regulators, such as induction of p15, p21, and p27 or suppression of c-myc and hTERT」。但结果部分只检验了三个分子：p53、p16、p15——「not only was the expression of cellular senescence hallmarks p53 and p16, or of a crucial cytostatic effector p15, not altered but also activities of the p53 and p16/Rb pathways remained unchanged」，随后「silencing p53, p16, or p15 failed to resist RIS」。p21 与 p27 从头到尾没有出现：既没有 western 条带，也没有 qPCR，更没有敲低实验。这不是可有可无的补充——p21 是 SMAD3 最经典的直接靶基因之一，也是 OIS 的核心执行者；若 Ras 或 TGF-β1 在本文的模型中诱导了 p21，那么"SMAD3–ATOH8 复合物通过抑制 CCNE2/CDK1 造成衰老"就不是唯一通路，ATOH8 敲低后衰老的解除也可能部分经由 p21 的变化。要主张"独立于 p53/p16/p15"，必须把这三种以外的候选通路逐一排除或至少测量；本文只排除了三个，而把清单上另外两个（p21、p27）留在了空白处。

### ChIP-seq 的 peak calling 阈值是"优化"出来的

「ATOH8 Specifically Binds SMAD3 to Form a Transcriptional Complex」一节写：「based on ChIP-seq data of SMAD3 and ATOH8 using optimized parameter for peak calling with P value of 0.0065, SMAD3 and ATOH8 co-occupied 1,104 target genes, and the proportions of their distribution within genomic regions were highly identical」。这里有两个问题。"optimized parameter"不是 ChIP-seq 分析的规范表述：peak calling 的阈值应当在看到重叠结果之前按数据质量与假阳性率设定（或用 IDR 框架），而不是在若干阈值中挑出一个使重叠最大的值。P=0.0065 这个非整数值本身就提示它来自一轮调参。以调参后的阈值报告"1,104 个共占据基因"，等于把"我们优化到能看见重叠"写成了"存在重叠"。此外，SMAD3 与 ATOH8 的 ChIP-seq 是在 A549 细胞中过表达 FLAG-ATOH8 后做的（图注写「ChIP-seq analysis in A549 cells overexpressing FLAG-ATOH8」），而功能实验主要在 BEAS-2B 与 NLE 细胞中完成；跨细胞系的结合图谱与功能读数不能直接对应。

### 小鼠生存曲线每组 5 只，且没有报告检验方法

Figure 5B 的图注是「Kaplan–Meier analysis of tumor-free survival of indicated mice (n = 5 each group) according to the micro-CT imaging and H&E staining」，Figure 5H 同样是 n=5。正文据此写「The median time for LAD formation in KrasLSL-G12D mice was 20 wk, as compared with the time period of only 14 wk in Atoh8fl/fl;KrasLSL-G12D mice」。每组 5 只动物估计中位生存时间，其置信区间极宽（用 Kaplan–Meier 的 Greenwood 公式可以算到十几周的跨度），而正文把 20 周与 14 周当作两个确定的数字并列，没有给置信区间。更要紧的是，"Statistics"一节的图注写「Two-tailed Student's t test was used for statistical analysis in C, D, E, I, J, and K」，即 B 与 H 两条生存曲线都没有说明用了什么检验——log-rank、Wilcoxon 还是未做检验。对一篇以"ATOH8 缺失加速 Ras 驱动肺肿瘤发生"为核心结论之一的研究，支撑该结论的生存比较缺少检验方法与置信区间。

### 自定义的"肿瘤负荷评分"把两个不同量纲的量直接相加

方法没有给出 TBS 的出处，只在 Figure 5 的图注里写「Tumor Burden Score2 (TBS) = (maximum tumor diameter)2+ (number of tumors)2」。这个指标把以毫米计的最大径与以个计数的肿瘤数各自平方后相加，两项量纲不同，相加的结果没有物理意义；平方的处理虽然能放大差异，但也使一只带有 1 个 8 mm 肿瘤的小鼠与一只带有 64 个 1 mm 肿瘤的小鼠得到相同的分数。该指标既没有在文献中出现过，也没有做与总肿瘤体积或微 CT 三维重建体积的相关性验证。文中用 TBS 比较了三组（Figure 5C、5I），并把差异直接写成"肿瘤负荷"的差异，读者无法判断这个差异在生物学上对应什么。

### 体外 TGF-β1 的浓度是超生理的，且 ELISAs 的测量对象没有交代

正文写「continuous stimulation for 5 d with high concentration (20 or 50 ng/mL) of recombinant TGF-β1 proteins, which are much higher than the physiological concentration of TGF-β1 … notably, low-dose recombinant TGF-β1 (2.5, 5, or 10 ng/mL) failed to induce senescent phenotype」。作者诚实地点出了超生理这一点，但这句自陈同时削弱了模型的生理相关性：如果 2.5–10 ng/mL 不能诱导衰老，那么"TGF-β1 诱导衰老"这一命题只在远高于体内浓度的条件下成立，而作者对此的解释是「high-level TGF-β1 might compensate for the effects of many other cytokines」——这是一个推测，没有实验。与之相关的是 Figure 1F：用 ELISA 测培养上清中的 TGF-β1 浓度。TGF-β1 在体内与体外都以潜伏复合物形式分泌，需要酸化或酶解才能被常规 ELISA 识别；方法在正文中只有一句"ELISA analysis of TGF-β1 concentration in culture medium"，是否做了潜伏型活化、抗体克隆号与检测下限均未说明。若未活化，测到的是"活性 TGF-β1"，其数值与 20–50 ng/mL 的刺激浓度不在同一尺度上，两者的比较就没有依据。

### 细胞系的 p53 状态靠一句"可能"带过，而它是本文论证的关键变量

细胞来源一节写 A549「harboring wild-type TP53 and Rb genes but with low-level p53 expression probably due to methylation of TP53 gene and high-level MDM4」，写 PC9「with gain-of-function mutant p53」。A549 的 p53 表达为何低，作者用"probably due to methylation"作结，既没有引用本文的甲基化数据，也没有给出 p53 蛋白的 western 或 p53 报告基因活性。这个问题之所以要紧，是因为全文的核心主张是"TGF-β1/SMAD3 诱导的衰老不依赖 p53、p16 与 p15"。若 A549 的 p53 通路其实仍部分活跃（低表达不等于无功能），那么在这株细胞里敲低 ATOH8 得到的结果就不能用来论证"p53 无关"；反之，若 PC9 的 p53 是获得性功能突变体，它本身就可能通过转录调控影响细胞周期基因，从而掩盖 SMAD3–ATOH8 的作用。四种细胞系（BEAS-2B、A549、PC9、H1299）各自的 p53/Rb 状态构成了一张背景图，而这张图在文中只有半句描述、没有任何验证数据。

### 无法核实（需补充材料）

p21 与 p27 的表达与功能实验（未做）；ChIP-seq 的抗体、重复数、IDR 分析与阈值设定的先后顺序；RNA-seq 的差异基因阈值（|log2FC| 与 FDR）；生存曲线的检验方法、置信区间与删失规则；TBS 的出处与验证；TGF-β1 ELISA 的样品活化方式、抗体与检测下限；小鼠 Ad-Cre 滴度、肺部感染效率与肿瘤计数方法；SIS3 的给药频率、疗程与毒性监测；异种移植的细胞接种数量、基质胶使用与成瘤潜伏期。以上正文与图注均未提供（大量细节置于 SI Appendix，正文不可见），本批判无法核实。

DeepSeek
