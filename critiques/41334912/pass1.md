# CHAF1A 泛素化与 GlcNAcylation 的交互调控 HIV-1 潜伏与再激活（*Journal of Virology*，2025）
证据基础：全文（*Journal of Virology*，2025；DOI: 10.1128/jvi.01518-25，PMC 正文 HTML）

## 第一遍：实验设计与统计

### 统计方法一节只写了一种检验，图里用了四种

`Statistical analysis` 一节全文是"The results of the experiments are presented as means ± standard errors of the means (SEM). Student's unpaired t-test was used to determine significance. P values are denoted in figures as ns: no significance, *: P < 0.05, **: P < 0.01, and ***: P < 0.001."。三句话覆盖了全篇。但 `Fig. 5C` 的图注写"Statistical significance was determined by one-way ANOVA"，`Fig. 6D` 写"statistical significance was determined by two-way ANOVA with Tukey's multiple comparison test"，`Rescue experiments with CHAF1A overexpression` 一节写"analyzed by one-way analysis of variance (ANOVA) followed by post hoc tests"。四套检验并存，而方法一节只承认非配对 t 检验。更关键的是没有一处说明生物学重复的次数：绝大多数 western blot 图注只描述处理条件（"J-Lat 10.6 cells were treated with PBS or 10 µM TFD for 48 h were harvested"），不写独立实验重复了几次、是否来自不同批次的细胞。

### TFD 的浓度在不同实验间相差二十倍，依据没有交代

筛选用"concentrations of 50 µM"，`Fig. 3E` 的免疫荧光用"TFD at 10 µM for 48 h"，`Fig. 3G` 与 `Fig. 3H` 用 10 µM，`Fig. 5H` 的剂量梯度是"0, 5, 10, and 20 µM"，qVOA 用"TFD (final concentrations 50 and 100 µM)"，rescue 实验用"DMSO or 20 µM TFD"。从 5 µM 到 100 µM，跨度二十倍，而全文没有一处说明这些浓度是如何选定的，也没有给出 TFD 在培养基中的稳定性或实际胞内浓度。这一点在解释"选择性"时尤其要紧：TFD 是胸苷类似物，被细胞摄取后会磷酸化并掺入 DNA，浓度越高，掺入导致的复制压力与 DNA 损伤越强。作者用 `Fig. 3F` 的细胞活力与 `Fig. S4` 的淋巴细胞系敏感性来论证治疗窗，却没有任何一项测量 DNA 掺入量、γH2AX 或细胞周期停滞。

### 细胞毒性的数字在正文与图注之间对不上

正文写"Cytotoxicity profiling revealed that TFD maintained >90% cell viability in primary human peripheral blood mononuclear cells (PBMCs) and cell lines (HEK293T and TZM-bl) at concentrations up to 200 µM"，紧接着写"However, we observed higher sensitivity in certain lymphocyte cell lines (Jurkat and J-Lat 10.6) at the highest doses up to 10 µM (Fig. S4C and D)"。而 `Fig. 3F` 的图注写"HEK293T cells maintained >80% viability at all concentrations. Data represent mean ± SEM from three independent experiments."。同一个指标在正文是"大于 90%"，在图注是"大于 80%"；正文说"up to 200 µM"，图注说"at all concentrations"而未给上限；正文又说 Jurkat 与 J-Lat 10.6 在"up to 10 µM"就出现更高敏感性——而这两种细胞恰恰是本文全部潜伏再激活实验的主力。若 10 µM 已接近其毒性拐点，`Fig. 5E` 用 5 到 20 µM 做出的"浓度依赖性再激活"就与毒性无法分开。

### 高通量筛选的图注把筛选写成了测序

`Fig. 3A` 的图注是"(A) Schematic representation of the high-throughput sequencing method."，而正文描述的是"we screened the US DRUG COLLECTION library using a green fluorescent protein (GFP)-CHAF1A fusion protein as an indicator. We constructed a pcDNA3.1-CFP plasmid as an internal reference to transfection control"。这是荧光筛选，不是测序；图注一句话就把实验类型说错了。筛选本身的报告也只有一句"After three rounds of screening, TFD was identified as a candidate drug that significantly degraded CHAF1A (Fig. S2; Fig. 3B)"，没有给库的化合物数量、每轮的命中数、Z′ 因子、板间变异或假阳性率。方法里给的是"the candidates of more than 50% degradation efficiency and less than 50% cell toxicity were calculated, analyzed, and picked up by normalizing with the negative control"，单一浓度 50 µM、单时间点 48 小时。

### 泛素化只看到"更多泛素"，没看到链型

`Fig. 3H` 的做法是"Immunoprecipitation with anti-CHAF1A antibody followed by Western blot with ubiquitin antibody"，`Fig. 2F` 的做法是在 PUGNAc 与 MG132 处理下检测 CHAF1A 上的泛素。这两张图能说明"TFD 使 CHAF1A 上的泛素信号增强"，但不能说明链型：K48 连接指向蛋白酶体降解，K63 连接指向信号转导，线性泛素链又是另一回事。全文没有用链特异抗体，也没有做体外泛素化反应（纯化 MIB1、E1、E2、泛素与 CHAF1A），因此"泛素化导致蛋白酶体降解"这一步依赖的是 MG132 的间接推断。`Fig. 4D` 的 Co-IP 是在 HEK293T 里共转染 CHAF1A-HA 与 MIB1-Flag 后做的，过表达体系中的相互作用不能排除桥接蛋白；缺一个用纯化蛋白做的体外结合实验。

### O-GlcNAc 的位点从未被定位

整篇的机制主张是"ubiquitination and O-GlcNAcylation ... compete for substrate occupancy"，即两种修饰争夺同一批位点。但全文没有做 CHAF1A 的 O-GlcNAc 位点质谱鉴定，没有把任何丝氨酸或苏氨酸突变为丙氨酸，也没有做过"位点突变后泛素化水平变化"的实验。可用的证据全部是整体水平：`Fig. 2C` 的 OGT/OGA 敲低改变 CHAF1A 总量，`Fig. 3G` 的 TFD 降低全局 O-GlcNAc，`Fig. 3I` 的 sWGA 富集显示 CHAF1A 的糖基化下降。这三项都停留在"同一蛋白上两种修饰此消彼长"的相关层面，而"竞争"是一个位点水平的结构命题。没有位点数据，"分子开关"这个比喻就只能算假说。

### 年龄分析里最关键的一组不显著

`Fig. 6` 的六个面板中，健康对照的三项都显著："CHAF1A expression was significantly higher in older individuals (over 60 years) than in younger counterparts (P = 0.0036; Fig. 6E)"、"OGA levels significantly declined with age (P = 1.4 × 10⁻⁵; Fig. 6F)"、相关"r = −0.78, P = 6.8 × 10⁻⁶"。到了 HIV 阳性组，正文自己写"While the trend for CHAF1A to increase with age was not statistically significant in this cohort (P = 0.44; Fig. 6J)"。摘要却写"CHAF1A expression increases with age in CD4+ T cells (>60 years), correlating with deeper proviral reservoirs"——在被研究的疾病人群里，这个趋势的 p 值是 0.44。而且"deeper proviral reservoirs"这件事全文没有任何测量：没有 IPDA、没有完整前病毒计数、没有 qVOA 的 IUPM，只有公共数据集 GSE178670 的转录组。

### 再激活的读数只有 GFP 与 RNA，没有病毒产出

`Fig. 5E` 的读数是"the percentage of GFP-positive cells was measured by flow cytometry"，`Fig. 6B` 的读数是"upregulated intracellular HIV-1 RNA"，qVOA 的读数是 TZM-bl 的 luciferase。这三者分别代表转录起始、胞内 RNA 累积与可诱导的感染性病毒，其中只有 qVOA 触及"shock and kill"真正需要的终点。全文没有测培养上清中的 p24、没有测病毒颗粒的感染性滴度、没有做"再激活后是否被免疫清除"的任何实验。对一个以"translational LRA"自我定位的研究，再激活的强度与病毒产出的关系是最需要交代的一环，而本文停在了 GFP 阳性率上。

### 蛋白半衰期与降解动力学没有测

`Fig. 3D` 与 `Fig. 5F` 都是固定时间点（48 小时或 24 小时）的 western blot，比较 TFD 处理组与对照组的 CHAF1A 条带深浅。这只能说明"处理后剩下的蛋白更少"，不能区分合成减少与降解加快。要支撑"促进降解"这一机制，标准做法是放线菌酮或放线菌素 D 追踪实验，给出 CHAF1A 的半衰期在处理前后的变化；本文没有做。`qPCR` 一节写"The identity of whether the TFD influences CHAF1A mRNA, HEK293T Cells treated with TFD for 48 h were collected"，句子本身没写完，也没有在结果里给出 CHAF1A mRNA 的定量——而这恰恰是区分转录调控与蛋白降解的关键。方法里给了 CHAF1A 的引物序列，说明实验可能做了，但结果图里找不到对应面板。

DeepSeek
