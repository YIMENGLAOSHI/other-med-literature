# 宿主 DNA 富集样本的高分辨微生物组分析：不经宿主去除的 2bRAD-M（*npj Biofilms and Microbiomes*，2025）
证据基础：全文（*npj Biofilms and Microbiomes*，2025；DOI: 10.1038/s41522-025-00851-2，PMC 正文 HTML）

## 第一遍：实验设计与统计

### 三十二个样本来自八个人，却被当成两个十六例的组

正文写"a cohort of eight participants was enlisted to provide saliva specimens at four time points: 9 AM, 11 AM, 1 PM, and 5 PM, resulting in a total of 32 samples"，随后又写"All saliva samples (n = 32) were stratified into the gingivitis group (n = 16) and the healthy group (n = 16) based on participants' oral health status, with four individuals diagnosed with gingivitis and four without"。把这两句并读，`Fig. 4a` 的组间比较实际上是四个人对四个人，每个时间点算一个独立观测。同一受试者的四个时点共享同一个口腔环境、同一批牙周袋、同一次采样手法，彼此不独立；用 Kruskal–Wallis 在 32 个样本上算出的 p 值，其有效样本量接近 8 而不是 32。文中给出的组间差异是"Shannon diversities of 7.36 and 12.28, respectively (p < 0.05)"，两个中位数相差近五成，而 p 值只写成"小于 0.05"，没有给统计量与自由度——在以 8 个人为基础的比较里，这个差别更可能来自个体间差异而非疾病状态。

### 十六人招募，八人入选，入选标准是待评估方法自己的指标

`Diurnal saliva sample characteristics` 写"For this experiment, 16 participants were randomly recruited"，紧接着写"Samples from eight participants, for whom the clean data accounted for more than 70% of the raw data according to the 2bRAD-M analysis, were selected for further WMS and 16S rRNA sequencing"。也就是说，决定哪些样本进入基准比较的，是被评估方法（2bRAD-M）自身的干净数据比例。这在方法学评价里是典型的循环选择：数据质量差的样本被 2bRAD-M 判为不达标而剔除，剩下的样本人为地有利于 2bRAD-M，于是 `Fig. 3a` 里 92.7% 的相关系数与 94.7% 的 L2 相似度都被这一筛选抬高。更麻烦的是，被剔除的八人没有任何描述——不知道他们的口腔状况、DNA 质量或菌群类型是否与入选者系统不同。

### 模拟群落只有两个技术重复，摘要的 93% 没有精确值

正文写"For each type of stock, two technical replicates were generated and subjected to 2bRAD-M, 16S rRNA sequencing, and WMS sequencing methods"，即 90% 与 99% 两种宿主背景各两个重复，共计四个测序单元（`Fig. 1a, b`）。摘要据此写"Validated on mock samples with >90% human DNA, 2bRAD-M achieved over 93% in AUPR and L2 similarity"，而正文只写"the AUPR and L2 similarity scores for 2bRAD-M exhibited exemplary performance, attaining notably high percentages at both the genus and species levels"——具体的 AUPR、L2 数值、两种宿主比例下的分别结果、以及重复之间的离散度，正文一个都没有给。两个技术重复无法给出任何区间，而摘要与讨论都用它来支撑"与 WMS 相当"的判断。

### 真实样本没有真值，一致性指标靠人为补零

`Evaluation metrics: precision, recall, AUPR, L2 similarity, and Pearson coefficient` 写"when a species was uniquely identified by one method, its abundance was set to zero in the computation of the Pearson correlation coefficient"。唾液样本没有 ground truth，因此方法间一致性只能靠相关系数；而对零膨胀的相对丰度矩阵做 Pearson 相关，本身就对"谁检出了谁没检出"极其敏感。把单侧检出的物种丰度记为零，等于把"检出差异"与"丰度差异"混为同一个数；相关系数会同时被这两件事拉动，读者无法分辨 92.7% 的 R 反映的是丰度一致还是检出集合重叠。文中另外给了 L2 相似度（"one minus the L2 distance"），但同样没有说明零值如何处理。

### 测序量的比较混用了 reads 与碱基两种口径

正文写"32 saliva samples averaged 20 million reads per sample with 2bRAD-M versus 207 million reads with WMS (10 times higher)"，随后又说"at a sequencing depth of 5 million reads per sample, which equals to 609 megabases (Mb) of data"。5M reads 对应 609 Mb，意味着每个 read 约 122 bp，而 2bRAD 的标签长度是 32 bp 的等长片段（"iso-length (32 bp) 2bRAD tags"）。这两个数字放在一起，reader 无法判断 609 Mb 是按双端 150 bp 的原始产出算的，还是按标签长度算的。摘要的"only 5–10% of the sequencing effort"用的是 reads 数之比；若改用碱基数或按当前测序单价折算，这个比例会变。成本优势是本文最核心的卖点之一，而成本口径恰恰没有统一。

### ECC 模型在同一批三十八个样本上训练并交叉验证

`Diagnosis model of ECC samples` 写"We initiated our study by selecting 19 high-quality saliva samples from each of the ECC and healthy control groups"，模型用"10-fold cross-validation"评估，AUC 写成 0.92。这 38 个样本同时也是筛选标志物的全部数据：`Fig. 7e` 的变量数与性能曲线、`Fig. 7F` 的四物种单变量 AUC，都在同一批样本上完成。没有独立验证集，也没有留出集，因此 0.92 是内部交叉验证的结果，按定义偏乐观。样本选择同样带着循环：入选依据是"the integrity and completeness of data from previous 16S short-read sequencing efforts, which specifically targeted the V3V4 regions"，即按既有 16S 数据的质量挑样本，而被比较的正是 16S 与 2bRAD-M 的相对表现。

### 四个肿瘤样本撑起"临床适用性"的一句话

`Benchmarking on oral cancer specimens` 一节的全部样本是"four tumor samples from our cohort (IRB approval No.: UW 15-239)"。`Fig. 5b` 的箱线图注明"n = 4 samples per group"，`Fig. 5c` 的 Mantel 检验也在这四个样本的距离矩阵上做。正文写"when computational pipelines were aligned (2bRAD-M vs. (WMS) 2bRAD-M), species correlations approached near-perfect agreement (R and L2 > 96.9%), greatly exceeding correlations between 16S and any other sequencing method (p < 0.05, paired t-test)"——四对数值做配对 t 检验，自由度只有 3，p 值几乎不可能不稳定。这四例还没有任何临床信息：肿瘤部位、分期、HPV 状态、是否放化疗后取材，全部缺失。用这样一组样本写"substantially bolstering the method's clinical applicability beyond saliva-based studies"，跨度太大。

### 去污染的阈值在正文里是空的

`Computational workflow of 2bRAD-M` 写"a G-score threshold (, where S= coverage and t = marker specificity) is applied, discarding taxa below a certain threshold (Default )"。两个括号里本该有的公式与默认值都不见了，只剩逗号与右括号。同一段写"a bioinformatic decontamination step is applied utilizing sequencing data from negative controls. This involves calculating and subtracting a normalized proportion of contaminating reads (, where T and N are the total reads in the sample and negative control, respectively)"，公式同样缺失。去污染与 G-score 阈值是 2bRAD-M 区分真假检出的两个核心判据，读者若不知道默认阈值，就无法判断 `Fig. 1` 里 16S 的"false positives"是否只是阈值不同的结果。

### 统计名词混用，软件与校正方式交代不全

`Fig. 4a` 的图注写"Kruskal–Wallis test was employed to determine the statistical significance of the observed differences"，而这一比较只有牙龈炎与健康两组，两组比较应报 Mann–Whitney U；`Fig. 7a` 的图注沿用 Kruskal–Wallis，`Fig. 7b` 又写"PERMANOVA was used for beta diversity"，正文同一处写的是"the pseudo-F statistic from the Adonis test"——Adonis 就是 PERMANOVA 的实现，两个名称在同一篇里交替出现而未统一。全文只在 `Fig. 6c` 见过一次校正："p.adj stands for the p-value adjusted by Bonferroni correction"，其余所有多组比较（`Fig. 4a` 的三方法、`Fig. 7a` 的三方法、`Fig. 7F` 的四个物种）都没有说明是否校正。统计软件与版本一处未提，只在构建随机森林时写了 R 包名与参数（"ntree = 5000, errortype = "oob", n.oob = 10, nfolds = 10"）。

DeepSeek
