# CHAF1A 泛素化与 GlcNAcylation 的交互调控 HIV-1 潜伏与再激活（*Journal of Virology*，2025）
证据基础：全文（*Journal of Virology*，2025；DOI: 10.1128/jvi.01518-25，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 摘要里的"储存库更深"没有任何测量支撑

摘要原句是"CHAF1A expression increases with age in CD4+ T cells (>60 years), correlating with deeper proviral reservoirs"。全文与"储存库大小"直接相关的数据只有公共数据集 GSE178670 的 CD4+ T 细胞转录组，而这个数据集没有任何前病毒定量、没有 IPDA（完整前病毒 DNA 检测）、没有 qVOA 的 IUPM。也就是说，"correlating with deeper proviral reservoirs"所依赖的第二个变量从未被测量过。引言为了铺垫年龄议题引用了"older individuals exhibit larger or deeper latent reservoirs, delayed viral rebound post-ART interruption"，那是既有文献的结论，不是本文的发现；摘要把它写成了本文的观察。这一句是整篇最需要撤回的表述。

### 疾病人群里唯一不显著的比较，被摘要写成了阳性结果

`Fig. 6` 的六个面板有三项显著（健康对照的 CHAF1A、健康对照的 OGA、健康对照的相关性），两项显著（HIV 组的 OGA、HIV 组的相关性），一项不显著（HIV 组的 CHAF1A，P = 0.44）。讨论写"older individuals (≥60 years) exhibit larger HIV-1 reservoirs and delayed viral rebound post-ART"，讨论另一处写"The inverse correlation between CHAF1A and OGA levels in aging CD4+ T cells suggests that age-associated declines in OGA activity enhance O-GlcNAcylation-driven CHAF1A stabilization"，两处都把结论推到人群层面。可 HIV 阳性组里 CHAF1A 随年龄上升的趋势 p = 0.44，而本文的全部临床叙事都建立在这群人身上。同时年龄阈值在全篇有"over 60 years"（结果）、">60 years"（摘要）、"≥60 years"（讨论）三种写法，边界人群是否计入不明。

### 只有一个位点的机制主张，缺位点证据

"compete for substrate occupancy"这句话在引言里出现，在讨论里被展开成"O-GlcNAcylation stabilizes CHAF1A by competitively blocking ubiquitination"。支持它的实验是：OGT 敲低降低 CHAF1A（`Fig. 2C`）、OGA 敲低升高 CHAF1A（`Fig. 2C`）、PUGNAc 升高 CHAF1A（`Fig. 2G`）、TFD 降低 CHAF1A 糖基化并增加其泛素化（`Fig. 3H-I`）。这四组数据合起来能说明两种修饰与蛋白丰度同向变化，但"竞争"要求两件事：其一，两种修饰落在同一残基或邻近残基；其二，去掉糖基化会释放出可被泛素化的位点。本文两者都没有做。缺的实验很明确：CHAF1A 的 O-GlcNAc 位点质谱、位点突变（S/T→A）后泛素化与半衰期的变化、以及 MIB1 识别的赖氨酸与糖基化位点的空间关系。

### TFD 是核苷类似物，它的"特异性"没有被排除

讨论写"TFD's specificity for O-GlcNAcylation pathways minimizes off-target toxicity—a critical limitation of current LRAs"，这句话需要两组证据：TFD 不掺入 DNA，或掺入量与观察到的效应无关；以及 TFD 的再激活效应在 CHAF1A 缺失后消失（上位性实验）。第一组完全没有；第二组只有 `Fig. S6D` 的一个 rescue："CHAF1A rescue experiments in TZM-BL cells showed that CHAF1A overexpression completely reversed trifluorothymidine-induced viral reactivation"。TZM-bl 是整合了 HIV-1 LTR-luciferase 的 HeLa 衍生细胞，不是潜伏模型，其"再激活"由 Tat 转染驱动；在这个体系里过表达 CHAF1A 能压住荧光素酶信号，说明 CHAF1A 能抑制 LTR，但不能说明 TFD 的效应特异地经过 CHAF1A。真正干净的做法是在 CHAF1A 敲除的 J-Lat 10.6 里看 TFD 是否还有额外效应，而 CHAF1A 敲除株本文并未构建（讨论里用的是"previous work has demonstrated that knockout of CHAF1A effectively reactivates latent HIV-1"，即他人工作）。

### 全局 O-GlcNAc 被拉低，单一底物的归因无从谈起

`Fig. 3G` 的 CTD110.6 印迹显示 TFD 处理后整体 O-GlcNAc 信号明显下降，`Fig. 5G` 显示 OSMI-4 也使之下降。O-GlcNAc 修饰在核内涉及数百到上千个蛋白，包括转录因子、RNA 聚合酶 II 的 CTD、组蛋白 chaperone 与表观调控因子。把整体糖基化拉低之后观察到的 HIV 再激活，可能经过其中任何一条通路。本文用的对照是转录组（`Fig. S6C`："no significant changes in the expression of key HIV latency regulators such as BRD4 and NF-κB"），但 mRNA 不变不等于蛋白活性不变；BRD4 与 NF-κB 的活性主要受磷酸化、乙酰化与降解调控，而 O-GlcNAc 恰恰能调控这三者。要排除旁路，需要至少一个"CHAF1A 缺失后 TFD 不再增加再激活"的实验。

### 原代细胞实验的样本量与供者信息都太少

`Fig. 6B` 写"The corresponding statistical results were presented with three individual donors"，`Fig. 6D` 写"Quantification of HIV-1 reactivation by luciferase assay in samples from five donors"。三个供者的静息 CD4+ T 细胞、五个供者的血与直肠样本，是做 LRA 评价的全部临床材料。方法写"The HIV-1-infected donors, who had undergone cART with undetectable HIV-1 viral loads in plasma (fewer than 50 copies/ml) for more than 6 months, were recruited for our study by the Department of Infectious Diseases in Guangzhou 8th People's Hospital"，没有给年龄、CD4 计数、感染年限、ART 方案。而本文的核心卖点是"aging populations"，如果这八个供者里没有一位超过 60 岁，`Fig. 6B` 与 `Fig. 6D` 就无法支持"TFD 对老年储存库有效"。

### qVOA 的对照设置偏弱，且药物浓度远离临床暴露

`TZM-bl qVOA` 一节写"PBMCs or rectal cells were seeded at 1 × 105 to 2 × 105 per well ... treated with TFD (final concentrations 50 and 100 µM) and Dynabeads CD3/CD28 (12.5 µL per million cells). Cells were cultured for 5 days"，对照是"Controls received vehicle only"。阳性对照是 CD3/CD28 磁珠，这没问题；缺的是"最大程度再激活"的联合阳性对照（如 PMA/离子霉素或 SAHA 加 CD3/CD28），因此无法判断 TFD 的再激活是"部分"还是"接近最大"。更要紧的是浓度：50 与 100 µM 远高于 trifluridine 口服或静脉给药后能达到的血浆峰浓度（该药在肿瘤适应症中通常以 trifluridine/tipiracil 复方口服，暴露量以母药计很低）。`Fig. 6D` 里 TFD50 与 TFD100 都显示了效应，但这两个浓度在体内是否可达，正文没有一句讨论；而讨论里恰恰写"clinical literature shows that TFD is already safely used in systemic cancer treatment regimens, where appropriate dosing and scheduling successfully mitigate toxicity"，用复方口服的临床安全性为 100 µM 的体外浓度背书。

### MIB1 的催化活性是否必需，没有被检验

`Inhibiting OGT or overexpressing OGA` 与 `The E3 ubiquitin ligase MIB1` 两节把 MIB1 定为责任连接酶，证据链是：UbiBrowser 预测、siRNA 筛选（`Fig. 4B`）、过表达促降解（`Fig. 4C`）、Co-IP 结合（`Fig. 4D`）、sgMIB1 敲除使 TFD 效应基本消失（`Fig. 4E`）。这条链在"哪个蛋白参与"这一层是完整的，但在"这个蛋白的酶活性是否必需"这一层是空的。MIB1 敲除是全蛋白缺失，缺失会同时去掉它的支架功能；若换用催化失活的 MIB1（RING 结构域半胱氨酸突变）做 rescue，而 TFD 效应不恢复，才能把"泛素连接酶活性"钉死。另外 `Fig. 4B` 的 siRNA 筛选只报了五个候选，图注列出"siITCH, siMDM2, siFBW7, siNEDD4, and siMIB1"，敲低效率除 MIB1 外都没有 western 佐证；正文写"While NEDD4 knockdown modestly attenuated CHAF1A protein levels, MIB1 silencing nearly abolished it"，attenuate 的方向与"敲低连接酶应当稳定底物"的预期相反，句子读起来自相矛盾。

### 结论的口气超出了单一细胞模型能承载的范围

讨论写"This PTM crosstalk not only elucidates a nutrient-sensitive 'molecular switch' controlling latency but also positions CHAF1A as a dynamic therapeutic node amenable to pharmacological intervention"，结论段写"our work not only uncovers a novel mechanism of HIV latency reversal but also provides a compelling rationale for further exploring TFD as an LRA, especially for targeting tissue-based reservoirs"。实验主体是 J-Lat 10.6（Jurkat 衍生的单拷贝 GFP 报告株）、HEK293T 与 TZM-bl，加上八个供者的原代细胞。J-Lat 10.6 对 LRA 的敏感性与原代静息 CD4+ T 细胞差别很大，这是领域内公认的模型局限，而全文没有一句话讨论这一点。用这样一个体系支撑"precision modulation"与"functional cures"的措辞，需要更明确的边界声明。

DeepSeek
