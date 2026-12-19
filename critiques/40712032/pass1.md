# 人 iPSC 乳腺模型揭示 BRCA1 突变经 S100P 驱动的干性（*Science Advances*，2025）
证据基础：全文（*Science Advances*，2025；DOI: 10.1126/sciadv.adi2370，PMC 正文 HTML）

## 第一遍：实验设计与统计

### 对照供者是个十岁女孩，病例是四十二岁女性

正文写"The monocyte samples from two individuals were reprogrammed, consisting of a 42-year-old female patient with TNBC and a 10-year-old female as a control subject"。这两句话放在一起，就把整个模型的比较基线交代清楚了：实验组的体细胞来自一位已经发生三阴性乳腺癌的成年患者，对照组来自同一家系中尚未进入青春期的十岁女孩。乳腺是青春期后才在激素驱动下完成终末分化的器官，四十余岁与十岁的单核细胞重编程为 iPSC 之后，虽然都回到多能状态，但供者年龄相关的表观遗传记忆、端粒长度与线粒体异质性并不会被完全抹平。论文用这对照去论证"BRCA1 突变导致转录组在 D30 与 D40 分叉"，却没有一句话讨论年龄差。真正干净的对照是 CRISPR 校正克隆，而它只有一个。

### 两个克隆被当成生物学重复，统计单位其实是孔

`Fig. 3B` 的图注写"n = 4 or 6, two clones, two to three replicates each clone"，`Fig. 5A` 写"n = 4 or 6, two clones, two to three replicates each clone"，正文也明说"We therefore treated each clone as biological replicates in subsequent analyses, with WT/corrected clones serving as controls"和"two patient-derived clones constituting the mutant group"。这两句话把同一供者的两个克隆、每个克隆两三个复孔合并成一个 n，于是在 t 检验里被当作相互独立的样本。克隆之间的差异来自重编程 stochasticity 与培养历史，不是来自供者人群；把克隆当重复，得到的 P 值只反映"两个克隆与一个校正克隆之间的技术差异有多大"。这是本文统计上最系统的一处问题，从 `Fig. 3` 一直贯穿到 `Fig. 6`。

### 非配对 t 检验被写成"adjusted P"，而单尾检验没有预设方向

`Standard statistical analysis` 一节写"Adjusted P values were determined using an unpaired Student's t test, unless otherwise stated"。非配对 t 检验不存在"校正"这个动作，真正的多重性校正（FDR、Bonferroni）全文没有出现一次。更麻烦的是图注里大量出现单尾检验：`Fig. 5L` 写"t test, one-tailed"，`Fig. 6K` 写"t test, one-tailed"，`Fig. 6M` 写"t test, one-tailed"，而同一批图里另一些面板写"t test, two-tailed"。单尾检验要求方向在实验前就已锁定，本文没有任何地方说明这些方向是如何预设的，也没有说明为何同一组数据里有的比较用单尾、有的用双尾。`Fig. 6K` 一条图注里排了十六个 P 值，最小到 "P = 1.2077 × 10−05"，一条图里十六次比较而无校正，这种精度本身也超出了 n = 3 复孔所能支持的位数。

### 人细胞却比对到小鼠基因组

单细胞部分的写法是"The single-cell library was constructed using the Chromium Controller ... The data were aligned to mouse mm10 reference genome"，紧接着又写"Data merging, thresholding, normalization, PCA, clustering analysis ... were carried out in Seurat (v4.0.5)"。这批单细胞来自人 iPSC 向乳腺谱系分化的培养物（`fig. S2, A to F`，用来支持"the proportion of these iPSCs differentiating into mammary epithelial cells was ~92.0%"），比对到 mm10 在技术上无法成立：人转录本与小鼠参考基因组之间的比对率极低，即便勉强比对，得到的基因注释也会系统性偏移。若这批数据其实来自小鼠脂肪垫内的移植物，则方法描述与正文所指的实验对象不符。两种解释都指向同一处问题——方法与数据对不上号，而 92.0% 这个数字恰恰是"分化效率"的唯一量化依据。

### 皮下成瘤的读终点写错了公式，盲法自认不可行

`In vivo tumorigenicity` 写"Tumor volumes were determined with a microcaliper for tumor length (L) and width (W) and calculated following the formula (L × W2)/2"，标准写法是长乘宽平方除以二，这里少了上标，实际读作长乘宽再乘二。同一段写"Whenever possible, tumor measurements were taken by a technician blinded to the treatment groups, although this was not always feasible depending on the technician availability"——把盲法写成"视技术员是否方便而定"，等于承认部分测量未设盲。样本量依据写"sample sizes were estimated by the number of mice necessary to demonstrate clear statistical associations based on prior work (n ≥ 5 injections per group)"，这是经验值，不是估算；对 `Fig. 5F-G` 的 n = 6 到 8 与 `Fig. 5I` 的 n = 5 到 6，也没有给出效应量假设。

### 突变负荷的差异被一段猜测性解释盖过去

`Fig. 4B` 比较 BRCA1 突变与校正 iPSC-MCs 在分化过程中累积的体细胞突变数，正文承认 D40 时两组都积累了"a considerable number of mutations"，随后写"which may be attributed to a screening mechanism that eliminates cells that have accumulated an excessive number of potentially harmful mutations, while cells having fewer mutation may more easily pass through various stages of differentiation and predominate in the final culture"。这段解释没有任何数据支持：既没有做分化细胞的克隆追踪，也没有测凋亡或增殖，更没有在 D20 与 D40 之间做时间序列的等位基因频率变化。突变调用本身也只在两株克隆上完成，去除胚系变异的做法是"removing any mutations found in the corresponding iPSC samples or with insufficient coverage"，但没有给覆盖度阈值与变异等位频率阈值。

### 不显著的比较被用来支持结论

`Fig. 1E` 的图注写"P values (left to right): P = 0.6046, P = 0.0379, and P = 0.0033"，三个比较里第一个是 P = 0.6046。正文用这张图论证"iPSC-MCs 在催乳素刺激下表达 β-casein，因此在功能上模拟了原代乳腺细胞"，而支撑这一句的应当是催乳素处理前后的配对比较（即 P = 0.0379 那一对），不是跨细胞类型的比较。同图 n 值也不齐：iPSCs 为 6，iPSC-MCs 与原代细胞各为 3。`Fig. 1H` 的图注直接标"NA, not available"，说明至少一个组的定量数据缺失，而正文仍写"Both iPSC-MCs and primary-MCs successfully formed ductal outgrowths"。

### 相关性分析的基因集不对称

`Fig. 2H` 的图注写"PCCs were measured between the iPSC-MCs-tumor and TCGA cancer samples. TPMs of all genes for iPSC-MCs-tumor and top expressed gene for TCGA cancer samples are used for analysis"。一侧用全基因表达谱，另一侧只用高表达基因，两侧的向量维度与基因集都不同，这样算出的相关系数会被"高表达基因更容易相关"这一技术效应推高。正文据此写"their transcriptomic profile was similar to primary breast tumors compared to other tumor types"，而 `Fig. 2H` 的比较对象是三十余种 TCGA 癌种，样本量与测序平台各异，没有做批次校正，也没有给出置信区间。

DeepSeek
