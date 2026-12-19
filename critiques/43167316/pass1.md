# 通过多组学与异质图学习解析胰腺导管腺癌中髓系细胞驱动的生态位（*npj Precision Oncology*，2026）
证据基础：全文（*npj Precision Oncology*，2026；DOI: 10.1038/s41698-026-01673-x，PMC 正文 HTML）

## 第一遍：研究方法与统计

### moGT 用生存标签训练，再用它的 embedding 聚类得出亚型，最后比较亚型间的生存

「Construction and training of the moGT model」一节的原文是：「The objective of the model is to predict the survival categories of patients. Specifically, patients are classified into high- and low-survival groups based on the median survival time」。随后「Identification of molecular subtypes of PDAC」写：「Using the trained model, we obtained embeddings for samples ... we reduced the dimensionality of sample embeddings using UMAP and performed unsupervised clustering with a Gaussian mixture model」。

到这一步，问题已经很清楚：embedding 是在「高生存 vs 低生存」这一标签上优化出来的，它必然把生存信息编码进样本向量；对这个向量做聚类，得到的簇自然会按生存分开。而结果节把这件事表述为发现——「Patients with Subtypes 1 or 3 showed prolonged survival. Conversely, Subtypes 2 and 4 were associated with significant disease progression, higher Stage IV prevalence, and rapid mortality (median survival < 24 months)」，并把「Subtype 2 presented a clinical paradox: despite its transcriptional similarity to the generally favorable 'classical' phenotype ... it exhibited unexpectedly poor clinical outcomes」当成核心卖点。

「反常」是从哪里来的？如果聚类是在生存优化的嵌入上做的，那么 Subtype 2 的低生存不是「反常」，而是训练标签的忠实回放；它之所以看起来反常，只是因为它与 Moffitt 分型的 classical 标签不一致，而后者从未进入模型训练。要证明亚型划分有独立价值，必须做到至少一项：用不含生存信息的嵌入（例如仅用转录组与蛋白组重建图，不加生存监督）聚类，再在留出数据上检验生存差异；或在完全独立的队列中复现这四个亚型并观察生存。两者都没有。

### 用生存标签训练后再用同一批 278 例做十折交叉验证并宣称「robust predictive accuracy」

同一节写：「we conducted model training and evaluation using ten-fold cross-validation on bulk RNA-seq, proteomic, and subset proportion data from 278 PDAC samples (epochs = 300, learning rate = 0.0005). Ultimately, we selected the best-performing model as our final model」。结果节的表述是「moGT demonstrated robust predictive accuracy and superior multimodal data integration capabilities across the 278-patient cohort (Figures S5A and S5B)」。

这里有三个问题叠在一起。第一，交叉验证在 278 例上做，但没有任何外部验证集——所有下游分析（聚类、亚型富集、药敏）都在这同一批 278 例上完成，模型的泛化能力从未被检验。第二，「selected the best-performing model」意味着在十折结果上做了模型挑选，这一挑选本身会高估报告的性能，而文中既没有给出性能数值（准确率、AUC、C-index 一个都没有），也没有给出交叉验证的方差。第三，全文的生存结论没有一处报告风险比、置信区间或多变量校正，只有 Kaplan-Meier 曲线与「median survival < 24 months」这类描述性数字。

### 只用髓系参考做 bulk 去卷积，比例会被系统性放大

「The abundance of myeloid cells in PDAC patients was estimated from bulk RNA-seq using BayesPrism」一节写：「BayesPrism, leveraging scRNA-seq data as prior information, is capable of inferring cell proportion information in bulk RNA-seq samples through deconvolution. Consequently, referencing the scRNA-seq data of myeloid cells, we proceeded to estimate the proportions of myeloid subsets in these 278 PDAC samples」。

去卷积的参考矩阵必须覆盖样本中所有主要细胞类型，否则未被建模的部分（恶性上皮、成纤维细胞、T/B 细胞、内皮）会被强行分配到已建模的髓系亚群上，导致髓系比例整体虚高。本文明确只用了「the scRNA-seq data of myeloid cells」作为参考，既没有说明是否加入了上皮与基质细胞群，也没有报告去卷积的残差或拟合优度。而后续所有「髓系生态系统」的构建、亚型富集分析、以及与药敏的相关，全部建立在这样得到的比例之上。比例一旦系统性偏移，生态系统的划分与富集结论都会跟着偏移，且这种偏移不会被任何一页补充图纠正。

### 药敏 IC50 与生态系统丰度同源于同一个表达矩阵，二者的相关不是独立证据

「Pharmacogenomic modeling reveals subtype-specific therapeutic vulnerabilities」一节的做法是：用 oncoPredict 在 GDSC-V2 上训练药物反应模型，再把这个模型套到 PDAC 患者的表达谱上推算 IC50；然后计算生态系统丰度与 IC50 的相关（Fig. 6F），结论是「a significant negative correlation between EC3 abundance and the IC50 values of proliferation-inhibiting drugs (indicating higher sensitivity)」。

问题在于，EC 丰度来自对同一份 bulk 表达谱的去卷积，IC50 来自对同一份 bulk 表达谱的回归预测。两者都是同一输入的不同函数，它们之间的相关既可能反映真实的生物学联系，也可能只是共享输入造成的伪相关——尤其是当某个亚群的标志基因本身也参与增殖程序时。要把它变成独立证据，需要的是体外药敏（患者来源类器官或细胞系与髓系共培养）或在有真实用药与疗效记录的队列中检验预测，而不是在同一个矩阵里做两次变换再求相关。

### 图 1 与图 2 的样本量在同一次分析里从 16/3 变成了 15/2

Fig. 1 的图注反复写「PDAC tumor tissues (n = 16), matched patient PBMCs (n = 16), adjacent/normal tissues (n = 3), and healthy PBMCs (n = 4)」。而 Fig. 2 的图注写「PDAC tissues (n = 15), matched patient PBMCs (n = 15), adjacent/normal tissues (n = 2), and healthy PBMCs (n = 4)」。

同一批细胞、同一份数据，在相邻两张图里少了 1 例肿瘤、1 例配对血、1 例癌旁。文中没有一句解释，读者无法判断这是剔除了某个样本质控不合格，还是 Nature 子刊常见的图注笔误。这个差别看似很小，但 Fig. 2C 的核心结论正是「GBP5+、IFIT1+、PI3+ 亚群在肿瘤组织中显著富集，而在癌旁组织中几乎缺如」——当癌旁的样本量只有 2 时，「几乎缺如」这一观察的统计基础相当薄弱，任何一个个体的取材差异都足以改变结论。

### 中性粒细胞在 10x 数据里「最丰富」，但没有任何环境 RNA 校正

结果开头即写：「Neutrophils, constituting the most abundant myeloid population, exhibited substantial transcriptional heterogeneity, resolving into six distinct functional subsets」。

这个描述与 10x Genomics 3′ 数据的常规表现相反：中性粒细胞 RNA 含量低、RNase 活性高，在标准液滴法建库中通常只占很小比例，甚至完全丢失。GSE155698 的具体建库方式文中没有交代。更关键的是，方法节的质控只写了基因数、UMI 数、线粒体比例与 DoubletFinder，没有提到任何环境 RNA（ambient/soup）校正——而中性粒细胞来源的转录本（S100A8、S100A9、IFIT1、GBP 家族）恰恰是 PDAC 单细胞数据中最常见的环境污染成分。

这一点直接关系到两个核心亚群的可信度。GBP5+ 与 IFIT1+ 的定义依赖干扰素刺激基因的高表达，而这类基因在环境 RNA 中富集；若未做 SoupX 或 CellBender 一类的校正，「GBP5+ 中性粒细胞在肿瘤中显著富集」可能部分来自肿瘤样本更高的细胞破裂率与更浓的环境 RNA。文中没有提供校正前后的对比，也没有用蛋白水平（流式或免疫组化）验证这两个亚群的存在。

### 「终末分化」与「增殖前体」两种描述在同一批细胞上并存

方法节写：「For neutrophils—given their mature and terminally differentiated nature—we applied scTour, a deep learning–based tool capable of automatically inferring the developmental starting point」。

结果节写：「This differentiation status was substantiated by the highest proliferation scores and the lowest expression of the maturation marker CXCR2 (Figs. 2H and S1D), positioning the MMP9+ subset as an early-differentiated state preceding the emergence of other functional populations」。

一方面作者承认中性粒细胞是终末分化的，另一方面又把肿瘤内一群中性粒细胞描述为具有最高增殖分数、成熟度最低的前体。这两句话在生物学上可以并存（肿瘤内存在未成熟中性粒细胞），但作者没有处理它们的张力：若 MMP9+ 是增殖前体，它应当出现在骨髓或外周血，而结果恰恰说它「predominantly found in adjacent/normal tissues」。轨迹分析的起点被放在癌旁组织，终点落在肿瘤内的 GBP5+/IFIT1+，这条轨迹究竟反映细胞状态的连续转变，还是反映不同解剖部位之间细胞组成的差异，单靠拟时序无法区分。

### 统计方法只有两种，而全文的比较数量远大于此

「Statistical analysis」一节只有三句话：卡方检验用于组织富集，Student's t 检验用于两组比较，Kruskal-Wallis 用于多组比较，显著性阈值统一为 0.05。

以此对照全文：六个中性粒细胞亚群、三种单核细胞亚群、三种巨噬细胞亚群、两种 DC、15 个亚群的两两比较、四个亚型、四个生态系统、十余种药物的 IC50 相关、上千个 spot 的比较——没有任何多重比较校正，没有混合效应模型处理「同一病人多个样本」的依赖性，也没有生存分析的风险比与多变量模型。以 Fig. 7I 为例，spot 层面的 t 检验把同一张切片上的数百个 spot 当作独立观测，而空间转录组的 spot 之间存在强空间自相关，这种检验的自由度是虚高的。

### 无法核实（需补充材料）

moGT 的性能数值（准确率、AUC、C-index）与十折交叉验证的方差；不含生存监督的嵌入聚类结果；外部验证队列；BayesPrism 的参考矩阵是否包含上皮与基质细胞；去卷积残差与拟合优度；环境 RNA 校正前后的亚群比例；中性粒细胞在原始数据中的占比；n = 16/3 与 15/2 的差异原因；Fig. 7 所用切片是否仅一例；生存分析的 HR 与多变量模型；药物预测的验证数据。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
