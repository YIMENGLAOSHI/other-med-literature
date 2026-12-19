# TACI 通过抑制线粒体 ROS 维持骨髓浆细胞存活（*Nature Communications*，2026）
证据基础：全文（*Nature Communications*，2026；DOI: 10.1038/s41467-026-75430-w，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 统计节说"至少重复一次"，图注一律写"三次独立实验"

Methods 末尾的 "Statistics and reproducibility" 一节原文是 "All experiments were repeated at least once, except the RNAseq experiment"。而正文与图注里，"3 independent experiments" 这个说法至少出现在 Fig. 1b、1g、1j、2c、2f、3c、3f、4b、4e、4i、5b、5e、5f、5h、6j、6n 等处，几乎覆盖全部流式与 ELISpot 图。两者不是同一个量级：至少一次意味着两次，图注说的是三次。

这不是文字宽严之别，因为它决定了每个数据点的来源。流式图的 "representative plots from 3 independent experiments" 若真为三次，那么 n = 6 或 n = 8 的小鼠数与三次实验之间是什么关系——是三次实验各取了不同批小鼠合并统计，还是三次实验只用于代表性图的挑选而统计只基于一次？图注没有交代。若统计只基于一次实验，那么 "n = 8 mice/group" 是同批 8 只，独立生物学重复为 1，所有 P 值都只在一次实验内部成立。

### 多因素、重复测量的数据结构被一律按单因素方差分析处理

Fig. 2 的设计是三种基因型（Taci fl/fl、Jchain-Cre ERT2、Jchain-Cre ERT2;Taci fl/fl）在两个时间点（tamoxifen 后 4 周与 8 周）各测一次血清抗体，且同一只小鼠在两个时间点被采血；Fig. 6i 是 vehicle 与 NAC 两组在 2、4、8 周三个时间点；Fig. 4n、4o 是基因型与 NAC 两因素的析因设计；Fig. 1c、1e、1g 是六块不同骨骼的重复测量。

这些数据结构的共同点是存在两个因子（基因型/处理 × 时间或部位），其中时间与部位是组内因素。Methods 只写 "One-way ANOVA analysis was used for multiple group comparisons"，Fig. 2 图注也写 "P-values were determined by One-way ANOVA"。单因素方差分析既不检验交互作用（例如"TACI 缺失导致的下降是否随时间加剧"，这正是全文最重要的时间维度），也不能处理同一只小鼠的重复测量（把同一只鼠的 4 周与 8 周当作两个独立观测，会低估方差、抬高显著性）。

Fig. 6i 尤其明显：作者要论证的是 NAC 使抗体在 8 周内维持得更好，即"组间差异随时间扩大"，这是一个交互作用假设。用单因素方差分析分别比较每个时间点，可以得到"每个点都显著"，但无法回答"斜率是否不同"。而本文摘要的核心承诺恰恰是"durability"（持久性），持久性就是斜率。

### 同一实验的不同读数用了不同的分母，且没有排除说明

Fig. 3 的三组读数来自同一批疫苗免疫后敲除的小鼠：Fig. 3b 写 "Taci flox/flox: n = 7 mice; Jchain-Cre ERT2;Taci flox/flox: n = 11 mice"，Fig. 3c 写 "n = 7 mice; n = 8 mice"，Fig. 3d、3e 写 "(n = 7 mice/group)"，Fig. 3f 写 "(n = 4 mice/group)"，Fig. 3g 写 "(n = 7 mice/group)"。

敲除组从 11 只降到 8 只再降到 7 只，对照组保持 7 只。Fig. 3f 的组织学评分只剩 4 对 4。这些减少没有一处给出原因：是部分小鼠在攻毒后死亡（那么生存曲线 Fig. 3e 的分母应当是 7 与 7，与 3b 的 11 不符），还是部分样本未采集成功，还是肺组织切片质量不合格被剔除。分母的变动方向恰好是敲除组减少更多，而剔除标准若与分组相关，就会引入选择偏倚。

Fig. 4 也是同样情形：Fig. 4b、4c、4d、4i、4j 写 "n = 8 mice/group"，Fig. 4g、4h 的 Seahorse 写 "n = 6 mice/group"，Fig. 4l 的四组写 8、8、9、9。同一批 7 天敲除的小鼠，流式用了 8 只、代谢分析用了 6 只、NAC 挽救实验用了 8 与 9 只，三个数字都在 8 附近但都不相等。这种"每组 n 大致相同但不精确"的写法，通常意味着实际入组数大于分析数，而分析数的取舍规则没有写。

### RNA-seq 只有一次实验，且差异分析用了 FPKM 而非 counts

Methods 的 "Population RNA-seq analysis" 一节写 "Package featureCounts v.2.0.1 was used to count the read numbers mapped to each gene, and then the fragments per kilobase of exon model per million mapped reads (FPKM) of each gene was calculated … Differential expression analysis between two groups was performed using the DESeq2 R package, which provides statistical routines for determining differential expression in digital gene expression data using a model based on the negative binomial distribution."。

DESeq2 的负二项模型以原始计数（raw counts）为输入，其离散度估计与标准化因子都建立在计数尺度上；把 FPKM 喂给 DESeq2 属于方法学误用，会破坏均值-方差关系，得到的 P 值与倍数变化不可信。featureCounts 已经产出了 counts，直接用它即可，正文却写成先转 FPKM 再做 DESeq2。

与之配套的还有三处缺口：其一，RNA-seq 的样本量从未给出（"10,000 sorted PCs"是每份投入量，不是小鼠数），而这是唯一"只做一次"的实验；其二，"identified 469 genes altered by Taci loss" 没有给出差异基因的阈值（|log2FC| 与 FDR 各是多少），469 这个数字无法被检验；其三，除 GSEA 之外没有任何独立验证，全文没有对 469 个基因中的任何一个做 qPCR 或流式验证。整个机制发现（线粒体相关基因集富集）建立在这一次未设重复的测序上。

### Seahorse 读数没有处理"正在死亡的细胞"这一偏倚

Fig. 4g、4h 的核心结论是 "Taci-deficient PCs exhibited higher basal and maximum oxygen consumption rates (OCR) … indicating that PCs switch from a normally low oxidative phosphorylation (OXPHOS) state to a high OXPHOS state after TACI deletion"。Methods 写每孔加入 "Approximately 1 × 10⁵ FACS sort-purified PCs in 180 μL of medium"，药物依次为 oligomycin (1 μM)、FCCP (0.75 μM)、antimycin A 与 rotenone (各 0.5 μM)。

问题在于：同一批 TACI 缺失的浆细胞在体内已经出现线粒体质量下降（Fig. 4b）、膜电位升高（Fig. 4c）与 ROS 升高（Fig. 4i、4j），并在体外表现出快速死亡（Fig. 5e，CCCP 处理 4 小时即耗竭）。在这样一个细胞群体上做 OCR，测到的是"存活到上机那一刻的细胞"的呼吸率。如果 TACI 缺失组中代谢最弱（或受损最重）的细胞已经死亡、未能进入排序与上样，那么剩余细胞的 OCR 偏高可以由选择性存活解释，而不必是"代谢重编程"。

更直接的矛盾在于数字本身：线粒体质量下降（MTG 降低）、电镜下线粒体数量减少（Fig. 4f，45 对 46 个细胞），而每个细胞的 OCR 却升高。作者的解释是"更少但更极化、更活跃的线粒体"，这个解释需要一个归一化步骤——按线粒体质量或按细胞计数归一——正文没有说明 OCR 是否以及如何归一。没有归一化的 OCR 对比，无法区分"每个线粒体更活跃"与"细胞更大/更小"。

### tamoxifen 方案与敲除时点在正文里有多个版本

Methods 的 "Tamoxifen treatment" 一节写 "Jchain-cre ERT2 mice and control mice were injected once daily with 100 mg/kg tamoxifen in corn oil for 3-7 consecutive days. For long-term treatment, mice were fed a diet containing 400 mg tamoxifen/kg"。免疫相关的时间点则在 "Immunization" 一节写 "Over six weeks post-immunization, tamoxifen was injected intraperitoneally to induce the deletion of specific genes"。

正文里的用法有四种：7 天注射（Fig. 1a–e）、3 天注射（Fig. 1i 的方案、Bcma 的 3 天敲除）、3 周处理（Fig. 1f–h，Methods 说长期处理用含药饲料，但 Fig. 1f 只说 "tamoxifen administration for 3 weeks"，未说是注射还是饲料）、以及免疫后 8 周敲除（Fig. 2a 写 "induced the Taci deletion 8 weeks post immunization"，与 "Over six weeks post-immunization" 不一致）。

3 周这个时长的来源尤其值得追：作者用它论证"长期敲除的效果持续"，但 3 周的连续他莫昔芬本身会带来体重下降与摄食减少（作者自己在补充图里承认 "the treatment of tamoxifen diet caused reduced food intake and weight loss in the initial 7 days"）。把 3 周的敲除表型与 7 天的敲除表型并列，需要说明两者用的是同一给药方式，否则剂量与暴露不可比。

### 稳态敲除无法区分"存活下降"与"生成减少"

这是设计层面最需要回答的问题。Jchain-Cre ERT2 由 Jchain 启动子驱动，而 Jchain 在浆母细胞阶段就已经表达。因此他莫昔芬诱导的敲除不仅作用于骨髓里的长寿命浆细胞，也作用于外周正在生成与迁移的浆母细胞。

Fig. 1 的稳态实验（7 天、3 天、3 周敲除后测骨髓 PC）无法区分两种情形：骨髓里已有的 LLPC 死亡加快，或者新 PC 的输入减少。作者在 Fig. 2 里用了一个很好的设计绕开它——免疫后 8 周再敲除，此时 NP 特异性的 PC 生成期已过，剩下的就是已建立的 LLPC——这一点应当肯定。但 Fig. 1 与 Fig. 4 的全部结论（多克隆 PC 减少、线粒体表型、NAC 挽救）都建立在稳态敲除上，而 Fig. 4 的机制解释被写成"TACI 维持 LLPC 存活"，超出了稳态实验能支撑的范围。

要区分，需要一条 PC 的半衰期曲线：BrdU 脉冲标记后追踪骨髓 PC 的更新率，或对已存在的 PC 做 fate mapping。全文没有这类数据，也没有在任何一处报告 TACI 缺失后 PC 减少的时间动力学（3 天、7 天、3 周三个时点各是一个横断面，不是同一条曲线）。三个横断面无法给出斜率，而"存活"本质上是一个斜率概念。

### 无法核实（需补充材料）

三处实验重复次数（至少一次、两次还是三次）与统计是否跨实验合并；每个图 n 的实际入组数与排除原因；RNA-seq 的小鼠数、差异基因阈值与验证实验；DESeq2 的输入究竟是 counts 还是 FPKM；Seahorse 的归一化方式与上机前细胞活率；3 周他莫昔芬的给药方式（注射还是饲料）与剂量；免疫后敲除时点是 6 周还是 8 周；动物的随机化与盲法；BAFF 与 APRIL 的配体水平。以上在正文与可见补充材料说明中均未给出，本批判无法核实。

DeepSeek
