# 巨噬细胞来源 KIF13B 与 USP9X 结合、稳定 TFEB 从而减轻腹主动脉瘤（*Theranostics*，2025）
证据基础：全文（*Theranostics*，2025；DOI: 10.7150/thno.118958）

## 第一遍：研究方法与统计

### 人源样本只有六例，对照是同一患者的邻近组织

Methods 写 "Aortic tissue samples were collected from six AAA patients undergoing open surgical repair, with adjacent non-aneurysmal aortic tissue from the same patients serving as controls"。配对设计本身是优点，但"邻近非瘤主动脉"与瘤壁相距多远、是否取自同一解剖节段（肾下 vs 肾上）、是否避开附壁血栓与炎性浸润带，全文未写。AAA 壁的病理改变有明显空间梯度，取"邻近"组织作对照，会把一部分病变算进对照，使差异被低估；反过来，若邻近组织已出现中层退变，免疫荧光里 α-SMA 下降与 CD68 升高也可能部分来自取样位置而非疾病本身。六例的样本量只能支持"方向一致"，不足以支持任何定量比较。

### 单细胞每组只有一个池化样本

Fig. 3A 的图注写 "Aortic tissues from PPE-treated WT (n = 10) and Kif13b-/- (n = 9) mice were pooled into a single sample for sequencing"。也就是每个基因型只有一个测序样本，10 只与 9 只小鼠的细胞被合并后比较比例。Fig. 3C、3F 的"细胞类型比例分布"与"巨噬细胞亚群比例"因此没有任何统计检验，也没有重复；UMAP 上的分群、拟时序轨迹（Fig. 3E）与 GSVA（Fig. 3G）都是单样本内的描述。要支撑"KIF13B 缺失使促炎巨噬细胞富集"，至少需要每组 3–4 个独立池化样本，并对比例做检验（如 scCODA 或比例混合模型）。目前这一结论的证据等级等同于一次探索性观察。

### 每张图换一个检验，正态性检验在 n = 3 时几乎没有功效

Statistical analysis 列了六种检验：t 检验、Welch t、Mann-Whitney U、单因素方差分析 + Tukey、双因素方差分析 + Tukey、Kruskal-Wallis + Bonferroni。图注里则逐图指定：Fig. 1B 用 Mann-Whitney，Fig. 1E 用 t 检验，Fig. 1G 右用 Welch，Fig. 2B 用 Mann-Whitney，Fig. 2K 分三段分别用 Welch 与 t 检验，Fig. 5F 用 t 检验，Fig. 5N 用单因素方差分析 + Bonferroni。选择依据是 Shapiro-Wilk 与 Brown-Forsythe，但多数组的 n 只有 3–6：在这个样本量下，正态性检验的功效极低，几乎不会拒绝，等方差检验同样如此。于是"按前提选检验"在实操上接近于按结果选检验，名义 P 值的可比性被削弱。

### 四臂的 D+Q 实验被当成单因素分析

Fig. 8G–L：WT 与 Kif13b-/- 小鼠各接受达沙替尼（5 mg/kg/d）+ 槲皮素（50 mg/kg/d）或溶剂，预处理 2 周后诱导 PPE，图注写 "n = 5/group"，统计写 "one-way ANOVA with Bonferroni correction"。四个臂（基因型 × 处理）本应是 2×2 设计，用双因素方差分析检验交互项；用单因素分析只能回答"四组之间有无差异"，无法回答"D+Q 的效应是否只在 Kif13b 缺失时出现"。这恰恰是"衰老细胞是 KIF13B 缺失的下游"这一命题最需要的证据：若 D+Q 在 WT 中也同样缩小主动脉直径，则其保护作用与 KIF13B 通路无关。

### 造模细节留在补充材料

ANG II 模型的灌注剂量与时长、AAV8-PCSK9D337Y 的滴度与注射量、Western diet 的配方与持续天数、PPE 的灌注压力与体积，正文都只写 "as described" 或干脆不提，全部推给 Supplemental Material。血压只写 "increased systolic and diastolic blood pressure to the same extent in WT and Kif13b-/- mice (Table S2)"。对一个以"造模差异可能导致表型差异"为最大风险的比较（KO vs WT），这些参数决定了结论能否成立：若两组的血压上升幅度或血脂水平不同，主动脉直径的差异就不能直接归因于巨噬细胞。

### 直径测量与盲法

结局是"maximal AAA diameter normalized to untreated aorta"。测量方式（游标卡尺、超声还是显微CT）、测量者是否盲法、每只动物测几次、是否取最大值、瘤体不规则时如何界定"最大径"，正文均未交代。Fig. 2B 给出 2.43 mm 对 1.85 mm，Fig. 4B 与 Fig. 8C 又各自给出归一化比值；不同图之间用不同量纲，读者无法把它们放在同一尺度上比较。

### 无法核实

每个图面板对应的精确 n 与离群值处理；免疫荧光与 Western blot 的定量方法（几只动物、几个视野、如何归一化）；BMDM 的来源小鼠数与批次；THP1 细胞的来源与鉴定；qPCR 的引物序列与内参；scRNA 的细胞数、测序深度与质控阈值；D+Q 实验的 2×2 交互检验；血压与血脂的完整数据（Table S1、S2 未随文本提供）。以上均无法从本文本核实。

DeepSeek
