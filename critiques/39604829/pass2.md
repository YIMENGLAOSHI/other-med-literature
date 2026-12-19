# Polycomb 蛋白 RYBP 促进超级增强子活性（*Molecular medicine (Cambridge, Mass.)*，2024）
证据基础：全文（*Molecular medicine (Cambridge, Mass.)*，2024；DOI: 10.1186/s10020-024-01006-3，PMC 正文 HTML）

## 第二遍：定义、判读与推理链

### "至少一个 peak 就算占据"，SE 的尺寸优势没有扣除

以 "Definition of enhancers" 为标题的那一节给出一句关键定义："RYBP-targeted SE refers to a super-enhancer region that has at least one RYBP peak deposited on it."。这个判据的问题在于，它把"占据"的门槛设成了一次命中，而被检测区域的面积差别极大：本文用 ROSE 把彼此相距 12.5 kb 以内的增强子缝合起来，"A total of 1699 SEs were identified, and 66,111 typical enhancers were identified"，一个 SE 的中位长度通常是典型增强子的数倍到数十倍。区域越长，随机落进一个 RYBP peak 的概率越高；在没有任何背景模型或置换检验的情况下，"95.3% 的 SE 被 RYBP 占据"与"SE 比 TE 大得多"这两件事无法区分。作者没有做长度匹配的对照（把 SE 随机切成长度相同的片段再算占据率），也没有报告每个 SE 上 RYBP peak 的个数分布。同样的判据被搬到 EPC（78.8%）、大鼠心肌细胞（57%）、中胚层细胞（27.7%）与脑细胞（22%），五个数字跨度从 22% 到 95%，作者却用一句 "RYBP generally occupies SEs across cell types and species" 把它们并成同一结论。22% 与"普遍占据"之间的落差，是本文标题里 "generally" 一词最薄弱的地方。

### 两个来源无关的量给出同一个 95.3%

正文描述 Fig. 1A 时写："15.8% of RYBP deposits at promoter regions, and a total of 41.7% of RYBP localizes within gene bodies... a substantial portion (37.8%) occupies intergenic regions"。三项相加恰为 95.3%，剩余 4.7% 未被交代属于哪一类。而 Fig. 1I 的结论是 "a total of 95.3% SEs in ESCs were occupied by RYBP"。一个是 RYBP peak 在基因组各类元件上的分布比例，另一个是被占据的 SE 占全部 SE 的百分比，两者数学上毫无关系，却给出完全相同的小数。这类重合在制图与转写中并不罕见，但在读者无法看到原始峰表与统计脚本的前提下，至少有一个数字需要回到原始表格核对；同理，Fig. 1A 缺失的 4.7% 也应有交代（是 TSS 下游、还是重复序列被过滤）。

### 在 bivalent 区里问 RING1B 是否共占，答案由定义决定

"Within bivalent domains, 55.7% of RYBP-deposited sites were occupied by RING1B, whereas this co-occupancy was minimal at SE regions (Fig. 1K)"，"65.0% of the RYBP-deposited sites at bivalent domains were occupied by EZH2, while this percentage at SE regions was only 0.6% (Fig. 1L)"。bivalent domain 的定义本身就是"H3K27me3 与 H3K4me3 共存的区域"，而 EZH2 是催化 H3K27me3 的酶、RING1B 是 PRC1 的核心催化亚基，二者在 bivalent 区富集是这个定义的直接推论，不是独立发现。反过来，SE 由 H3K27ac 高密度定义，PRC2 与 PRC1 在其上稀少同样是定义的镜像。因此 55.7% 对 0.6% 这个悬殊对比，测的是"bivalent 与 SE 是两类不同的染色质状态"这一已知事实，而不是"RYBP 在 SE 上不与 PcG 合作"这一新结论。要支持后者，需要在同一类区域内比较，例如在 SE 内部按 RYBP 有无分层，再看 RING1B；本文没有这样做。

### SE 内按 RYBP 分层再比 H3K27ac，选择变量就是被检验变量

Fig. 2B-C 的做法是：在 SE 内部把区间分成 "RYBP-enriched loci" 与 "RYBP-lacked loci"，比较两组的 H3K27ac 信号，得出 "H3K27ac signal at RYBP-enriched loci was significantly higher"。问题在于 SE 本身就是用 H3K27ac 的密度排序、在拐点以上切出来的（"SEs were determined as all regions above the inflection point of the curve"）。在一个由 H3K27ac 定义的区域内，再用另一个变量（RYBP）把区间二分，然后比较 H3K27ac——被检验变量与被选择变量高度共线，"RYBP 富集处 H3K27ac 更高"几乎是分层方式的算术后果。真正需要的是反过来：先按 H3K27ac 强度匹配，再看 RYBP 是否仍偏向高 H3K27ac 的一侧；或者用不依赖 H3K27ac 的方式（如 MED1 或 BRD4）定义 SE 后重做这个比较。两步都没有做。

### Co-IP 没有核酸酶处理，共结合与直接互作分不开

"Co-immunoprecipitation (Co-IP)" 一节把 "Biotin-tagged WDR5 ESC" 的核提取物在 0.42 M NaCl 的高盐缓冲液 C 中孵育，稀释 5 倍后与 "4 ug RYBP (Abcam, ab5976) antibody or IgG (Merck, PP64) antibody-coated protein G-agarose" 共沉淀，随后 "After three washes with buffer DNP, the samples on beads were eluted by 1.5X SDS sample buffer for western blot analysis"。整套流程里没有 DNase 或 benzonase 消化步骤，也没有说明是否加了核酸酶。RYBP 与 WDR5 都是染色质结合蛋白，二者在同一个 SE 上相邻结合时，DNA 会把它们连成复合物带入沉淀；高盐只能部分削弱静电结合，不能排除"同一条染色质上的共占据"。因此 Fig. 4D 的条带只能证明"RYBP 沉淀里有 WDR5"，不能证明"RYBP 与 WDR5 直接互作"。文中却据此写下 "which also demonstrated the physical interaction between RYBP and WDR5"，并用这个"物理互作"支撑后面"RYBP 招募 WDR5 到 SE"的整个机制模型。补一步核酸酶处理是这类实验的常规要求，成本极低。

### 蛋白印迹没有列出任何内参抗体

"Western blot" 一节详细列出了所有一抗："RYBP, 1:1000, santa cruz, sc374235"、"WDR5 (1:500, santa cruz, sc-393080)"、"SA-HRP (1:5000, YEASEN, 35105ES60)"、"H3K4me3 (1:10000, ABclonal, A22146)"，二抗为 "Anti-rabbit IgG (1:1000, CST 7074P2) or Anti-mouse IgG (1:1000, CST, 7076P2)"。其中没有任何内参抗体——没有 GAPDH、没有 β-actin、没有 α-tubulin，也没有总 H3 或总 H4。这直接影响三处结论：Fig. 2D 用来证明 4-OHT 处理后 RYBP 蛋白下降，Fig. 6F 用来证明 "RYBP depletion reduced the global accumulation of H3K4me3"，Fig. S5B-S5C 用来证明分化与重编程过程中 RYBP 与 WDR5 蛋白同向变化。没有内参，上样量差异与真实变化无法区分；而"全局 H3K4me3 下降"这类组蛋白修饰的整体变化，更必须以总 H3 为分母才能成立，因为细胞数、染色质得率、转膜效率任一环节的波动都会造成同样的表观下降。

### HiChIP 只做了一次，验证方式是循环的

"RYBP is involved in intra and inter SE interactions" 一节的全部证据来自一次 HiChIP：取 "15 million mESCs"，用 MboI 消化、生物素标记、邻近连接，再用 "12 µg of anti-RYBP antibody (Abcam, ab5976)" 拉下。文中没有报告重复次数，没有 IgG 对照 HiChIP，没有与 input 或 RYBP 缺失细胞的对照。数据有效性的唯一说明是 "The deposition of RYBP ChIP signal at the interacted anchors confirms the validity of the HiChIP data (Fig. 7B)"——用同一个抗体做出的 ChIP-seq 信号去验证同一个抗体做出的 HiChIP，这是循环论证：无论 HiChIP 抓到的是真实互作还是抗体非特异聚集，其锚点都会落在 RYBP ChIP peak 上。定量结论 "23.6% and 12.4% of SEs engage in inter- and intra-SE interactions, respectively" 与 "RYBP involved in 3.95% of enhancer-enhancer interactions" 都建立在这份没有重复、没有对照的单一数据上。cLoops 的参数 "-eps 1000,2000,5000 -minPts 10" 也未见敏感性分析，换一组参数这些百分比会整体漂移。

### "体外组织"这个说法把结论的方向说反了

"RYBP generally occupies SEs across cell types and species" 一节先写 "To investigate whether RYBP occupies SEs in cells derived from in vivo tissues, ChIP-seq data for RYBP and histone modifications were analyzed from newborn mice-derived epidermal progenitor cell (EPC)"，随后在脑细胞段落之后总结 "Thus, the occupation of RYBP at SEs is also observed in in vitro tissues."。EPC 来自新生小鼠皮肤、脑细胞来自小鼠脑组织，两者都是从体内组织分离的原代细胞，不是体外建系；把 "in vivo" 写成 "in vitro tissues" 不是笔误级别的措辞问题，因为它恰好抹掉了本节唯一的新意——RYBP 在体内组织来源的细胞中也占据 SE。这个说法在下一段又被推翻：讨论大鼠心肌细胞时写 "A total of 738 SEs were identified in cardiomyocytes (CMs) isolated from rat hearts"，仍是体内来源。三个段落三种口径，读者无法判断作者究竟想主张"跨细胞类型"还是"跨体内外"。

### 无法核实（需补充材料）

SE 与 TE 的长度分布及长度匹配后的占据率；"至少一个 peak"判据下每个 SE 的 RYBP peak 数分布；Fig. 1A 缺失的 4.7% 归属；SE 与 bivalent 区共占比例所用的分母；Co-IP 是否加核酸酶；蛋白印迹的内参与总 H3 归一化；HiChIP 的重复次数、IgG 对照与 cLoops 参数敏感性；各公共数据集（GSE22182、GSE145623、GSE19023）的标准化方式——正文与可见图注均未提供，本批判无法核实。

DeepSeek
