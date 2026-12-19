# m6A 结合蛋白 YTHDF1 抑制 EBV 复制并促进 EBV RNA 降解（*EMBO Reports*，2021）
证据基础：全文（*EMBO Reports*，2021；DOI: 10.15252/embr.202050128）

## 第一遍：研究方法与统计

### 几十个面板共用一种检验，每组三个重复
统计一节只有一句："Data were analyzed by two-tailed unpaired Student's t-test in R (v.3.3.0) and GraphPadPrism 8... All results were expressed as the mean SD from at least three independent experiments"。Fig 3 有 A 至 N 十四个面板，Fig 4 六个，Fig 5 八个，Fig 6 六个，Fig 7 九个，图注几乎逐条重复 "unpaired Student's t-test"。这意味着同一张图里针对同一批对照细胞的十余次比较没有做任何多重性控制，也没有对 siRNA 的两条序列（siY1-1、siY1-2）分别与合并做区分。生物学重复数固定为 3（部分为 4），在效应量较小或方差较大的面板上，n = 3 的非配对 t 检验对正态性假定很敏感，而全文没有报告正态性检验或非参数替代。另一处细节是，多个面板把对照组均值归一到 1 再对归一化值做 t 检验：归一步骤消除了对照组的均值变异却保留了其离散度，所得的 P 值偏乐观。

### 组织样本是 1 例非肿瘤对 2 例肿瘤，重复是技术性的
Results 开头列出 MeRIP-seq 的样品："one nontumor nasopharyngeal biopsy, two primary NPC biopsies, and two NPC patient-derived xenograft (PDX) tissues"。Fig 2D 的 MeRIP-qPCR 图注写 "The data represent the means SD of n = 3 technical replicates"，即同一份 RNA 做三次，而不是三个病人。以 1 例非肿瘤组织作对照去论证"NPC 中 EBV 转录本 m6A 修饰更高"，个体差异与取样部位差异无法与疾病状态分离；PDX 的两例（PDX-NPC04L、PDX-NPC03W）同样各算一个样本。全篇没有患者年龄、性别、分期、EBV DNA 载量或肿瘤细胞比例的任何描述。PDX 只写 "The NPC PDX tissues were EBER positive, CK14 positive, and CD19 negative"，这是身份描述而非纳入标准；两例 PDX 是否来自不同患者、传代次数多少，也未交代。以单例非肿瘤组织作分母，Fig EV1 中肿瘤组织修饰更高的判断无法与个体差异分开。

### 半衰期由两三个时间点拟合，衰减速率本身没有比较
"Measurement of mRNA stability" 写 C666 细胞在 ActD（5 μg/ml）后于 0、0.5、1 h 收样，CNE2EBV 于 0、0.5、1、2 h 收样；半衰期由 ln(C/C0) = −Kdecay·t 与 t1/2 = ln2/Kdecay 推出。两点确定一条直线，三点也只有两个自由度，没有给拟合优度、没有给半衰期的置信区间，更没有检验两组 Kdecay 是否不同（例如以时间为协变量的交互项检验）。Fig 5G、5H 的图注只列 n = 4 与 n = 3，没有任何 P 值或检验方法。以"YTHDF1 敲低延长半衰期"作为核心结论之一，这一层统计是全文最薄的。ActD 本身抑制全局转录并随时间产生毒性，1 至 2 小时的窗口虽短，仍可能把转录抑制后的间接稳定计入半衰期；改用 4SU 脉冲追踪会更硬。

### RNA-seq 的重复数与差异阈值都没有交代
"Next, RNA-seq was performed to determine the effect of YTHDF1 knockdown on the global EBV gene expression in acutely infected HK1 cells or CNE2EBV cells. The results indicated that the YTHDF1 knockdown upregulated most EBV genes' expression, including BZLF1 and BRLF1 (Dataset EV2)"。全文没有说明每个条件几个生物学重复、比对到 EBV 基因组的 reads 数、差异基因的 fold change 与 FDR 阈值，也没有给火山图或热图的统计口径。Fig 4E、4F 提到 "many cellular pathways related to viral replication were also affected by YTHDF1 knockdown (Appendix Fig S3A and B)"，同样没有给出富集分析的校正方式。EBV 只有约一百七十个基因，reads 又高度集中于裂解期高表达基因，缺阈值说明会让 "upregulated most EBV genes" 这一表述无法复核。若每个条件只有一次测序，所谓上调就只是相对丰度的描述，不能等同于统计显著。若要保留该结论，至少应给出每个条件的测序深度与 EBV reads 占比。

### RIP 富集倍数的算法与归一化需要交代
正文写 "YTHDF1 pull down yielded 19-fold and 93-fold enrichment of the BZLF1 and BRLF1 mRNAs in C666 cells and, likewise, 268-fold and 252-fold enrichment... in CNE2EBV cells"。图注说明算法为 "2−ΔCt of the RIP sample relative to the input sample"，且 "The mean of the fold enrichment by IgG was normalized to 1"。这带来两个问题：其一，2−ΔCt 是相对输入的比例，不是绝对富集，其数值高度依赖 IP 效率与输入比例（Methods 写 input 取 1%）；其二，把所有 IgG 组的均值归一到 1 之后，抗体组与 IgG 组不再是同一尺度上的独立测量，比值分布会被系统性放大。全文没有 RNase 处理对照、没有 EDTA 洗脱对照，也没有在同一份裂解液中同时检测 YTHDF1 的 IP 效率与 RNA 富集。更实际的问题是 19 倍与 268 倍相差一个数量级，作者没有解释这一差别来自细胞类型（C666 为 EBV 阳性淋巴母细胞样细胞、CNE2EBV 为上皮来源）还是来自 IP 批次。

### 敲低效率的验证只覆盖了部分靶点，读数的定义也有歧义
Methods 列出 "siRNA pools targeting METTL3, METTL14, WTAP, FTO, YTHDF1, YTHDF2, YTHDF3, and XRN1"，而 Fig 3A 的图注只写 "METTL3, METTL14, FTO, YTHDF1, YTHDF2, and YTHDF3"，ALKBH5 的效率在 Fig 3C 单独给出，WTAP 与 XRN1 则没有任何敲低验证；正文也从未报告 WTAP 的实验结果。此外，"EBV copies"由 BamHI-W 片段引物加 GAPDH 作参照扩增，BamHI-W 是每个基因组含多个拷贝的重复区，所得数值是相对量而非每细胞基因组数；HK1 感染实验用 MOI 1 000，而 Methods 自述该 MOI 下 GFP 阳性率只有 "about 10–20%"，在低基线上比较比值会放大相对差异。此外，qPCR 只用一个参照基因 GAPDH，而 EBV 感染与 NaB 处理都可能改变 GAPDH 表达，双参照或绝对定量会更稳。此外，"EBV copies"与"相对拷贝数"在正文中交替出现，两种口径下的倍数不能直接比较。

### 无法核实（需补充材料）

- 每个 MeRIP-seq 样品的重复数与 peak calling 的输入标准化方式；
- RNA-seq 的重复数、reads 数、fold change 与 FDR 阈值；
- Fig 5G、5H 半衰期拟合的 R²、置信区间与 Kdecay 比较的检验；
- WTAP、XRN1 的敲低效率验证；
- IP 效率、input 比例与 RNase/EDTA 对照；
- siRNA 两条序列各自与合并后的结果；
- 患者年龄、分期、EBV DNA 载量与肿瘤细胞比例；
- 细胞系的 STR 鉴定记录；
- 各面板比较的多重性校正方式；
- 4SU 标记 20 h 对细胞转录整体影响的评估。

DeepSeek
