# 致癌长链非编码 RNA FAL1 在人类癌症中的作用（*Molecular & cellular oncology*，2015）
证据基础：全文（*Molecular & cellular oncology*，2015；DOI: 10.4161/23723556.2014.977154，PMC 正文 HTML）

## 第三遍：溯源、图谱与报告规范

### 全文没有指名它所复述的那篇原始论文

这篇文章的每一句实质内容都来自作者的"recent study"，但正文没有任何一处给出该研究的作者、期刊或编号："In our recent study, to characterize the landscape of lncRNA gene SCNAs across cancers..."。`## References` 一节共 10 条，全部只有题目，其中第 9 条正是 "A Functional Genomic Approach Identifies FAL1 as an Oncogenic Long Noncoding RNA That Associates with BMI1 and Represses p21 Expression in Cancer"——从标题看就是那篇原始论文，但读者要靠自己推断，正文没有建立"这句话对应这条文献"的映射。评论体裁的核心是"围绕一篇论文展开"，若不指名，读者无法区分哪些结果是原始论文的、哪些是本文作者在评论中提出的解释。这一点在本文尤其要紧：评论里出现了若干原始论文摘要中未必有的概括，例如"FAL1 dramatically enhanced the efficiency of malignant transformation"与"inhibited orthotopic tumor growth in a mouse ovarian cancer model"，读者需要知道这些是原始数据还是本文的转述。

### 唯一的图是一幅隐喻画，不承载任何数据

Fig. 1 的图注是一段完整的寓言："This schematic depicts the oncogenic lncRNA FAL1... (the dragon), which regulates gene transcription and promotes tumorigenesis. FAL1 stabilizes BMI1... (the stone) by associating with it (the dragon twines around the stone) and subsequently enhances the activity of PRC1 (polycomb repressive complex 1; the pile of stone). Constant information flow from DNA to mRNA (the water stream) is essential for normal cell growth. Inhibition of transcription (blockade of water) of tumor suppressor genes, such as p21... leads to cell transformation (growth of the cactus-like eremophytes instead of normal plants). Artwork by Lili Guo."。作为一篇评论的示意图，绘画本身无可指摘，甚至比常见的箭头流程图更容易记住。但它同时承担了两个不该由它承担的功能：它是全文唯一的图，也是全文唯一的"机制总览"。当唯一的图是隐喻时，读者拿不到任何可以核对的定量关系——没有 fold change，没有 ChIP 信号，没有生存曲线。更微妙的是，这幅画把"稳定 BMI1"画成一个已经确立的动作（龙缠住石头），而按前两遍的分析，这一步恰恰是全文证据最薄的一环。图会把不确定的东西画成确定的。

### 平台、版本与统计方法一个字都没交代

方法层面的关键信息全部缺失。其一，拷贝数检测用的是 "single nucleotide polymorphism (SNP) microarray data"，但未给平台型号；SNP 芯片的探针主要覆盖编码区与常见变异位点，对 lncRNA 基因座的覆盖密度差异很大，用这类数据推断 13,870 个 lncRNA 的拷贝数，其灵敏度本身就是结论的一部分。其二，"13,870 lncRNAs, whose genomic location were retrieved from the GENCODE Consortium"——GENCODE 每年多个版本，lncRNA 数目逐版变化，不给版本号，13,870 这个数字无法复现。其三，全篇没有统计方法一节，也没有任何 P 值、倍数或校正方式；对于一个以"高频扩增"和"表达改变"为骨架的论证，缺统计说明意味着"高频"与"改变"都由读者自行理解。其四，2,394 例样本与 12 个瘤种的来源（TCGA？GEO 合并？）没有交代。

### 结尾的转化承诺远超文中证据

结尾处写 "These data should aid the development of FAL1 as an informative biomarker for cancer, as well as its clinical application based on siRNA delivery targeting lncRNA FAL1 to treat cancer."。文中的临床证据只有一句"expression and SCNA of FAL1 is associated with clinical outcomes in patients with ovarian cancer"，既无风险比也无分组依据；siRNA 递送的证据只有"FAL1 downregulation by siRNA delivery inhibited orthotopic tumor growth"。从"在原位瘤模型中敲低可抑制生长"到"基于 siRNA 递送的临床应用"，中间隔着递送效率、组织特异性、免疫激活、剂量与毒性五道关，文中一道都没有触及。评论可以展望，但 "should aid the development" 这一句式把展望写成了预期成果，而 FAL1 作为生物标志物所需的灵敏度、特异度、截断值在文中一个都没有。

### 致谢里的"篇幅所限"与十条文献不成比例

`## Acknowledgments` 写 "We apologize to scientists whose work was not discussed here due to space constraints."。这句话在综述里常见，但本文只有 10 条参考文献、正文不足一万字符，"篇幅所限"并不是真实的约束；更重要的是，文中没有给出任何纳入或排除的标准（例如只讨论与 PRC1 相关的 lncRNA、只讨论有拷贝数证据的 lncRNA）。一句泛泛的致歉替代了边界说明，读者无法知道这篇评论覆盖了这个课题的多少。资助信息倒是完整的，逐项列出了 "One Hundred Person Project of Sun Yat-Sen University (XZ), National Natural Science Foundation 81302262 (XZ), the Basser Research Center for BRCA (LZ), the National Institutes of Health R01CA142776, R01CA190415, P50CA083638 (LZ), the Ovarian Cancer Research Fund (LZ and XH), the Breast Cancer Alliance (LZ), Department of Defense (LZ), and the Marsha Rivkin Center for Ovarian Cancer Research (LZ)"；利益声明为 "No potential conflicts of interest was disclosed."（主谓不一致，was 应为 were）。

### 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，故无页码、无期刊页眉页脚，无法从版式判断所读是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，不能据此确认评审状态。正文没有任何关于审稿流程、审稿人或编辑决定的说明，期刊采用何种评审类型（开放评审、单盲或未声明）在本篇文本中无从判断。全文未提及预印本、勘误、更正或版本更新；可确认的只有 DOI 10.4161/23723556.2014.977154 与 2015 年的出版信息。需要说明的是，参考文献只剩题目很可能来自抓取时的字段丢失；但正文不指名原始论文、唯一插图是隐喻画、平台与 GENCODE 版本缺失、结尾转化承诺超出证据四项属于正文内容本身，不因抓取方式而改变。是否存在后续更正，无法核实。

DeepSeek
