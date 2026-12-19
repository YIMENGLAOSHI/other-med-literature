# Polycomb 蛋白 RYBP 促进超级增强子活性（*Molecular medicine (Cambridge, Mass.)*，2024）
证据基础：全文（*Molecular medicine (Cambridge, Mass.)*，2024；DOI: 10.1186/s10020-024-01006-3，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **结论依赖的 seRNA 测量在方法节里没有路径（第三遍发现，最要害）**："RNA-seq data analysis" 一节给出的全部流程是 Trim_galore 去接头、STAR 比对 mm9、`htseq-count` 按 `Genes.gtf` 做基因级计数、EdgeR 求差异表达。而 seRNA 转录自超级增强子区，绝大多数落在基因间区，不在任何基因模型内；用基因级计数无法产出 Fig. 3D 那种"SE 区间的 RNA 表达水平"。文中没有链特异性建库说明、没有 nascent RNA 分离、没有 reads 到 SE 区间的指派规则，也没有排除邻近基因通读的处理。于是"RYBP 缺失降低 seRNA"这一全文最独特的发现，其数值来源不可追溯。

2. **统计把方向写进了检验，把位点当成了重复（第一遍发现，最要害）**："Statistics and reproducibility" 规定 "For boxplots, one-tailed Wilcoxon test was employed"，而十余个箱线图（Fig. 1H、2B-C、2E、3C、4I、5E、6C-D、6G、6H）无一例外都在检验预设方向；每张图注又统一写 "one-tailed Wilcoxon test, 2 replicates for the two groups"，即生物学重复只有 2 次、且两次的 BAM 已被 "samtools merge" 合并后共同 call peak，而被检验的观测却是成千上万个基因组区间。作者自己在 Fig. 1H 处写 "statistically significantly higher... but the difference is not substantial"，恰好说明他们知道 P 值与效应量是两件事，却仍让其余结论共用这套检验。

3. **扰动方式有三种、回补一次没有、诱导型细胞系的基因型从未交代（第一遍发现，重要）**：ChIP-seq 用 "Rybp-floxed ESCs" 加 "5 µM 4-hydroxytamoxifen (4-OHT)" 处理 4 天，增殖实验用 shRNA（"shRybp"），胚胎体实验用 "RYBP knockout (KO) mouse ESCs were obtained from the Li laboratory (Zhao et al.)"；全文没有出现 Cre 或 CreERT2，没有交代完整基因型，没有"野生型加 4-OHT"对照，也没有任何 RYBP 回补实验。作者在 Discussion 里自陈 "We did not rule out the possible indirect consequence of PRC1 dysfunction"，这等于承认观察到的 WDR5 与 H3K4me3 下降可能只是细胞退出多能性的伴随现象。

**可信度评级与判断**

评级：**低**。判断：**需修正后引用**。如需引用，只能这样写：**"该研究在小鼠胚胎干细胞中报告，RYBP 的 ChIP-seq 峰有 37.8% 位于基因间区，95.3% 的超级增强子区域至少含一个 RYBP 峰，RYBP 与 WDR5 在 SE 上共占据，4-OHT 处理 Rybp-floxed 细胞 4 天后 SE 区 H3K27ac、WDR5 与 H3K4me3 信号下降、SE 相关基因与 SE 区 RNA 表达下降；该文的箱线图比较使用单尾 Wilcoxon 检验、生物学重复为 2 次且已合并，seRNA 的量化流程未在方法中交代，无 RYBP 回补实验，诱导型细胞系的 Cre 基因型缺失，伦理声明写'不适用'而实际使用了小鼠胚胎来源细胞与人类胚胎干细胞，故其'RYBP 促进超级增强子活性'的因果表述只宜作为待验证的假说引用，不能作为已确立的机制。"**

理由：这项工作的可取之处很具体。数据是开放的——"Sequencing data from this study are available at NCBI GEO under accession number GSE261485 and GSE281406"，公共数据列于 Table S2；资助信息完整（"32100497, 32470844"、"2023A1515010197"、"2021A1515111175"）；跨体系验证的意图也清楚，把 ESC、体外分化的中胚层细胞、体内来源的表皮祖细胞、脑细胞与大鼠心肌细胞放在同一框架下比较，并在多柔比星心衰模型里看到 SE 上 H3K27ac 下降与 Tpra1、Scn5a 表达下调。这些是实实在在的资源贡献。扣分集中在四处。第一处是测量：seRNA 没有量化路径，这是"结论比方法走得远"的典型。第二处是定义："RYBP-targeted SE refers to a super-enhancer region that has at least one RYBP peak deposited on it"，单一 peak 判据使占据率与区域长度共变，五个体系的占据率从 22% 到 95.3%，作者却用 "generally occupies SEs" 一句并成同一结论。第三处是推理：bivalent 区里 55.7% 与 65.0% 的共占由 bivalent 的定义决定，SE 内按 RYBP 分层再比 H3K27ac 则由 SE 的定义决定，两处都把被检验变量当成了选择变量。第四处是证据链的物理环节：Co-IP 全程无核酸酶消化，"physical interaction between RYBP and WDR5" 只证明了同一沉淀里两者同时存在；蛋白印迹列了四种一抗却没有一种内参或总 H3，"global accumulation of H3K4me3" 因此无法与上样差异区分；HiChIP 只有一次、无 IgG 对照，验证方式是用同一抗体的 ChIP 信号去确认同一抗体的 HiChIP 锚点。写作层面另有三处硬伤：九个小节全部把图注粘进正文、"in vivo tissues" 被写成 "in vitro tissues"、Fig. 9M 图注把 LA795 细胞写成 ESCs。

**归属仅到院系/医院级**。本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**无法核实清单**

- Rybp-floxed ESC 的完整基因型、Cre 来源与 4-OHT 切除效率；
- 是否有野生型加 4-OHT 的对照，以及 4-OHT 单独处理对 SE 标记的影响；
- 两次 ChIP-seq 之间的一致性（相关系数、IDR），以及合并前各自的 peak 数；
- SE 与 TE 的长度分布、长度匹配后的 RYBP 占据率、每个 SE 上的 RYBP peak 数分布；
- seRNA 的建库方式、reads 到 SE 区间的指派规则与链方向判定；
- Co-IP 是否加入 DNase/benzonase；
- 蛋白印迹的内参与总 H3 归一化；
- HiChIP 的重复次数、IgG 对照与 cLoops 参数敏感性；
- 公共 ChIP-seq 数据是否 liftover 到 mm9 及丢失区间比例；
- 五项资助之外的动物与人类胚胎干细胞伦理批号（正文写 "Not applicable"）。

**最关键的三条修改建议**

1. 补上 seRNA 的量化方法并重算：说明建库是否链特异、用何种方式把 reads 指派到 SE 区间、如何排除邻近基因通读；若原始数据不支持，应把 "reduces the expression of seRNAs" 改为"SE 区间的 RNA-seq 信号下降"，并在正文明确该信号可能来自邻近基因。这一条决定全文最独特的结论能否保留。
2. 重做统计并给出回补：箱线图改用双尾检验并报告效应量与位点数，明确 n 的层次（生物学重复 2 次不足以支撑推断，至少补到 3 次且不合并且报 IDR）；补 RYBP 回补实验，或用失去 PRC1 结合、保留 WDR5 结合的突变体做分离功能实验，否则标题的 "facilitates" 应改为 "is associated with"。
3. 补齐方法学与合规的关键条目：写明 Rybp-floxed 细胞系的 Cre 基因型并设野生型加 4-OHT 对照；Co-IP 加核酸酶；蛋白印迹补内参与总 H3；HiChIP 补重复与 IgG 对照；把 "至少一个 peak" 的占据判据改为长度匹配的置换检验；伦理栏据实填写动物与 hESC 批号；修正 Fig. 9M 图注的细胞类型与 "in vitro tissues" 的表述。

DeepSeek
