# Kindlin-2 缺失导致小鼠致死性肠梗阻（*Theranostics*，2020）
证据基础：全文（*Theranostics*，2020；DOI: 10.7150/thno.46553）

## 第一遍：研究方法与统计

### 统计段落写得比多数论文细，但图注没有兑现它

Methods 的 "Statistical Analysis" 是本文少见的完整段落：先 "evaluated whether the data were normally distributed"，再用 "Brown-Forsythe test ... to check for similar variances"，方差不齐或非正态时改用非参数检验，最后承诺 "The details of the statistical analysis applied in each experiment are presented in the corresponding figure legends"。但通读全篇，图注中给出检验名称的只有少数几处，多数只写 p 值（如 "p < 0.001"、"p<0.01"），既不说用了哪种检验，也不给每组 n。承诺与兑现之间的落差，使读者无法判断那些 p 值背后究竟是 t 检验、Mann-Whitney 还是方差分析。更实质的问题是浓度-反应数据：Fig. 6E、6F 的结论写成 "Jejunal rings from iKO mice showed a less sensitive response to Phe (3 μM vs. 300 nM, p<0.01) and Ach (3 μM vs. 1 μM, p<0.001)"，即用某一效应阈值对应的浓度做两组比较，而没有对整条曲线做非线性拟合，也就没有 pEC50 与 95% 置信区间。曲线整体平移与单点位移不是一回事，后者极易受某一个浓度点的影响。

### 体重曲线的两组方差差了一个数量级，n 只有 4

原文写 "At day 33, the weight of iKO mice was 33.1% less than that of the WT controls (19.2 ± 3.35 g vs. 28.7 ± 0.3 g, n = 4; p < 0.001)"。对照组标准差 0.3 g，相当于均值的百分之一；iKO 组 3.35 g，是均值的百分之十七。两组方差相差约一百二十倍，正是 Brown-Forsythe 应当报警的情形，而此处既未说明是否报警、也未说明改用了什么检验。n = 4 的样本量下，一个 p < 0.001 更可能来自对照组的异常整齐（四只小鼠体重几乎相同，本身需要解释是否同一窝、同一批次称量），而不是来自效应之大。Fig. 3A 展示的是从注射前到第 33 天的整条体重曲线，却只在一个时点给出均值与标准差；其余时点是否也存在同样的方差悬殊、是否也通过了方差齐性检验，读者无从判断。

### 生存数据只画了曲线，没有做任何生存分析

"At day 33 after the tamoxifen injections, the iKO mice began to die, and all iKO mice (n = 11) died before day 40. However, all WT mice survived normally (n = 10; Figure 3F)"。这里没有任何事件时间统计：没有 log-rank、没有中位生存期、没有风险比与置信区间，也没有说明死亡是被发现即记录还是每日定时观察。11 只对 10 只、全部事件、无删失，本来是最适合做精确 log-rank 的情形，却只以"全部死亡"与"全部存活"两句描述收尾。同一批动物还同时测了体重、摄食、粪便排出、收缩压与舒张压五项指标，均未做多重性校正。另有一处事件定义需要澄清：若小鼠在濒死前依伦理终点被处死，则"died"实际是"被处死"，事件性质改变，累计死亡率与生存时间都不能按自然死亡解读，而文中没有交代是否设置人道终点。

### 电镜与形态学的测量单元没有交代

"the longitudinal myofibrils of iKO smooth muscles became shorter than those of the WT mice (2.71 ± 0.57 μm vs. 13.96 ± 3.22 μm, p < 0.01; Figure 5A)"，肠平滑肌纤维直径写 "iKO mice, 37.48 ± 2.56 μm; WT mice, 52.76 ± 0.95 μm; p<0.01; Figure 5B"。两组标准差都异常小，尤以 WT 的 0.95 μm 为甚，提示每个基因型只取自极少数视野或极少数小鼠。文中没有写测量了多少根纤维、来自几只小鼠、每只小鼠取几个视野、测量者是否知晓基因型。血管壁层数"from 6 or 7 layers to no more than 3 layers"也是纯目测描述，没有分层计数与统计。TEM 方法只写 "cut into 1mm3 transverse and longitudinal ultrathin sections"，没有写每只动物取几块、每块切几张、每张拍几个视野；"almost all myofibrils were broken"属于总体判断，在无法盲法读片的前提下缺少可复核的判据。胚胎侧的血管壁层数（Fig. 2C）与成体侧的纤维直径（Fig. 5B）来自两个不同模型，两处形态定量因此不能互相佐证，而文中把它们并列写成同一条"结构崩解"的证据。

### 转录组只给了通路图，没有差异基因的门槛

RNA-seq 部分写 "RNA was extracted from sigmoid colonic SMCs obtained from iKO mice (n = 3) and WT mice (n = 3) at 8 weeks of age (following 2-week treatment with tamoxifen)"，结果只呈现 KEGG 富集（Fig. 7C、7D）与一张热图（Fig. 7E），没有差异基因数目、没有筛选阈值（fold change 与 FDR）、没有测序深度与比对率、没有原始数据登记号。更关键的是取材对象：iKO 结肠平滑肌此时已出现细胞数量下降与凋亡（Fig. 4B），组织里平滑肌占比本身在变，表达谱的差异可以完全由细胞组成改变产生，而作者把它读成"Kindlin-2 调控 Stim1 与 S100A14 转录"。时间点也对不齐：RNA-seq 取材于"2 周他莫昔芬后"，而 IHC 用 4 周、TEM 用 5 周、血压用 3 周，各图对应的病程阶段不同，转录组层面的改变与后期结构崩塌之间隔着数周，无法直接对应。

### 钙成像的单位与量化方式都需要重写

Methods 写 "Mouse PVSMC were loaded with 4 mM Fluo3-AM"，常规用量在微摩尔级；"At about 60 seconds, 100 mM Angiotensin (sigma A9525) was immediately injected"，血管紧张素 II 的常用刺激浓度在纳摩尔至微摩尔级。两处单位若照字面执行，细胞会因高钾式去极化或渗透压而死亡。量化只写 "The equation Fe /F0 was used to express the relative level of intracellular calcium"，没有双波长比值、没有 Rmax/Rmin 校准，因此无法区分"钙内流减少"与"染料负载量或细胞体积改变"。"at least 20 different cells in the dishes was acquired each time"是统计单元，但既无独立细胞批次数，也无小鼠只数。Fig. 7A、7B 只呈现注射后一段曲线，没有基线期长度、没有峰值后的恢复相，也没有给出每一组的细胞数与独立制备次数，因此 "Kindlin-2 depletion decreased the Ca2+ influx" 是一个没有浓度梯度支撑的定性判断。钙信号与收缩之间也缺一次同源配对：同一只小鼠的主动脉环张力与同一批细胞的钙曲线从未并列呈现，两套读数分别来自不同动物、不同批次。

### 无法核实（需补充材料）

各图每组小鼠只数与独立实验次数；体重曲线的称量批次与方差检验结果；生存观察的记录方式与 log-rank 结果；电镜测量根数、视野数与盲法；RNA-seq 的差异基因表、阈值与原始数据登记号；钙成像的实际染料与配体浓度；myograph 的环数、内皮完整性验证与归一化方式——所据文本均未提供，本批判无法核实。

DeepSeek
