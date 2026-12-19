# 炎症细胞经 MMP9 加速颈动脉钙化：单细胞分析证据（*Frontiers in Cardiovascular Medicine*，2021）
证据基础：全文（*Frontiers in Cardiovascular Medicine*，2021；DOI: 10.3389/fcvm.2021.766613，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 决定一切的那个参数没有写：聚类分辨率

20 个簇是全文所有结论的起点，而得到 20 个簇的关键参数——Seurat 的 resolution——在正文中找不到。已经写明的有：Seurat 3.2.0、limma 3.44.3、clusterProfiler 3.16.1、biomaRt 2.44.1、DESeq2 1.28.1、SPSS 25、Prism 9，"Twenty initial PCs were used"，以及质控的四条阈值。软件版本与主成分数都给了，唯独决定"分几群"的分辨率缺席。这意味着第三方即使拿到 GSE159677 的原始矩阵，也无法复现出同一套 20 个簇，因而无法复现簇 7 的边界、它的 2,722 个细胞、以及依赖它的全部下游分析。对单细胞论文，分辨率与主成分数同属必须披露的方法参数，缺一不可。

### 同一个对照组织有五个名字，其中一个是错的

被比较的两组在文中先后被写作"proximal adjacent (PA) portions"、"their collateral tissues"、"paratissue"、"paracellular tissue"，摘要里还出现"the calcified core and its paracrine tissue"。"paracrine"是旁分泌信号的意思，与解剖部位无关，显然是"paralesional"或"para-calcified"的误写。一个只出现在摘要里的错误术语，会让检索与引用者把对照组织理解成一种分泌关系。同一批样本的命名在摘要、方法与图注之间来回切换（PA、paratissue、paracellular），读者需要自己拼出"这是同一组邻近组织"。

### knockdown 与 knockout 指同一件事

摘要写"knockdown of RELA attenuated MMP9 expression and reduced the expression of BMP2"，结果段写"the KO-type VSMCs with RELA knocked out"，讨论写"knocking out RELA"，而方法描述的是"CRISPR / Cas9-mediated Gene edited human embryonic stem cells"。CRISPR-Cas9 编辑通常造成敲除而非敲低，若用的是 CRISPRi 则应写敲低；两种技术在残余蛋白水平、脱靶谱与表型强度上完全不同。同一篇文章用两个词指同一实验，读者无法判断 RELA 是被完全消除还是被部分抑制，而这直接决定"RELA 是必需转录因子"这一结论的强度。图注也沿用"before knockdown of RELA and after knockdown"的写法，把不一致扩散到了图件层。

### 图注缺三样：n、检验、误差

Figure 4 的图注只有一句分组说明与两档星号"`**P < 0.01, ***P < 0.001`"，没有每组样本数、没有说明用的是 DESeq2 的 Wald 检验还是正文提到的"ANOVA as well as ordinary ANOVA test"，也没有说明柱高代表什么、误差棒代表什么。Figure 2E 的图注写"Variation in the proportion of the 20 cell clusters in AC and PA, with closer to 50% representing less variation"——这句话在统计上讲不通：比例越接近 50%，不确定性越大而非越小；如果图中的纵轴是某种"接近 50% 的程度"，那么它是作者自造的编码，图注既没有给出公式，也没有说明这条轴的方向。Figure 3 的八格（A–H）图注逐格列出内容，格式是合格的，说明问题不在能力而在校对。

### 百分数、切点与样本量三处对不上

正文说"57.0% of the population were female"，Table 2 的性别行写"Female (57.1)"；Table 1 用年龄切点 >60 分组（579 与 420），Table 2 的年龄亚组却用 >64（69.6% 与 30.4%），两个切点没有任何解释，也没有说明为何在亚组分析中改切点——在样本量固定为 999 的情况下，换切点会改变各格的效能，从而改变"哪个亚组显著"。同一节还有"97 (0.97%)"与"only 0.72%"两处与自己分母差一个数量级的百分数（应为 9.7% 与 7.2%），以及 BMI 分组 282+716=998、CRP 分组 901+97=998 与总数 999 的 1 人之差。这类错误单看都很小，合在一起说明 Table 1 没有经过交叉核对。

### Table 1 没有说清用了哪个检验

方法处写"whether serum MMP9 level were associated with the clinicopathological characteristics was calculated using the Mann Whitney test or the Unpaired t-test"，把选择权留在了两组检验之间；Table 1 的列头只有"N"、"Mean ± SD"、"P-value"，没有一列标注该行用了哪一种。年龄、性别、高血压、BMI、Agatston、CRP、ABI、TNF-R1 共 8 次比较，既未声明正态性检验，也未做多重比较校正，而"Mean ± SD"的写法在 CRP 组（322.40 ± 18.60）与 MMP9 总体（242.98 ± 5.65）上都更像 SEM。表格因此不能自明：读者无法判断 P 值来自参数还是非参数检验，也无法判断离散度是 SD 还是 SEM。

### 数据可得性与伦理：一句模板与一句介词

数据可得性写"The datasets presented in this study can be found in online repositories. The names of the repository/repositories and accession number(s) can be found in the article/Supplementary Material."——一句把读者指回本文的循环表述；实际上正文确实给了 GSE159677 与 8 个 GSM 编号，所以信息并非缺失，但声明本身没有承担声明的功能，也没有说明 MESA 数据的申请途径与限制。伦理方面，全文唯一相关的一句是 MESA 的"Institutional Review Board approval and informed consent of participants were obtained prior to the review"——"prior to the review"语义含混（是投稿前的审查，还是数据使用审查）；本研究自身使用人颈动脉组织，未见任何伦理批号或知情同意说明。资助列表中出现"8201101103"，与同列的"82073408、81870506、81670676、81422011"位数不一致，需作者核对。作者贡献与利益冲突声明完整。

## 版本与同行评审状态

本文元数据无 peer_reviewed 记录；所据文本为 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，也无法从版式判断是出版方定稿还是接收稿。正文未交代期刊采用的同行评审模式，也没有附任何审稿意见、作者答复或编辑决定记录。文本中未见预印本、勘误、更正或版本更新的声明，是否存在这些记录无法核实。可确认的是文末保留了出版方的 Publisher's Note，说明该文本经过出版流程排版，但这不等于可核实其同行评审细节。

DeepSeek
