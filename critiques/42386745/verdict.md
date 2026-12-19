# 甲病毒 M1 经非结构蛋白 NSP2 破坏骨肉瘤中超级增强子驱动的致癌转录（*Nature Communications*，2026）
证据基础：全文（*Nature Communications*，2026；DOI: 10.1038/s41467-026-75013-9，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **全文没有统计方法节，最关键的敏感性数据只有两个实验批次，而"骨肉瘤更敏感"这一核心比较是跨数据集做的 t 检验（第一遍发现，最要害）**：Methods 里没有任何统计小节，检验信息散落在各图图注，多重比较校正、正态性与方差齐性、统计软件版本全部缺席。Fig. 1e 的分母写 "n = 2 independent experimental batches for each condition, each batch including three biologically independent samples"——两批次里每批三个孔共享同一批病毒、同一块板，真正的独立单位是批次，而批次只有两个。Fig. 1f 更关键：它把 11 株骨肉瘤细胞系与来自"a previously published pan-cancer dataset"的 70 株其他肿瘤细胞系直接放在一起，用 "two-tailed unpaired Student's t test" 比较，既跨了数据集与批次，又把细胞系当成 81 个独立个体。以 70 对 11 的悬殊样本量做 t 检验，即使真实分布接近也容易得到显著，而"骨肉瘤细胞对 M1 更敏感"这一句是全文所有后续机制的起点。

2. **K63 泛素链与蛋白酶体降解在生化上不自洽，而 NSP2 与 RPB1 的结合只有共沉淀（第二遍发现）**：摘要写 "triggers K63-linked ubiquitination and degradation of RPB1"，Fig. 6d 用七个赖氨酸突变体定位到 K63 链，Fig. 6b 用 MG-132 阻断降解、NH4Cl 无效。问题在于 K63 链通常作为信号支架（DNA 损伤应答、NF-κB、自噬），介导蛋白酶体降解的是 K48 链；若真的只有 K63 链，MG-132 就不该阻断降解。作者没有讨论这一矛盾，也没有做 K48R/K63R 双突变或链特异性去泛素化酶的处理。机制的另一端，NSP2 与 RPB1 的证据只有 IP-MS（Fig. 7a）与双向共沉淀（Fig. 7c），没有体外纯化蛋白结合、没有截短体定位结构域、也没有用作者自己在正文提到的 NLS1/NLS2 做核定位突变体——而后者是一次转染就能完成的实验，且能直接证明结合发生在核内。

3. **报告层面：图注的"These data"覆盖不到全部子图，关键公式因上标丢失而失真，伦理豁免的理由句缺了宾语（第三遍发现）**：Fig. 1 图注以 "These data were analyzed by two-way ANOVA (b), one-way ANOVA (c), and two-tailed unpaired Student's t test (d,f)" 收尾，只覆盖 b、c、d、f，a、e、g 都没有检验说明，而 g 是跨 13 个瘤种的比较。肿瘤体积公式写作 "V = W1 × W22/2"，正确应为 W1 × W2²/2；病毒剂量 "4 × 10⁷ CCID50" 在另一处被展平为 "4 × 107"；体外用 MOI、体内用 CCID50，两种滴度单位全文没有给出换算。伦理一侧，知情同意豁免的整句是 "The requirement for informed consent was waived because this retrospective study used archived and did not involve additional intervention, risk, cost, or impact on patient treatment"——"used archived" 之后缺宾语，而这是全文唯一交代豁免理由的地方。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**，如需引用，只能这样写：在 U2-OS 与 SJSA-1 等骨肉瘤细胞中，M1 病毒感染 12 小时内伴随 RPB1（POLR2A）蛋白下降、H3K27ac 在超级增强子区域信号减弱、超级增强子相关基因转录下调，而 POLR2A mRNA 不变、MG-132 可阻断该蛋白下降；单独表达病毒非结构蛋白 NSP2 即可重现 RPB1 下降与超级增强子相关转录的下调，且该效应依赖 CUL2、RBX1 与 ELOC。在 BALB/c 裸鼠胫骨原位 SJSA-1 模型中，连续 14 天尾静脉注射 M1 可抑制肿瘤生长并减少肺转移结节。"M1 通过 NSP2 招募 CUL2-RBX1-ELOC 使 RPB1 发生 K63 泛素化并降解"这一句应表述为"与 K63 连接泛素化增加及蛋白酶体依赖性降解相关"，不宜写成已阐明的生化机制。

理由：本文有若干处做得相当扎实。时间轴设计是本批中较严谨的一例——RNA-seq 取 6、12、24 小时，ChIP-seq 与蛋白组取 12 小时，正好落在细胞死亡之前的窗口，这使"转录抑制先于死亡"这一时序判断有了依据。还原实验的层次也完整：从全病毒（Fig. 4）到单一病毒蛋白 NSP2（Fig. 7b–e）、再到 CUL2/RBX1/ELOC 逐个敲低（Fig. 6f–i）、再加 neddylation 抑制剂 MLN4924 的通路级阻断（Fig. 6e），四层相互印证；同源模型 K7M2/BALB/c 补上了裸鼠所缺的免疫环节；数据可得性给了两个 GEO 编号加一个 ProteomeXchange 编号，源数据随文。给"中"而非"高"，原因是两处硬伤：核心敏感性比较的分母与统计方式不足以支撑"骨肉瘤更敏感"这一立论，而机制的最后一环（K63 链导致蛋白酶体降解、NSP2 直接结合 RPB1）在生化上尚不自洽且缺直接结合证据。之所以不是"低"，是因为 RPB1 下降、H3K27ac 在超级增强子区减弱、NSP2 单独表达即可重现这三条观察有多重独立读数，且它们并不依赖那两处有问题的统计。

**无法核实清单**

- 每个条件的独立实验批次与"至少三次独立实验"的具体含义；多重比较校正；统计软件与版本
- Fig. 1f 中 70 株非骨肉瘤细胞系的来源数据集、检测时点与病毒批次
- Fig. 1g 跨 13 个瘤种比较所用的检验与每瘤种细胞系数
- Fig. 3e 的相关系数 r 与 P 值
- Fig. 5f 的 RPB1 高低判定阈值、两组例数、log-rank P 值与多变量分析；患者队列性别构成在两组间的分布
- ROSE 的 stitching 距离与背景、ChIP-seq peak calling 参数、GSEA 的基因集库与置换次数、差异表达阈值
- RPB1 泛素链的连接类型是否只有 K63（是否为混合链）；K48R/K63R 双突变或链特异性去泛素化酶的结果
- NSP2 与 RPB1 的直接结合证据；NSP2 NLS 突变体的表型
- 紫外线灭活病毒是否能同样引起 RPB1 降解
- 动物实验的随机化方式、盲法与样本量依据
- CCID50 与 PFU 的换算关系；细胞系的 STR 与支原体检测记录
- `## Competing interests` 被截断的完整内容与股权关系性质

**最关键的三条修改建议**

1. 重做"骨肉瘤更敏感"这一比较：把 11 株骨肉瘤与对照细胞系放在同一批实验中、同一批病毒、同一天用同一批板测存活率，以细胞系为观测单位、以批次为随机效应做混合模型；若必须使用历史数据集里的 70 株，则需说明其检测条件并做批次校正（如 ComBat 或把数据集作为协变量），并报告效应量（例如各瘤种 EC50 的中位数与四分位距）而不只是 P 值。同时把 Fig. 1e 的 n 从"2 个批次"提高到至少 3 个独立批次。

2. 解决 K63 与蛋白酶体降解之间的矛盾：补 K48R、K63R 及双突变体的降解实验，或用 AMSH（K63 链特异）与 OTUB1（K48 链特异）处理后再看 RPB1 是否被稳定；同时补 NSP2 与 RPB1 的直接结合证据（体外 pull-down 或 BLI/SPR）与 NSP2 截短体、NLS 突变体的功能实验。若 K63 链只是伴随修饰，摘要与讨论中 "K63-linked ubiquitination and degradation" 应改为 "ubiquitination and proteasomal degradation, with increased K63 linkages"。

3. 补齐报告项：在 Methods 中新增一节统计与重复性（软件版本、每类实验的独立次数、随机化与盲法、样本量依据）；修正肿瘤体积公式与全部上标；为 Fig. 1 的 a、e、g 与 Fig. 3e 补上检验与相关系数；补全伦理豁免句的宾语与 `## Competing interests` 的完整披露，并在正文中说明病毒制备与疗效判读是否由独立于资助方的人员完成。

DeepSeek
