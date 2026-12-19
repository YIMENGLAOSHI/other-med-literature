# 超级增强子介导的 circRNA 呈现高环化剪接多样性与转录活性（*Nucleic Acids Research*，2025）
证据基础：全文（*Nucleic Acids Research*，2025；DOI: 10.1093/nar/gkaf505）

## 第一遍：数据、指标与统计

### 核心指标建立在一个被填补过的矩阵上

本文的主变量是"每个宿主基因的 circRNA isoform count"。Methods 的 "CircRNA expression imputation" 一节写明：先用 KNN-smoothing 填补零值（k=10、d=10、seed=0），"The expression matrix after imputation across various cell lines was used to calculate the circRNA isoforms of each gene and perform subsequent analysis"。也就是说，isoform count 不是从原始 BSJ 计数直接数出来的，而是从插补后的矩阵里数出来的。插补的初衷是处理"技术性零"，但 BSJ 读段在 bulk RNA-seq 中的零很大一部分是真实的低表达（作者自述 99.3% 的 circRNA 低于 1 CPM）。用邻居样本的信息把零填成非零，会系统性地抬高测序深度高、邻居多的样本的 isoform count。文中没有给出不做插补时的对照结果，也没有给出插补前后 isoform count 的相关性或排序一致性。

### 多样本比较缺一个深度归一化的交代

195 套 rRNA 去除 RNA-seq 来自 61 种细胞与组织，测序深度、读长、建库方式各不相同。BSJ 检出数量对总读段数极为敏感：同样的环化事件，在 20 M 读段里可能检不到，在 100 M 读段里就能检到。作者用 CPM 归一化表达量，但 isoform count 是一个计数型指标，CPM 归一化改变不了"深库多检出"的方向。文中没有报告各样本的下采样（down-sampling）到同一深度后 isoform count 是否仍保持 SE > TE > NE 的次序，也没有把测序深度作为协变量放进模型。

### 长度与表达平衡了，但没有平衡测序深度与细胞类型

Figure 2 做了两件事：先证明 SE 基因更长、表达更高（2A、2B），再按长度与表达分层抽样构造可比子集（2C、2D），最后在子集里比较 isoform count（2E、2F）。分层抽样的参数是"bin size 100 TPM"与"每组随机抽取与最小样本量相等"，这一手是必要的。问题在于分层只覆盖了两个混杂因素：细胞类型组成、测序深度、以及每个样本贡献的基因数都没有进入匹配。SE 基因本身偏向细胞身份基因（MYH9、CHD2、YWHAE 一类），这类基因在相应细胞类型里表达高、转录活跃，其 circRNA 被检出的机会也高。要排除"SE 基因只是碰巧在测序最深的样本里最活跃"，需要按样本深度分层或把样本作为随机效应。

### 一套统计描述，六种检验，没说哪种用在哪

Statistical analysis 一节列了 Tukey、one-way ANOVA、Student t、Mann-Whitney、Dunnett、Kruskal-Wallis，读完之后仍然不知道哪张图用了哪一个。"All experiments were performed at least twice" 这一句也没能替代 n 的报告：唯一给出具体 n 的是 Figure 7C 的 "n = 3"，而 "performed in triplicate" 与 "at least twice" 并存，读者无法判断三次是三个复孔还是三次独立实验。对 CCK-8、划痕、Transwell 这类读出，复孔与独立实验的差别直接决定 P 值是否可信。

### 单尾 Wilcoxon 被当作通用工具

图注多处写 "P-values determined by one-tailed Wilcoxon test"，Methods 的解释是 "because of the many samples"。单尾检验需要一个事先成立的方向假设；本文的比较方向是"SE 多于 TE/NE"，方向本身来自观察同一批数据后的预期，属于事后定向。在 n 达到数百基因的量级下，单尾与双尾的差别足以把 P=0.06 推到 0.03。作者没有说明是否对所有比较统一使用单尾，也没有给出双尾下的结果作为对照。

### Nanopore 只有两个重复，却承担了结构层面的结论

Nanopore 数据在 IMR-90 与 A549 各两个重复（"with two replication samples in each cell line"），用于支持"肿瘤中 CIRSE circRNA 结构更不稳定"的结论（Figure 6、7）。两个重复只能算一次技术验证，不能支撑组间统计；而最小自由能（RNAfold）是计算预测，不是实测稳定性。真正测稳定性的是放线菌素 D 实验（Actinomycin D assays 一节，IMR90 与 A549），但那部分没有在结果中给出半衰期的组间比较数字。

### 功能实验的 n 与来源

Figure 7 的敲低实验在 H1975 一株非小细胞肺癌细胞中完成，三条 circRNA 各用三条 siRNA，"The experiments were performed in triplicate. The error bars represent the mean ± SD, n = 3"。三条 siRNA 的敲低效率只以柱状图呈现，未给具体百分比；没有 rescue（回补）实验，因此"敲低该 circRNA 导致增殖加快"无法排除 siRNA 脱靶。CRISPRi 部分并非本文实验，而是对 OVCAR-3 公共数据的再分析（CIRCexplorer3 默认参数，单端测序），这在方法上属于二次挖掘，不是功能验证。

### 无法核实

分层抽样后各子集的基因数与 bin 数；插补前后 isoform count 的一致性；各样本测序深度与下采样结果；三株细胞（H1975、IMR-90、A549）的 STR 鉴定与支原体检测；siRNA 敲低效率的具体数值——本文本均无法核实。

DeepSeek
