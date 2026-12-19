# 单细胞 m6A 的异构体表征揭示其在 RNA 监控中的作用（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-60869-0，PMC 正文 HTML）

## 第一遍：实验设计与统计

### "甲基化细胞"的定义把测序深度写进了生物学变量

`Fig. 2h` 的图注写"The methylated cell was defined as those cells with at least one C-to-U mutation in the peak"，正文据此报告"we found about half of the cells were methylated for each peak on average"。这个定义有一个直接后果：一个细胞是否被判为"在该峰甲基化"，取决于它在那个峰上被测到多少条读段。单细胞 ONT 数据里，339,434,069 条原始长读段最终只有约 38,000,000 条（"19.8% of the ~192 million"）带上了细胞条形码与 UMI，6917 个细胞平均下来每个细胞约五千余条读段，分摊到上万个峰上，多数峰在每个细胞里只有个位数读段覆盖。在这种情况下，"至少一个突变"几乎等同于"至少一条读段覆盖"，于是"甲基化细胞比例"在很大程度上是覆盖深度的函数。正文进一步写"the fraction of cells methylated at the corresponding peaks"与合并样本的 m6A 水平相关性最强（`Fig. 2j`），而这个相关性同样可以由深度结构解释：覆盖越深的峰，被判定为甲基化的细胞越多，合并后的突变率也越高。

### 没有检出被当成了没有修饰

同一套数据里，未被判为甲基化的细胞占一半左右。文中把这解读为"m6A 在单细胞层面高度异质"，但另一半细胞可能是真的没有修饰，也可能只是没测到。区分这两者需要一个检出功效模型：给定某个峰在每个细胞里的读段数、C-to-U 的编辑效率（文中给出的单碱基编辑率并不高，见"only 14.0% of these C-to-U mutations in DRACH were GLORI annotated m6A sites"）与测序错误率，可以算出"若真有甲基化，被检出的概率是多少"。全文没有做这个计算，也没有用二项分布或负二项模型对零值做校正。于是"约一半细胞甲基化"这个数字无法与"真实甲基化比例"对应，而它恰恰是后文"细胞间异质性"与"细胞身份"两条结论的基石。

### 三个细胞系的混合池是最容易分的场景

`Fig. 2g` 的三个簇里"more than 90% of the cells being HeLa, HepG2, HEK293T cells, respectively"，即用 m6A 水平可以把三种来源完全不同的细胞分开。这个结果本身成立，但它检验的是一个极宽松的命题：HeLa 是宫颈癌细胞、HepG2 是肝癌细胞、HEK293T 是胚肾细胞，三者的转录组、RNA 加工机器与代谢状态都相差极大，用任何一组 RNA 特征都可能分开。文中也确实承认"the m6A-based clustering of cell populations is much less distinguishable than the gene expression-based clustering"。真正能支撑"m6A 提供额外一层细胞身份"的，应当是在同一组织、同一谱系、只差一个状态的细胞之间（如分化中间态、激活前后）做区分，而这类实验本文只在 hESC 分化上做了转染偏倚的对照（`Supplementary Fig. 6`），没有做基于 m6A 的聚类。

### 剔除标记基因之后，聚类仍然可能是表达的影子

为避免"差异表达基因驱动聚类"这一技术性解释，作者写"we filtered out all the 1023 marker genes that contributed to the clustering based on gene expression"，然后用 11,951 个突变峰的 m6A 水平聚类。这一步做得对，但只剔除了 1023 个基因，而三个细胞系之间的差异表达基因远多于此；被保留下来的基因里仍有大量中等幅度差异表达的基因，它们的 m6A 水平差异可能只是表达差异的下游结果（转录水平影响编辑机会）。要真正排除，需要把 m6A 水平按每个基因的表达量归一（或只用表达量匹配的基因），或者用"同一基因在不同细胞系间表达无差异、m6A 有差异"的子集来聚类。文中对后者只在标记峰层面做了统计（"84 (73.6%) of the 114 marker peaks are methylated differently"），没有把它作为聚类输入。

### 合并样本与单细胞数据不是独立测量

多处相关性被用来证明定量可靠：`Fig. 2b` 的"correlation of C-to-U mutation rate in bulk eDART-seq and pseudobulk of Illumina based single-cell data of HEK293T cells (n = 1584)"、`Fig. 3b` 的"correlation of C-to-U mutation rate between bulk eDART-seq and pseudobulk of ONT single-cell reads in HeLa (n = 51,184)"。pseudobulk 就是把单细胞的读段合并起来算，它与单细胞层面的量在定义上共享同一批读段；把 pseudobulk 与独立的 bulk 实验相比是合理的，但文中多处把 pseudobulk 内部的两种统计量（细胞比例与细胞均值的加权）互相比较，再据此论证"细胞比例是主要贡献"，这在数学上是恒等式附近的关系，不构成独立证据。同样，`Fig. 2i` 与 `Fig. 2j` 的两个相关系数比较（一个较弱、一个较强），没有做相关系数差异的统计检验。

### 高甲基化与低甲基化异构体的比较有伪重复

`Fig. 4e` 报告"507 HMIs and 354 LMIs out of 1973 transcripts included for the analysis"，随后用 Wilcoxon 检验比较这两组的表达量与外显子数。问题在于统计单位：HMI 与 LMI 是在"跨甲基化单细胞"的均值上定义的，而这些细胞同时参与多个转录本的统计；一个细胞既可能为某个 HMI 贡献数据，也可能为另一个 LMI 贡献数据，两组之间不独立。文中没有用混合效应模型（细胞为随机效应）或按细胞分层的置换检验。`Fig. 5a` 的"HMI 外显子数更少（P = 4.1 × 10−10）"与 `Fig. 5e` 的"IpA 占比 8.3% 对 2.5%"都建立在这套分组上，效应量的置信区间没有给出。

### 零结果被用来论证通路独立

`CMD contributes to m6A-mediated degradation of misprocessed RNAs` 一节的核心论证是：用 SMG1 抑制剂（300 nM，4 小时）或 UPF1 敲低阻断 NMD 后，错加工转录本的表达上调，但"the expression changes of these NMD targets upon NMD inhibition (SMG1 inhibitor treatment) showed no correlation with their m6A levels"，据此写"m6A mediated degradation of misprocessed RNAs is independent of NMD mechanism"。这是一个以"无相关"为基础的独立性主张，而文中没有给这个相关分析的检验功效：样本是若干类转录本，m6A 水平的动态范围有限，若真实相关是弱的，当前样本量本来就检不出。要支撑"独立"，更合适的是双因素设计（同时扰动 m6A 与 NMD，看效应是否可加）或直接测 RNA 半衰期，而不是两个零相关的并置。

DeepSeek
