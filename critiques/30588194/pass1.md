# 癌/睾丸抗原 MAGEA3 与 STAT1 相互作用并重塑肿瘤微环境（*International Journal of Medical Sciences*，2018）
证据基础：全文（*International Journal of Medical Sciences*，2018；DOI: 10.7150/ijms.27643）

## 第一遍：研究方法与统计

### RNA 测序没有交代重复数，也没有做多重检验校正

方法一节关于测序只有两句："Total RNA was isolated from MAGEA3 silencing or control cells and performed RNA sequencing at the Beijing Genomics Institute"，随后用 DAVID 做 GO 与 KEGG。没有写每个条件几个生物学重复、建库策略、测序深度、比对工具与参考基因组版本、差异分析用的是哪套模型。结果中的筛选标准是"at least a 1.5-fold difference and p-value<0.05"，在多达 3083 个基因上逐个做检验而不做 FDR 或 Bonferroni 校正，按 α=0.05 的名义水平，仅假阳性就预期超过 150 个。后文所有的 GO/KEGG 富集、Venn 交集与 qRT-PCR 验证，都建立在这份未校正的差异基因列表上。没有重复数，也无法判断 1.5 倍阈值是在几组数据上取的。

### 274 这个数字的口径与摘要不一致

结果写得很清楚：在 MAGEA3#1 中上调 342 个、下调 293 个（合计 635 个），在 MAGEA3#2 中上调 268 个、下调 160 个（合计 428 个），两者共有 274 个。摘要把 274 表述为"RNA sequencing analysis identified 274 STAT1-related genes to be significantly altered in expression level in MAGEA3 knockdown cells"，读者会理解为"敲低后有 274 个基因改变"，而实际是"两个 siRNA 共同改变的基因数"，单个 siRNA 的效应面要大一倍以上。这个口径差异会直接影响读者对效应规模的判断，也影响随后 Venn 图与热图的解读：热图展示的是 3083 个基因，差异分析报的是 635/428，摘要写 274，三个层次混在一起。

### pY-STAT1 的升高没有按总 STAT1 归一化

结果称"The observed increased expression of total STAT1 and pY-STAT1 in MAGEA3 knockdown Hs294T cells, and pY-STAT1 was up-regulated more significantly"。既然总 STAT1 本身升高，pY-STAT1 的升高有一部分只是"底物变多"，要证明"磷酸化比例上升"必须给出 pY-STAT1/总 STAT1 的比值及其统计。文中没有这个比值，也没有说明免疫印迹是否在同一张膜上先测 pY 再 stripping 测总蛋白（方法只说"probed with primary specific antibodies"）。Fig. 2A 右侧的定量柱状图给出的是各组相对强度，图注写"Average results from more than two samples are shown"，既没有 n 的准确数字，也没有说明归一化到哪个内参——β-actin 在方法中出现，但未说明是否用于所有膜。

### 功能实验只用了一个 siRNA，且没有回补实验

RNA 测序用了 si-MAGEA3#1 与 si-MAGEA3#2 两条序列，这是规范的做法；但后续所有功能验证——qRT-PCR、ELISA、CDH5/TFPI2 免疫印迹、Matrigel 成管——都只写"si-MAGEA3"，没有说明用的是哪一条。若只用了 #1，则 #2 仅用于测序，功能表型无法与测序结果一一对应；若两条都用，则应在每个图注中标明。更关键的是没有回补（rescue）实验：在敲低细胞内重新表达不携带有 siRNA 靶序列的 MAGEA3，看表型是否逆转。缺这一步，siRNA 的脱靶效应无法排除，而 274 个基因的变化恰好是最容易被脱靶解释的那类结果。

### 成管实验没有任何定量与统计

"Tube formation assay"一节写：转染 36 小时后把细胞移到含 0.15 mL Matrigel 的 48 孔板，孵育 12 小时后"observed under a microscope and photographed"。结果一节据此写"knockdown of MAGEA3 in Hs294T cells impaired the formation of a complete capillary-like structure compared with control group, which suggests that MAGEA3 expression promotes VM formation"。Fig. 6 的图注只给了两组比例尺（1 mm 与 50 μm）。没有管腔长度、节点数、网格数、覆盖面积中任何一项定量，没有重复次数的说明，也没有统计检验。用一张"看起来更稀疏"的照片支撑"促进血管生成拟态"这一结论，是全文证据链上最薄的一节，而它恰恰是摘要中唯一被称为"validated by biological experiments"的表型证据之一。

### 统计方法与数据结构不匹配

统计节写"All experiments were repeated at least twice with consistent results. Quantitative results are presented as mean ± SD ... unpaired two-tailed Student's t-test (with Welch's correction for unequal variances where necessary)"。以两次重复计算标准差并做 t 检验，自由度极低，p 值几乎完全由两次测量的一致性决定；而全文涉及 qRT-PCR 十余个基因、ELISA 三个因子、免疫印迹多个目标，每个终点各做一次 t 检验，没有任何多重比较校正。Welch 校正被写成"where necessary"，但何种情况下必要、是否做过方差齐性检验，均未说明。qRT-PCR 用 β-actin 单一内参、未说明复孔数与计算方法（ΔΔCt 还是标准曲线），也未给扩增效率。

### 五个读数各自停在不同时间点，且没有时间进程

方法里的时间点互不相同：免疫荧光在转染后 36 小时取材，成管实验在转染 36 小时后转板再孵育 12 小时，Western blot 一节只写"Proteins were extracted from transfected Hs294T cells"而不给时点，结果中 Fig. 2A 的免疫印迹标注为转染后 48 小时，ELISA 与 qRT-PCR 的取材时间则完全未写。对 siRNA 实验，36 小时与 48 小时可能落在敲低效率上升期与回落期的不同位置；对转录组，单个时点无法区分"直接受 STAT1 调控的基因"与"因细胞状态改变而继发变化的基因"，而本文的 274 个基因全部来自一个未标明时点的样本。补一条 24/48/72 小时的敲低效率曲线，并把所有读数锚定在同一时点，是最低限度的要求，也是判断后续 qRT-PCR 验证是否与测序同源的前提。

### 无法核实（需补充材料）

RNA 测序的生物学重复数与差异分析工具；每条 siRNA 的敲低效率（蛋白与 mRNA）；各功能实验具体使用哪一条 siRNA；回补实验结果（若有）；成管实验的重复次数与定量指标；pY-STAT1/总 STAT1 的比值；免疫印迹的内参与上样量；qRT-PCR 的引物、效率与计算方法；ELISA 的稀释倍数与检测下限——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
