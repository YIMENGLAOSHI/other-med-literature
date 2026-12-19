# PCGF6 作为转录激活因子经超级增强子依赖的染色质互作调控干细胞多能性（*Protein & cell*，2019）
证据基础：全文（*Protein & cell*，2019；DOI: 10.1007/s13238-019-0629-9，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **全基因组的结合证据没有一项是本文自己做的（第一遍发现，最要害）**："we analyzed the ChIP-Seq data by Yang et al. to identify the genome-wide binding sites of PCGF6"，"A total of 34,539 peaks were identified, 70.3% of which were distributed in the intergenic regions, and only 0.9% in the promoter regions (Fig. 3A)"；三维基因组部分同样来自他人："Raw PCHi-C, Hi-C and random ligation control data in mESCs are downloaded from NCBI's Gene Expression Omnibus under accession number GSE81503"。方法节因此没有 ChIP-seq 的实验流程，本文自己的 ChIP 只有 ChIP-qPCR 一段 "ChIP was performed as previously described (Lee et al.,)"。结论"PCGF6 经 SE 依赖的染色质互作激活基因"所依赖的两套核心数据（结合位点与远程互作）都不是本文产生的，也没有本文对原始数据质量的任何检查记录。

2. **引言与结果在同一批数据上给出互相冲突的分布（第二遍发现，最要害）**：引言写 "Previous studies show that PCGF6 is enriched in the promoters of pluripotency-associated genes like Oct4, Sox2, Nanog, Lin28 and Myc (Yang et al.,)"，结果却报告只有 0.9% 的峰位于启动子区。两者都指向 Yang et al. 的数据，作者未作任何解释，直接把论证从启动子转向增强子。与此并行的是靶基因指派问题：Fig. 3F 图注明写 "The genes that closest to SEs were selected."，而机制部分（Ccnd3、Agtrap、Tmem216、Tfe3）全部依赖远距离互作——同一篇文章里"最近基因"与"远距离互作"两套指派规则并存，结论合并使用。

3. **统计与数据报告不足以支持推断（第一遍发现，重要）**：RNA-seq 只有 "Two replicates"，差异标准是 "higher than 1.3 folds and P < 0.05"，无 FDR，得出 "1197 genes were significantly downregulated while 1562 genes were significantly upregulated"；全文没有统计方法小节，误差棒在 "mean ± SD from three independent replicates" 与 "mean ± SEM (n = 3)" 之间混用，且从不说明检验名称；本文自有的 RNA-seq 数据没有任何存放编号，可查的只有别人已公开的 GSE22182、GSE19023、GSE81503。敲低一个"转录激活因子"后上调基因反多于下调（1562 对 1197），正文只用一句"上调的是分化标志物"带过，未讨论这意味着 5 天终点已被分化状态主导。

**可信度评级与判断**

评级：**低**。判断：**需修正后引用**。如需引用，只能这样写：**"该研究在 R1 小鼠胚胎干细胞中报告，Pcgf6 敲低 5 天后碱性磷酸酶染色显示分化表型、Oct4-GFP 克隆数降至对照的 46.6%、AP 染色未分化克隆比例为对照的 63%；基于 Yang 等已发表的 PCGF6 ChIP-seq 数据再分析，报告 34,539 个峰中 70.3% 位于基因间区、0.9% 位于启动子区，并报告 PCGF6 与 OCT4、MED1 在 Ccnd3、Agtrap 等位点的 SE 上共占据；在 293T 过表达体系中 PCGF6 与 OCT4 可共沉淀，dox 处理 ZHBTc4 细胞 23 小时后 PCGF6 在上述位点的 ChIP-qPCR 信号下降。该文的结合位点与染色质互作数据均来自他人公开数据，无自有 ChIP-seq 或 PCHi-C 验证，仅有两次 RNA-seq 重复且差异阈值定为 1.3 倍，未交代统计方法，自有 RNA-seq 无存放编号，引文与参考文献在文本中不含年份，故只可引用其表型观察，不可引用'PCGF6 介导 SE—启动子互作'这一机制结论。"**

理由：这篇文章有真实可用的部分。敲低体系的表型链条比较完整：qPCR 与蛋白印迹验证敲低效率（Fig. 1B–1C）、AP 染色（Fig. 1D）、pre-iPS 重编程中 Oct4-GFP 克隆计数（Fig. 1H–1J），以及 Ccnd3、Polr3gl 双基因过表达可在 Pcgf6 敲低背景下恢复增殖（Fig. S5C–S5D），这些都是可复核的实验。对 TrxG、PRC1.1–1.6 分类的背景梳理也准确。扣分集中在四处。第一处是证据归属：核心的基因组学证据全部是再分析，"分析他人数据"本身无可指摘，但本文没有交代所分析数据集的细胞系、抗体与质量指标，也没有用自己的 ChIP-qPCR 在 SE 位点上与 Yang et al. 的峰做一致性验证（只验证了 OCT4 撤离后的信号下降）。第二处是内部矛盾：0.9% 启动子峰与引言的"启动子富集"直接冲突；Discussion 自陈 "Although PCGF6 is enriched in only a subset of SEs, Pcgf6 knockdown downregulated a majority of SE-associated genes"，这更像间接效应而非直接激活，作者却未据此收紧结论。第三处是因果链最细的一环：ZHBTc4 加 dox 23 小时后，文中只报告 SOX2、NANOG、PCGF6 蛋白未变，唯独没有报告 OCT4 蛋白降到什么程度；若 OCT4 仍大量存在，PCGF6 的 ChIP 信号下降就不能归因于"OCT4 撤离"。第四处是规范：全文没有伦理、资助、利益冲突与作者贡献声明，自有 RNA-seq 无 GEO 编号，ChIP-qPCR 方法只有一句，抗体写作 "a RING6A antibody" 而全文其余处一律称 PCGF6，Fig. 6I–6J 图注称 "Blue, green and red represent the cell stage of G1, S and G2" 而方法只收 "DAPI signal... with the PB450 channel" 一个通道。标题说 "via super-enhancer dependent chromatin interactions"，Discussion 却说 "whether PCGF6 mediates 3D chromatin interaction or functions as a structural factor to maintain the 3D structure is unclear"——强度不匹配在文内留下了自我抵消的痕迹。

**归属仅到院系/医院级**。本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**无法核实清单**

- Yang et al. 数据集的细胞系、抗体、比对率与峰数，以及本文是否做过质量复核；
- 本文自有 RNA-seq 的原始数据存放编号与两次重复的性质（技术或生物学）；
- 差异表达所用检验、是否做多重检验校正、1.3 倍阈值的依据；
- 各图所用统计检验名称，以及 SD 与 SEM 的选择规则；
- dox 处理 23 小时后 OCT4 蛋白的定量结果；
- ChIP-qPCR 的细胞数、抗体用量、IgG 与阳性/阴性对照位点；
- SE 与靶基因的指派规则（最近基因还是互作锚点）、Fig. 3F 所用 SE 与基因数目；
- 293T 共沉淀是否加核酸酶、是否有反向 IP；
- eRNA 引物序列、链方向与敲低后早期时间点的数据；
- 伦理批件、资助来源、利益冲突与作者贡献（正文均无对应小节）；
- pre-iPS 细胞系的真实来源（正文写 "our previous work (Costa et al.,)"，指代不明）。

**最关键的三条修改建议**

1. 把证据归属写清楚并补一致性验证：单独说明所用 ChIP-seq 与 PCHi-C 数据出自哪一项研究、哪个细胞系、哪种抗体，给出比对率与峰数等质量指标；并用本文自己的 ChIP-qPCR 在至少五个 SE 位点上验证与公开峰的一致性。若无法补做，标题的 "via super-enhancer dependent chromatin interactions" 应改为 "is associated with super-enhancer occupancy"，Discussion 里 "unclear" 的表述应上移到摘要。
2. 重做统计与差异分析：RNA-seq 补到三次生物学重复、报 FDR、把倍数阈值提高到 1.5 以上，并给出敲低后 24、48、72 小时的表达谱以区分直接效应与分化伴随效应；全文补一节 Statistical analysis，明确每个图所用的检验、n 的定义与误差棒类型（统一为 SD 或统一为 SEM）。同时解释 1562 个上调基因与"激活因子"主线的关系，而不是一句话带过。
3. 补齐因果链的缺口与合规信息：给出 dox 处理后 OCT4 蛋白的时间曲线（含 23 小时点的定量），否则"OCT4 招募 PCGF6"只能写成相关；共沉淀补核酸酶处理与反向 IP；补伦理批件、资助、利益冲突、作者贡献与自有 RNA-seq 的 GEO 编号；修正 "RING6A" 抗体名称与 Fig. 6I–6J 的通道描述；把 eRNA 测量改到敲低后数小时，并说明引物是否链特异。

DeepSeek
