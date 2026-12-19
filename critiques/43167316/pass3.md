# 通过多组学与异质图学习解析胰腺导管腺癌中髓系细胞驱动的生态位（*npj Precision Oncology*，2026）
证据基础：全文（*npj Precision Oncology*，2026；DOI: 10.1038/s41698-026-01673-x，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 新模型 moGT 没有代码、没有超参数、没有性能数字

本文的核心方法贡献是 moGT——一个异质图 transformer。方法节对它的描述止于：「we constructed a heterogeneous graph model with samples, proteins, and myeloid subsets as nodes」「The heterogeneous graph is defined as:」「The node set V is defined as:」「The edge set E is defined as:」。

四个定义句后面都是空的，公式没有出现在可见文本中。同样缺失的还有网络结构的关键参数：transformer 的层数、注意力头数、隐藏维度、是否使用位置编码、边的权重如何设定、负采样策略。训练参数只给了两个（epochs = 300，learning rate = 0.0005）。结果节对性能的表述是「moGT demonstrated robust predictive accuracy and superior multimodal data integration capabilities across the 278-patient cohort (Figures S5A and S5B)」——「robust」与「superior」都没有对应的数字，也没有与任何基线模型（例如 Cox 回归、随机森林、简单的多组学拼接）比较。

数据可得性一节在可见文本中不存在，代码可得性同样没有。对于一个把「we developed moGT」写在摘要里、并以「framework」自称的工作，这意味着一项核心贡献既无法被复现，也无法被评估。图神经网络类方法的可复现性对超参数极为敏感，缺少上述任何一项，第三方都很难判断 278 例上的结果是否稳健。

### 样本量在图注之间漂移，而漂移恰好落在最关键的对照上

Fig. 1 的图注写「n = 16」「n = 3」「n = 4」，Fig. 2 的图注改写为「n = 15」「n = 2」「n = 4」，Fig. 3 又回到「n = 16」「n = 3」「n = 4」。三张图描述的是同一批细胞、同一份 GSE155698 数据，样本量却在 16 与 15、3 与 2 之间来回。

图注的信息量本身也不均衡。Fig. 1 的五个面板写得相当细（每个面板上了什么、气泡大小代表什么、四分位如何定义），而 Fig. 7 的十一个面板每个只有一句话，例如「F The GSVA scores of inflammatory response pathway, interferon signature in cancer, cytokine signaling in immune system and TNF signaling up in all spots」——「in all spots」是什么意思（所有 spot 的分布？合并计算？），读者无从判断。Fig. 4 的图注则完全不提每组的样本量，而该图包含多个亚群的比例比较。

缺少统一的报告模板，会让本来可以自证的图变成需要读者猜的图。对一篇有 7 张主图、十余张补充图的论文，这一点在阅读成本上被放大。

### 术语与表述在多处不统一，且有把推断写成事实的措辞

上标与加号混用：摘要用「GBP5⁺」「THBS1⁺」，正文用「GBP5+」「THBS1+」，同一段落内也会切换。亚群命名同样不统一：「LILRA4+ pDC」在生态系统一节出现，而 Fig. 1 的 DC 分类只写了「plasmacytoid DCs (pDCs) and conventional DCs (cDCs)」，LILRA4 这个标志物在单细胞注释一节从未出现，读者无法把它与前文的 pDC 对应起来。

「patient-matched」的用法也不准确：摘要写「45,705 high-quality myeloid cells from patient-matched tumor and blood samples, with normal blood and tissues as controls」，而癌旁组织（n = 3）与健康供者血（n = 4）都不是 patient-matched。这句话会让读者以为四类样本来自同一批人。

最需要修正的是动词层级。摘要用「presumably mediated by STAT3」「putatively orchestrating immunosuppression」，这两处有保留；但正文与讨论迅速滑向确定语气：「GBP5⁺ neutrophils orchestrate a pro-inflammatory circuit」「THBS1+ monocytes as orchestrators of immunosuppression」「may drive the rapid disease progression」变成「driving mechanisms within their respective myeloid-based ecosystems」。同一篇文稿里，摘要的「presumably」与讨论的「driving」指向同一件事，读者会以后者为准。

### 单细胞流程的关键参数缺失，Harmony 的批次变量没有交代

方法节写：「Principal component analyses were performed using RunPCA function, and then the Harmony algorithm was used to remove batch effects. In the process of nearest neighbor calculation and clustering of data, the first 20 PCs were selected, and the resolution parameter was set to 0.8」。

Harmony 必须指定一个批次变量。本文的样本跨越肿瘤、配对血、癌旁、健康血四类，批次可以按病人、按样本类型、按测序 run 定义，三种选择会得到完全不同的整合结果：按样本类型校正会把「肿瘤 vs 血」的生物学差异一并抹掉，而本文的全部核心结论恰恰建立在跨样本类型的比较上。文中没有说明用了哪一种。

其余缺失的参数包括：SCTransform 是否回归线粒体比例、3000 个高变基因是如何选的（按样本还是全局）、DoubletFinder 的预期双细胞率、GMM 的聚类数是否只由 BIC 决定（BIC 在 278 例上通常偏保守）、scTour 与 Monocle3 的根节点设定是否独立。这些在单细胞论文里都属于应当交代的最低限度。

### 可见正文没有文内引用标记，参考文献表无法与论断对应

通读可见文本，正文中没有出现方括号编号、上标数字或「(Author, Year)」形式的引用标记；文末的参考文献表以题名列表的形式存在（「Cancer statistics, 2025」「Pancreatic cancer」「Tumor microenvironment in pancreatic cancer pathogenesis and therapeutic resistance」等）。

这意味着所有外部事实性陈述都无法定位：包括「5-year overall survival rate stagnating below 12%」「approximately 80% to 85% of patients present with locally advanced or metastatic disease」「multiple clinical trials evaluating CSF-1/1 R inhibition ... have failed to meet efficacy endpoints」「the NCIC CTG PA.3 trial」。其中「CSF-1/1 R」这一写法本身也是错的（应为 CSF-1/CSF-1R）。这可能是 HTML 转换丢失了引用链接，但读者拿到的是这份文本，因此实际后果是一样的：无法核查。

### 空间分析与统计的报告层级不足

Fig. 7 的图注写「I The GSVA scores of EMT epithelial in different GBP5+ neutrophils proportion groups in tumor tissues (student's t test)」，这是全文少数明确写出检验方法的地方，值得肯定。但同一张图的其余十个面板都没有写检验方法，也没有写 spot 数、切片数、以及是否做了空间自相关校正。

「Analysis of spatial proportion difference」一节写「The significance was evaluated by Student's t test. The proportion of the subgroup in different tissues was considered significantly different when the p value was less than 0.05」。这里有两个问题：其一，spot 不是独立样本，同一张切片上相邻 spot 的表达高度相关，直接做 t 检验会低估方差；其二，把「不同组织区域」（Cancer 1、Cancer 2、Non-cancer 1、Non-cancer 2）当作分组变量时，每个区域内的 spot 数量差异极大，组间方差不齐，t 检验的前提并不满足。

## 版本与同行评审状态

本文所据为 *npj Precision Oncology* 2026 年在线发表版本（DOI: 10.1038/s41698-026-01673-x），文本包含摘要、Introduction、Results（含七个小节）、Discussion、Methods（含十二个小节）、Supplementary information 与 Publisher's note，但可见文本中没有 Data availability、Code availability、Ethics 与 Author contributions 各节，也未标注收稿、接收或修回日期。该刊采用匿名同行评审，正文不公开审稿意见，故无法判断上述生存标签循环与配体—受体错误是否在评审中被提出。全文未提及预印本、勘误或版本更新。文本中保留了「CSF-1/1 R」「interferon-alpha (IFN-α)」这类不规范写法，说明这份 HTML 未经过逐句校对，出版版本是否一致无法核实。因此本批判的结论仅针对这一份文本。

### 无法核实（需补充材料）

moGT 的图结构定义、transformer 超参数、基线比较与性能数值；Data availability 与 Code availability 声明；Harmony 的批次变量；SCTransform 的回归变量与高变基因选择方式；DoubletFinder 参数；GMM 的 k 值选择；环境 RNA 校正；n = 16/3 与 15/2 的差异原因；Fig. 7 的 spot 数与切片数；空间分析的方差校正；生存分析的 HR 与多变量模型；参考文献与正文的对应关系。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
