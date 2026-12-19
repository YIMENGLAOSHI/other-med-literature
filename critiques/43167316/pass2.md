# 通过多组学与异质图学习解析胰腺导管腺癌中髓系细胞驱动的生态位（*npj Precision Oncology*，2026）
证据基础：全文（*npj Precision Oncology*，2026；DOI: 10.1038/s41698-026-01673-x，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 「空间验证」只有一张切片，而它承担了确认整篇生态系统模型的职责

结果标题写「Spatial architecture recapitulates myeloid ecosystems」，正文写「we analyzed a previously published spatial transcriptomics dataset of a PDAC tissue section」「PDAC-A sample with clear pathological annotations was selected for subsequent analysis」「This spatial validation confirms the existence of our ECs, demonstrating that macro-scale malignant traits are underpinned by micro-scale, spatially organized myeloid ecosystems」。

一篇以「生态系统」为核心概念的论文，最终的空间验证只用了 GSE111672 中的一张切片、一位患者。这在方法上意味着：所有关于「GBP5+ 与 IL8+ 中性粒细胞共定位」「THBS1+ 与 FCGR3A+ 单核细胞共定位」的结论，其证据强度等同于一次个案观察。没有第二张切片、没有第二位患者、没有不同分期或不同治疗状态的样本，因此无法判断这些共定位模式是 PDAC 的普遍特征，还是这一块组织的局部排列。

同一节还有一处更根本的问题：空间数据与单细胞数据来自不同患者、不同平台，SPOTlight 的去卷积只能在「参考细胞类型齐全」的前提下可靠工作。方法节写「SPOTlight can be used to integrate mismatched single-cell sequencing data and spatial transcriptome data with high accuracy」，这是该工具设计时的预期，不是本文的验证结果。文中既没有报告每个 spot 的去卷积残差，也没有给出各细胞类型的丰度分布是否合理（例如上皮细胞在恶性区域是否占主导），因此「spot 里有多少 THBS1+ 单核细胞」这个数字的可信度无法评估。

### 配体—受体推断被写成机制，其中一处配体与受体根本不配对

「THBS1+ monocytes as orchestrators of immunosuppression」一节写：「we identified a specialized axis wherein THBS1+ monocytes engage mast cells, potentially involving an IL1B-ADRB2 signaling link. Given that the stimulation of the β2-adrenergic receptor (encoded by ADRB2) is known to suppress mast cell degranulation ... this suggests that THBS1+ monocytes actively constrain mast cell effector functions」。

IL1B 编码的是白细胞介素 1β，ADRB2 编码的是 β2 肾上腺素能受体，后者的天然配体是儿茶酚胺（肾上腺素、去甲肾上腺素）。IL-1β 不结合 ADRB2，两者不构成配体—受体对。因此「IL1B-ADRB2 signaling link」这个说法在分子层面不成立，最多只能理解为「表达 IL1B 的细胞与表达 ADRB2 的细胞在空间上邻近」。把它写成一条信号轴，并据此推出「单核细胞主动抑制肥大细胞脱颗粒」，是把一个共现关系当成了通路。

同类问题在正文里反复出现：「NicheNet analysis inferred a paracrine loop where IL-1β ligands derived from IFIT1+ subsets drive the expression of downstream inflammatory mediators ... in GBP5+ neutrophils」「NicheNet-based analysis predicted that IL1B, TNF, and TGFβ, primarily secreted by FCGR3A+ subsets, act as upstream regulators of the THBS1+ transcriptional signature」。NicheNet 的输出是「候选配体—靶基因」的排序，它整合了先验网络与共表达，既不能证明配体真的被分泌，也不能证明靶细胞真的响应。用「drive」「act as upstream regulators」这样的动词，把这些排序结果表述为已确立的调控关系，是本文在因果表述上最系统性的越界。

### 免疫抑制这一核心功能没有一项免疫功能实验

摘要写「THBS1+ monocytes putatively orchestrating immunosuppression」，讨论写「forge a protective niche that blunts T-cell infiltration and enhances regulatory T-cell (Treg) stability」。

支撑这一论断的证据全部是转录层面的：THBS1+ 单核细胞高表达 CCR2、VEGFA、S100A12、AREG；富集到 IL-17、TNF、NF-κB、NOD 样受体通路；与 FCGR3A+ 单核细胞比例正相关；在肿瘤中富集。没有一项是功能测量——没有 T 细胞增殖抑制实验、没有共培养、没有 Treg 诱导实验、没有耗竭实验、没有小鼠模型。「blunts T-cell infiltration」这一点尤其需要组织学证据（CD8 免疫组化与 THBS1 表达的对应），而本文连一张免疫荧光共染都没有。

在一个以「精准肿瘤学」为定位的期刊上，「orchestrating immunosuppression」是一个会被药物开发者直接采信的表述。作者的局限性段落确实写了「remain hypotheses requiring functional validation」，但这层限定出现在讨论末尾，而摘要开头的动词已经是确定语气。

### 药敏推荐的四条结论都没有临床或实验验证

「Pharmacogenomic modeling」一节为四个亚型各自推荐了药物：亚型 1 对 Dactinomycin、Camptothecin、Epirubicin 敏感；亚型 2 对 NAMPT 抑制剂 Daporinad 敏感；亚型 3 对 Bortezomib 与 Dactolisib 敏感；亚型 4 对 mTOR 抑制剂、激酶拮抗剂与微管靶向药物敏感。

这些推荐的生成路径是：GDSC 细胞系药物筛选数据 → oncoPredict 训练 → 套用到肿瘤表达谱 → 得到 IC50 → 与亚型或 EC 丰度求相关。这条路径上有两个已知的失效点：其一，GDSC 的细胞系是二维培养的纯肿瘤细胞，没有免疫与基质成分，而本文的亚型恰恰是由髓系生态定义的，两者的生物学空间并不重合；其二，oncoPredict 输出的 IC50 是相对排序，不是绝对敏感性，用它做「推荐」需要校准到临床可达到的血药浓度。文中没有做这一步，也没有引用任何临床试验数据支持「亚型 2 用 Daporinad」或「亚型 4 用多西他赛」。讨论里提到的 NCIC CTG PA.3 是厄洛替尼联合吉西他滨的试验，与「EGFR 抑制剂联合抗微管药物」不是同一个方案，把它作为「临床情境化」的依据，中间隔着一次未做的试验。

### 「超越传统分型」的证据只在第四型成立

结果写：「Subtypes 1, 2, and 3 were markedly enriched for samples exhibiting the 'classical' features as defined by Moffitt et al. In stark contrast, Subtype 4 was dominated by signatures previously classified as the aggressive 'quasi-mesenchymal/basal-like' subtype」。

也就是说，四个亚型里有三个在 Moffitt 分型下都属 classical。一个把 75 % 的样本归入同一个既有类别的划分，很难称为「超越了传统分类」。作者的解释是「moGT-defined subtypes transcend conventional classification schemas by integrating TME-modulated prognostic determinants」，但这个「超越」的实际内容只有一条：在 classical 内部区分出了预后更差的 Subtype 2。而如第一遍所述，这一区分很可能是生存监督训练的产物。真正独立于既有分型的信息，需要一个不含生存标签的模型来证明。

### 生态系统是相关性的聚类，不是功能单元

「Distinct myeloid ecosystems drive subtype-specific inflammation and immune evasion」一节的方法写：「we analyzed the correlations among different myeloid subsets using the proportion data of myeloid subsets from PDAC patients and performed hierarchical clustering to identify TME ECs with distinct association patterns」。

四个生态系统（EC1 富集 GBP5+/MMP9+/IL8+ 中性粒细胞；EC2 为 LILRA4+ pDC 与 SLC25A37+ 中性粒细胞；EC3 为 THBS1+ 与 FCGR3A+ 单核细胞；EC4 为 C1QB+ 与 CCL4+ 巨噬细胞）本质上是对共丰度模式的聚类。共丰度可以来自四种完全不同的原因：共同的招募信号、共同的来源、相互转化、或者仅仅是因为某类细胞多的时候其他类被稀释（组成性负相关）。文中把它们称为「ecosystem」，并赋予「drive」的功能含义，但没有任何一项实验能区分这四种解释。至少在方法上，应当报告组成性相关的方向与强度，并说明为何把共丰度解释为功能协同而非数学约束。

### 无法核实（需补充材料）

第二张空间切片或第二位患者的复现；SPOTlight 的残差与细胞类型丰度分布；T 细胞共培养或耗竭实验；CD8/THBS1 共染；亚型 2 与 4 在小鼠模型中的药敏；oncoPredict 的校准与临床浓度对照；不含生存监督的聚类结果；四个 EC 的组成性相关方向。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
