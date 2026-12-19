# 成年精原干细胞的化学重编程：真正多能性与印记重建（*Protein & Cell*，2022）
证据基础：全文（*Protein & Cell*，2022；DOI: 10.1093/procel/pwac044）

## 第一遍：方法与统计

### 统计只存在于图注，没有独立的方法小节

Methods 从"动物模型与伦理"一直排到"四倍体补偿"，中间没有"Statistical analysis"或"Quantification"一类小节。全部统计信息散落在七张主图的图注里，句式是 "Unpaired two-tailed Student's s-test was performed"；"s-test"这一拼写在 Fig. 1J、2A、2B 反复出现，说明图注未统一校对。文中没有统计软件与版本，没有每组的独立样本数，也没有说明一根柱子代表几次独立重编程。Fig. 1I 的 Dunn 检验加 Bonferroni 校正是少数例外。

### 185 个化合物的筛选用逐化合物 t 检验，未控制假阳性

Methods 的 "Chemical screening" 写 "each individual compound at 10 µmol/L concentration was added into each well with three repeats for the first-round screening"，Fig. 2A 与 2B 则是每个化合物单独与 DMSO 比较，只标 *P<0.05 与 ns。185 次独立检验在 α=0.05 下期望约 9 个假阳性；最终被认定有效的六个化合物（SGC707、维生素 C、EGCG、Daphnetin、PTFα1、TUDCA）恰好落在这一数量级。三个 "repeats" 是同批细胞的三孔，属技术复孔；既无 FDR，也无第二批细胞的独立重复筛选。

### 单细胞数目在两处对不上

Methods 写 "Four thousand two hundred forty-seven and 1,089 single cells ... were collected for scRNA-seq and scTrio-seq2"，Results 首段却写 "4,464 individual cells from two batches of SSC reprogramming at ten different time points"。4,247 与 4,464 相差 217 个细胞，文中没有交代差值来自质控剔除、补测，还是把 gPSC 与 ESC 一并计入。这一数字是后续"18 个 cluster""RPG1–4"全部构成的分母，必须自洽。

### 把单个细胞当独立样本做 t 检验

Fig. 5D、5F、6B、6D 的图注都写 "Unpaired two-tailed Student's t-test"，比较对象是单个细胞的甲基化水平或表达量。同一次诱导、同一批培养、同一枚胚胎来源的细胞共享处理与批次，彼此并不独立；以细胞为 n 时标准误按细胞数的平方根缩小，P 值被系统性放大。全文只有两个批次，无批次方差可估，也没有 pseudobulk 汇总或混合效应模型。

### 三条轨迹算法共享同一份数据

RNA velocity、PAGA 与 Monocle2 都跑在同一表达矩阵、同一套聚类标签上，结论互相"印证"并不构成独立验证。真正需要的留出检验——例如只用 day 0–20 推断 day 23 的细胞构成——文中没有。被命名为 "failed branches" 的成纤维、减数分裂、早期多能与神经四类，全部来自无监督聚类的人工标注，没有谱系条形码或克隆追踪支撑。

### 四倍体补偿以胚胎为单位，细胞系只有两三株

Table 1 逐行给出转移胚胎数、着床数、足月产仔数与产后存活数，Fig. 3F 拿这些比例做组间比较。但 5C-gPSC 只有 S2、S4 两株，gPSC 有 S2、S3、S4 三株，ESC 两株，CiPSC 三株；传代数从 p3 到 p25 不等。以胚胎为独立单位忽略了窝别与代孕母鼠的聚集效应，也没有按细胞系分层，两株对三株的差别撑不起"5C-gPSC 优于 gPSC"的组间结论。

### 几处关键对照缺位

Fig. 2H 只做"缺一个成分"的撤药，没有"只加维生素 C"与"四成分缺维生素 C"的完整矩阵，因此分不清维生素 C 的主导作用是协同还是叠加。Fig. 5E 用 CRISPR-CasRx 敲低 Rhox5，只报 OG(+) 克隆数与荧光强度，既无敲低效率定量，也无回补实验。Fig. 1K 的 2-DG 只用一个浓度，非特异毒性无法排除。每个化学条件只建 1–2 个克隆，克隆间差异与处理效应混在一起。

### 无法核实

两个批次的细胞数分配与质控剔除明细；185 个化合物的完整清单与每孔原始克隆计数（正文称 Table S4，但同一编号在 Fig. 3B 处又指 SSLP 引物）；Fig. 3J 所示各比较的精确 P 值；四倍体实验的受体母鼠数量与剖宫产时点；Table 1 中 "A + B" 两批胚胎的分配依据——以上均无法从文本核实。

DeepSeek
