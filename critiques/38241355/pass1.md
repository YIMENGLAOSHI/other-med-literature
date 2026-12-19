# 全基因组分析揭示体细胞变异对多癌种免疫格局的贡献（*PLoS Genetics*，2024）
证据基础：全文（*PLoS Genetics*，2024；DOI: 10.1371/journal.pgen.1011134）

## 第一遍：研究方法与统计

### 变异解释度的硬数字与作者自承的共线性

摘要写 "KEAP1 mutations can explain more than 10% of the variance for multiple immune traits in LUAD"，正文写 KEAP1 "explaining 5% to 15% trait variance"（Fig. 3A）。但 Methods 在"Estimation for proportion of traits variance explained"一节明确说：模型里同时放入了所有 top genes 的突变与 CNA，"the collinearity between genes can cause inconsistency of p-values and effect sizes compared to a univariate analysis"，因此 "the gene-level variance proportion should be interpreted carefully"。一边承认基因级解释度不可靠，一边把它写成摘要的数字，这是本文最需要澄清的一处。要支撑"KEAP1 解释 10% 以上的免疫性状变异"，应当给出单基因模型的 R² 与置信区间（bootstrap），而不是联合模型的分解值。

### 二分化的切点由数据分布决定

性状转换规则是：零值超过 50% 的样本就二分为"零/非零"；零值超过 10% 的就在中位数处二分；其余做逆正态变换。切点完全由本队列的分布决定，换成另一个队列，同一性状可能走另一条分支；而 logistic 回归的 OR 依赖切点位置，二分后的效应量与连续模型不可比。更麻烦的是，"零值超过 50%"这一条把"免疫细胞比例为零"的生物学含义（检测限、低浸润、反卷积失败）与统计处理混在一起，文中未讨论零膨胀的来源。

### 五个突变携带者即可入模

"genes mutated in ≥ 5 tumor samples were fed into association test pipeline"。在 n > 100 的癌种里，5 例携带者意味着暴露组只有 5 人，标准误极大，logistic 模型还可能出现准完全分离。文中没有报告每个显著基因的携带者数分布，也没有使用 Firth 惩罚或最小携带者比例（如 ≥ 20 例）。451 个显著关联里有相当一部分可能来自这类小格子，而 FDR 只能控制"零假设下的期望比例"，不能修正单个估计的不稳定。

### gc lambda 过滤等于先把不合意的分析删掉

Methods 写 "analyses whose gc lambda > 5 or < 0.3 were removed"，lambda > 1 时用 lambda 去除卡方统计量。以基因组控制因子作为筛选门槛，会让"结果看起来是否干净"参与决定哪些癌种×性状进入结果集；被删掉的分析数量、涉及哪些癌种，文中没有报告。这类"先看诊断量再决定是否纳入"的做法，与预先设定分析集的原则相冲突，也使 451 这个总数无法被外部复算。

### FDR 在 1628 个分析内部各算一次

"analyses p-values were adjusted using genome control lambda ... For each genome-wide analysis, we calculated false discovery rate (FDR) adjusted p-values"。也就是 74 个性状 × 22 个癌种各自独立做 FDR，再把 451 个关联汇总成一个数字。跨癌种、跨性状的整体错误率没有任何控制；而 Fig. 2A 的"14 个基因与 ≥3 个性状相关"这一筛选，本身就是在已显著集合上做的二次选择，没有相应的校正。

### 肿瘤纯度既是协变量，又可能是免疫浸润的后果

每个基因的模型都纳入了按肿瘤纯度校正后的 log2CNA。问题在于：纯度低往往正是因为免疫细胞浸润多，把纯度放进模型等于把一部分待解释的变异先扣掉；如果纯度还是暴露（突变）的下游，调整它会引入对撞偏倚。文中给出的公式假设正常细胞为二拷贝，这一假设在不同癌种、不同倍体背景下并不成立，而作者没有做"不调整纯度"的敏感性分析（敏感性分析集中在编码/非编码、missense/nonsense 与 driver 加权上，见 S1 Fig 与 S6–S10 表）。

### 1.25 这个切点是为分组挑出来的

Methods 写 TCGA 的 NRF2 高/低分组阈值 "a different cutoff was used based on the score distribution of KEAP1 mutated vs wild type to best separate the two populations"，据此取 1.25。这个阈值是用 KEAP1 突变状态挑出来的，随后又被用于生存分析（Fig. 7B，log-rank P = 0.012）与 anti-PD1 分组（Fig. 7C）。于是"NRF2 高表达者预后更差"这一结论所使用的分组，已经借用了突变信息；阈值的不确定性（不同切点下的 HR 曲线）也没有报告。

### 单细胞数据的中位数二分

Maynard 队列 n = 44，按 NRF2 评分中位数分成 22/22 两组，再做 Fisher 精确检验（P = 0.00604）。分组由样本内中位数决定，检验的分组不独立于样本；n = 44 的队列里，Treg 比较 P = 0.06、耗竭评分 P = 0.03，均未做多重比较校正。三个数据集的 T 细胞比例相关性用固定效应模型合并，未报异质性（I²）——若三个数据集的效应方向或量级差异大，固定效应合并会给出过窄的置信区间。

### 无法核实

每个显著基因的突变携带者数与癌种内突变频率；被 gc lambda 门槛删除的分析数量与清单；回归实现所用的软件包与版本；单基因模型的 R² 与 bootstrap 区间；TCGA 生存分析是否调整了年龄、分期、吸烟；GSE136961 中 durable/non-durable 两组的例数；三个 scRNA 数据集的细胞数与恶性细胞比例。以上均需补充材料，本文本无法核实。

DeepSeek
