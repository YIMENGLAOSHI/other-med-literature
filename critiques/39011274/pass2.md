# 性别偏倚拷贝数变异的识别与分析（Health Data Science，年份未标注）
证据基础：全文（Health Data Science，年份未标注；DOI: 10.34133/hds.0121）

## 第二遍：关联、因果与临床距离

### 全篇是关联，表述却像机制
标题用的是 identification，摘要落在"the role of sex in cancer etiology and prognosis"，讨论说这些区域"contribute to"表型差异。实际上，论文展示的是三组相关性：性别与 CNA 分布、CNA 与附近基因表达、CNA 与总生存。三者都没有干预，也没有中介分析（例如把表达量放进 CNA 与生存之间的模型，估计间接效应占比）。在没有中介分析的情况下，"CNA 通过改变表达影响预后"只是三个相关系列，不是一条通路。

### 男性偏倚占八成，最可能的原因是方法学
81 对 23 这个比例，在生物学上有几种解释（男性只有一条 X、Y 缺失、雄性激素对增殖的影响），在方法学上也有一种解释：男性样本更多。作者在讨论中逐一列举了生物学可能性，唯独没有讨论样本量不对称带来的检出偏倚。这是本文最需要补的一段。若等样本量重抽样后仍以男性偏倚为主，结论会强得多；若比例回落，现在的许多解释就要改写。

### 22q11.22 的方向在两种肺癌里相反
Results 写"a sex-biased CNA region on 22q11.22 shows the opposite hazard ratio (HR) in male patients with amplification of this region for 2 lung cancer subtypes (LUAD: P = 4.76×10⁻⁴, HR = 0.38; LUSC: P = 4.87×10⁻², HR = 1.40)"。同一区段、同一性别，在两种肺癌里一个保护、一个有害，且 LUSC 的 P 只是勉强过线。作者把它当作"性别特异标志"的例证，没有讨论这种不一致本身说明什么：它更可能意味着该区段的效果依赖组织学背景，而不是一个可迁移的标志物。

### 11q13.4 的"性别特异"混着癌种特异
Results 报 11q13.4 在 LUSC 中女性显著（P=8.73×10⁻³）、男性不显著（P=0.874），在 HNSC 中男性显著（P=1.12×10⁻⁴）、女性不显著（P=0.942）。两个癌种、两个相反的性别指向。要称其为"sex-specific prognostic biomarker"，需要同一癌种内男女都测到、且方向不同的证据；跨癌种的互补模式更接近"癌种特异的预后因素恰好在一个性别中达到显著"，后者在小样本分层下很常见。

### 1p/19q 那一段是逻辑跳跃
讨论在讲 LGG 的 1q32.1 扩增与男性预后时，先写"1p/19q chromosomal codeletion has been recognized as the prognostic marker in glioma"，随即转到 1q32.1。1p/19q 共缺失是少突胶质细胞瘤的诊断与预后标志，与 1q32.1 扩增没有直接关系。这一段读起来像是为了给 LGG 结果找一个熟悉的锚点，却把两个不同的遗传事件并列，读者会误以为 1q32.1 的结果是在 1p/19q 分层之后得到的——文中没有做过分层。

### 与 Li 等的结果重叠有限，作者把它解释成方法优势
讨论写"we compared the results of our study with that of Li et al. and found a limited overlap…The method used in our study addresses the concern that the conventional statistical test fails to control the FDR"。重叠少有两种解释：本文抓到了别人漏掉的真信号，或者本文抓的是另一批假信号。在没有第三方金标准（如正交平台或功能验证）的情况下，作者选择了对己有利的那一种解释。这一处应当写成"两种可能并存"。

### 临床可用性还差三步
作者提出 29 个区域有"latent capacity"作为性别特异预后标志。从 latent 到可用，至少要：多变量校正后的独立验证队列、区分 CNA 的判定方法（FISH、MLPA 或液体活检）与阈值、以及前瞻性样本中的复现。本文只完成了第一步的一半（TCGA 内探索加 MSK 的区段重叠），讨论中的"personalized medicine"因此离数据还有距离。

### 值得肯定的一处
把相邻位点高度连锁这一问题正面处理，改用区域级的高斯过程模型而不是逐位点 Fisher 检验，方法选择是对的；MSK 作为外部数据集、即使平台受限也做了同流程复跑，这种"换数据不换方法"的验证思路比只报 TCGA 结果更可信。问题在于验证的力度被表述成了确定性。

DeepSeek
