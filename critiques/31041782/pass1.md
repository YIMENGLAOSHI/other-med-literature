# PCGF6 作为转录激活因子经超级增强子依赖的染色质互作调控干细胞多能性（*Protein & cell*，2019）
证据基础：全文（*Protein & cell*，2019；DOI: 10.1007/s13238-019-0629-9，PMC 正文 HTML）

## 第一遍：数据来源与统计

### 全基因组的结论建立在他人数据之上，而本文没有自己的 ChIP-seq

"PCGF6 activates the expression of genes associated with pluripotency" 一节的起点是一句关键交代："we analyzed the ChIP-Seq data by Yang et al. to identify the genome-wide binding sites of PCGF6"。随后 "PCGF6 positively regulates pluripotency genes through super-enhancers" 一节给出的定量结果是 "A total of 34,539 peaks were identified, 70.3% of which were distributed in the intergenic regions, and only 0.9% in the promoter regions (Fig. 3A)"，方法节亦写 "ChIP-Seq data and relative negative controls were download according to the GEO accession numbers that listed in Table S2"。三点连起来说明：关于 PCGF6 在哪里结合的全部基因组学证据，来自另一篇论文产生的数据，本文只做了再分析。这在原则上可以接受，但本文从未报告自己是否验证过该数据集的质量——没有比对率、没有峰数的一致性检查、没有说明用的是 Yang et al. 的哪个细胞系与哪种抗体。更要紧的是，方法节里根本没有 ChIP-seq 的实验流程（没有交联条件、没有细胞数、没有抗体用量、没有文库构建），因为该实验不是本文做的；而本文自己做的只有 ChIP-qPCR，方法仅一句 "ChIP was performed as previously described (Lee et al.,)"。于是"PCGF6 结合 SE"这一核心命题，既没有本文的实验重复，也没有本文对原始数据质量的把关。

### RNA-seq 只有两次重复，差异阈值定在 1.3 倍

"RNA sequencing analysis" 一节写 "Two replicates of RNA-Seq for empty vector control (shEV) and Pcgf6 depletion (shPcgf6) of mESCs were performed respectively"，差异标准是 "A change in gene expression after knockdown of Pcgf6 higher than 1.3 folds and P < 0.05 was significantly"。以 n=2 做检验、把倍数阈值压到 1.3、且不设 FDR，得到的结果是 "a total of 1197 genes were significantly downregulated while 1562 genes were significantly upregulated"。三处都值得停一下。第一，两次重复之间无法估计方差，任何检验的 P 值都不稳；第二，1.3 倍的变化接近 qPCR 与 RNA-seq 的技术噪声量级，把这样小的变化称为"显著下调"会系统性放大基因集；第三，没有多重检验校正，而在两万多个基因上做检验，P<0.05 本身就会产出上千个假阳性。Fig. 2E 的图注亦写 "Data are presented in two independent replicates."。全文没有任何一处说明这两次重复是同一批病毒的两次感染，还是两次独立制备的病毒——前者只是技术重复。

### 统计方法通篇没有交代，SD 与 SEM 混用

正文没有 "Statistical analysis" 一节。所有显著性都以图注形式给出："**P < 0.01 compared with control cells"、"*P < 0.05 compared with control cells"，从不说明用了哪种检验（t 检验？方差分析？非参数？），也不说明是否校正多重比较。误差棒的标注则前后不一：Fig. 1B、1I、1J、4I-J、6E-H 写 "mean ± SD from three independent replicates"，而 Fig. 3L、5F、5H 写 "mean ± SEM (n = 3)"。同一篇论文里同一类数据两种误差棒，读者无法判断离散程度被缩小了多少（SEM 通常小于 SD）。此外，Fig. 3F 的基因集比较、Fig. 2B-2C 的比例比较、Fig. 5C 的百分比比较（"The percentage of OCT4 in promoter-associated interactions regulated by PCGF6 or in all promoter associated interactions"）都是组间比较，却只有一个星号，没有检验名、没有 n、没有效应量。对一篇以"机制"为卖点的论文，统计交代的密度低于一份合格的实验报告。

### 三维基因组的证据是公共数据，唯一的统计是"100 次随机抽取"

"PCGF6 coordinates with OCT4 to mediate SE/promoter interactions via 3D chromatin" 一节的证据来自 "Raw PCHi-C, Hi-C and random ligation control data in mESCs are downloaded from NCBI's Gene Expression Omnibus under accession number GSE81503"，处理流程为 HiCUP 加 CHiCAGO，"A 95% confidence interval for the overlap was obtained from 100 random draws"。也就是说，本文没有做一次 Hi-C 或 PCHi-C 实验，所有关于"PCGF6 参与启动子—增强子互作"的判断都是把 Yang et al. 的 PCGF6 峰投射到别人已经发表的互作图上。这种"峰 × 互作图"的叠合分析有一个根本限制：叠合只能说明两个特征在基因组坐标上接近，不能说明 PCGF6 在该互作中起作用。要支持"介导"，至少需要 PCGF6 敲低后重做 PCHi-C 看互作是否减弱；本文没有做，转而用 Ccnd3、Agtrap、Tmem216、Tfe3 四个位点的表达下降作为替代证据——而表达下降同样可以由转录层面的直接效应解释，与三维结构无关。

### 关键干预只有 23 小时，且没有报告 OCT4 蛋白本身

"PCGF6 is recruited into a subset of SE regions by OCT4" 一节的做法是："we treated ZHBTc4 cells (murine ESC line) with doxycycline (dox) for 23 h, and found that dox-induced conditional knockout of OCT4 in the ZHBTc4 cells did not significantly affect the levels of the SOX2, NANOG and PCGF6 proteins (Fig. 4H), indicating that the pluripotent phenotype was retained."。这段描述里唯独缺了 OCT4 本身：文中说 SOX2、NANOG、PCGF6 的蛋白量未受影响，却没有一句说明 OCT4 蛋白在 23 小时后下降到什么程度。ZHBTc4 是四环素可抑制 Oct4 表达的细胞系，转录关闭后蛋白降解需要时间，23 小时末 OCT4 蛋白是否接近清零，全篇没有数据。若 OCT4 蛋白仍大量存在，那么 PCGF6 在 Ccnd3 与 Polr3gl 位点的 ChIP 信号下降就无法归因于"OCT4 撤离"，只能归因于 23 小时内细胞状态的某种变化。这是本文因果链上最细也最要紧的一环，恰恰没有正面交代。

### 无法核实（需补充材料）

Yang et al. 数据集的细胞系、抗体与比对率；本文 RNA-seq 两次重复的性质（技术还是生物学）与原始数据存放编号；差异表达所用检验与是否做多重检验校正；各图所用统计检验名称；SEM 与 SD 的选择依据；dox 处理 23 小时后 OCT4 蛋白的定量；ChIP-qPCR 的抗体用量、细胞数与阳性/阴性对照位点；本文自己是否尝试过 PCGF6 的 ChIP-seq——正文与方法节均未提供上述内容，本批判无法核实。

DeepSeek
