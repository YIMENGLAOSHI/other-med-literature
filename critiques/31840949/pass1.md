# 食蟹猴急性低压低氧脑损伤模型与两种神经保护甾体的转录组药理学（*Zoological Research*，2020）
证据基础：全文（*Zoological Research*，2020；DOI: 10.24272/j.issn.2095-8137.2020.012，PMC 正文 HTML）

## 第一遍：研究方法与统计

### "randomly divided" 之后再无一句随机化细节

正文中（未标小节名）写 "Twenty-four male cynomolgus monkeys (6.0–6.5 years old, 6.8–7.5 kg) were obtained from Gaoyao Kangda Laboratory Animals Science & Technology Co., Ltd"，随后是 "monkeys were randomly divided into four groups, each containing six individuals"。这是全文唯一的分配说明：没有随机数表、没有分层因素（体重跨度 6.8–7.5 kg，接近 10% 的个体差异，而脑含水量组间差只有 0.55 个百分点）、没有说明分配是否在称重与基线行为筛查之后进行。更关键的是，四组之间不止"给药"一个差别：NN 组留在 320 m 的常氧环境，另三组进入低压舱；NN 组 "were also sacrificed after 3 d in the NN environment"，而 HH 组是在 "After 48 h at a simulated altitude of 7 500 m" 后处死。两组的饲养时长、处死时点、所处物理空间都不同，脑转录组的组间差异因此混入了时相与场所两个变量。灵长类实验的样本量受伦理与成本硬约束，n=6 本身可以接受，但 n=6 之下还叠加未说明的分配方法与未控制的时相差异，效应量的可解释性就被削弱了。

### 行为评分：方法说 Kruskal-Wallis，结果报 ANOVA

正文中（未标小节名）的统计段写 "Behavioral impairment scores were analyzed using the Kruskal-Wallis test"，而同段前一句又写 "Most data, including brain water content and number of injured neurons, were analyzed using Student's t-test or one-way analysis of variance (ANOVA) with Dunnett's post-hoc test"。到了结果，"this was significantly lower than the scores of untreated HH monkeys (ANOVA P<0.05,Figure 1D)" 用的是 ANOVA，与统计段自述的秩检验不符。这不是措辞出入：评分是 0–18 的定序量表，四组各 6 例，Kruskal-Wallis 之后需要 Dunn 或 Conover 之类的成对检验，而文中既没有报 H 统计量，也没有报成对比较的具体 P 值，只给了一个 "P<0.05"。此外评分区间本身已经重叠："the HH monkeys scored between 14 (i. e., could not stand or sit for long) and 18 (i. e., no movement)"，而 "PROG and TRIOL-treated HH monkeys scored between 10 (i. e., able to stand spontaneously) and 14"，两组在 14 分处相接。也就是说至少有一只给药猴与最轻的未给药猴得分相同，这一点在正文里没有被提及，"partially restore motor coordination" 的"部分"究竟覆盖多少个体，读者无法从文中判断。

### 0.55 个百分点的脑含水量差值承担了"脑水肿"的全部重量

脑含水量的核心数字是 "brain water content was significantly higher in the HH group (76.71%±0.30%) than in the NN group (76.16%±0.26%) (ANOVA P<0.01,Figure 1E)"。差值 0.55 个百分点，两组标准差 0.26–0.30，n=6。这个量级在统计上可以显著，但作为"severe cerebral edema"的量化依据偏薄：人类 HACE 的脑含水量变化通常以数个百分点计，而本文摘要写的是 "developed human-like HH syndrome involving severe brain injury"。方法段写 "The left hemispheres were then placed in an electric thermostatic oven at 60 °C and weighed repeatedly every day until reaching a constant value (dry weight)"，60 ℃ 是偏低的热风干燥温度，常规脑含水量测定用 100–105 ℃，60 ℃ 下结合水未必完全蒸出，残余水分会同时抬高两组的读数并把组间差压缩。文中也没有交代"constant value"的判据（连续两次称重差小于多少毫克），而分母用的是湿重，昼夜称重过程中若样本回潮，误差方向不可控。

### Nissl 计数缺采样方案，"21.1%" 的分母未定义

结果给出 "The proportion of injured neurons in the HH group was 21.1%, significantly higher than that in the NN group (1.4%) (ANOVA P<10–3)"，给药组回落到 7.5% 与 6.7%。方法段对 Nissl 只写到染色与判读标准——"injured neurons were characterized by dark staining, condensed nuclei, shrunken cell bodies, or weak staining with irregular shapes"——没有写每只动物取几张切片、切片间隔多少、额叶皮层取几个视野、每个视野计数多少细胞、"proportion"的分母是全部有核细胞还是存活神经元。TEM 部分明确写了 "The experimental procedures for TEM were completed in a double-blind manner"，行为评分也写了盲法，唯独定量性最强的 Nissl 计数没有盲法说明。当判读标准是"深染、核固缩、胞体皱缩、染色变淡、形态不规则"这类半定量特征时，无盲法与无采样方案叠加，21.1% 与 1.4% 之间的差距里有多少来自切片选择，无从评估。

### 药物效应与测序批次完全重合，且没有溶媒对照

这是本文最硬的一处设计问题。正文中（未标小节名）自陈 "For WBCs, the sequencing of the HH and drug-treated groups was not performed in the same batch"，处理办法是 "the stage A DEGs between the HH and drug-treated groups were likely a reflection of batch effects rather than drug-specific effects, and were thus excluded from subsequent analyses"。问题在于：批次与分组是同一件事，不只是 stage A。既然 HH 组与两个给药组分别在不同批次测序，那么 stage D 与 stage F 的"给药组 vs 未给药组"差异同样与批次完全共线，删掉 stage A 并不能把混淆从 D、F 中移除，只能证明"作者知道有批次"。作者用 stage A 作阴性参照的思路（给药前取样、理应无差异）本身是对的，但那恰恰说明这批数据里确实存在可测的批次差异，而 D、F 两组没有可用的内部参照。

第二重缺口是没有溶媒对照。HH 组未接受任何注射，而 PROG 组肌注 15 mg/kg、TRIOL 组静注 10 mg/kg 外加 "extended-release intramuscular injection of TRIOL (30 mg/kg)"，溶媒含 "20% hydroxypropyl-β-cyclodextrin (HP-β-CD)"、12% 甘油与 0.19% CMC-Na。HP-β-CD 是已知能改变脂质代谢与膜转运的辅料，且 TRIOL 组接受的是静脉加肌注双路径、PROG 组只有肌注，注射应激、辅料暴露、操作次数三者都与 HH 组不同。四组里缺一个"HH+溶媒"组，使"药物特异性"与"注射/辅料效应"无法分离。这一点在讨论部分未被提及。

### SRG/WRG/NRG 三分法很大程度上是分类规则的产物

作者把 HH 差异基因按"给药后是否回到 NN 水平"分成三类，得到 "50.67% and 48.09%" 的 SRG、"31.52% and 29.45%" 的 WRG、"17.15% and 20.82%" 的 NRG，并据此写 "the abnormal expression levels of most HH-induced DEGs were completely or partially restored by PROG (82.19%) or TRIOL (77.54%)"。分类规则是两次成对检验的组合（HH vs drug 显著、NN vs drug 不显著即判为 SRG），而在 n=5–6、近三千个基因、阈值为 FDR<0.05 的条件下，一个真实无效的基因落在"两次检验一显著一不显著"区间的概率并不低，这部分会被系统性地记为 SRG。文中没有给出零假设下的期望比例，也没有对"恢复比例是否高于随机"做检验，因此 82.19% 这个数字主要是定义的结果，而不是独立证据。

算术上也留了缺口：50.67+31.52+17.15=99.34，48.09+29.45+20.82=98.36，两个残缺的 100% 说明还有未被归类的基因（正文提到还有一类 "drug-induced DEG"），但三类比例被并列呈现，读者容易误以为三分法穷尽了全部。同类缺口还有一处：正文写 "We identified 134 DEGs induced by PROG in stages D (70 DEGs) and F (72 DEGs)"，70+72=142 与 134 不等；TRIOL 的 "1 676 DEGs during stages D (195 DEGs) and F (1 605 DEGs)"，195+1,605=1,800 与 1,676 也不等。两个差数应当来自 D 与 F 的重叠基因，但文中一次也没有说明。

### 假阳性校验用的伪组没有检验力

方法段描述的自检是 "For WBC samples, three pseudo groups were generated, each consisting of two samples randomly chosen from stage A, stage D, and stage F, respectively" 与 "For brain samples, two pseudo groups were generated, each consisting of three samples randomly chosen"，结论是 "no DEGs were identified between pseudo groups for WBCs and brain tissue, confirming the robustness of our strategy and reliability of our results"。每组 2–3 例的 DESeq2 比较几乎没有检验力，任何方法在这种样本量下都会得到"无差异"，因此这个阴性结果不能区分"策略稳健"与"样本太少"，把它写成 "confirming the robustness" 是过度解读。同一段里 "5 174 DEGs across all comparisons (ranging from 0–3 864 for different comparisons)" 中的那个 0 也值得追问：六个时相两两比较，竟有一对完全没有差异基因，是哪一对、为何如此，正文未交代。

### 钙成像在鼠神经元上完成，剂量与例数都缺

TRIOL 的机制终点是 "we measured glutamate-induced [Ca2+]i in primary rat cortical neurons with and without TRIOL treatment"，结论是 "supplementation with TRIOL decreased these glutamate-induced effects in a dose-dependent fashion (Figure 4F)"。方法段只写 "at least 10 randomly selected neurons on every slide were scanned continuously at 6 s intervals"，没有写独立的神经元培养批次数、每批的盖玻片数、TRIOL 的几个浓度分别是多少、每个浓度几个视野。以"每张片至少 10 个神经元"作为重复单位，把同批培养的神经元当作独立样本，会严重低估变异。全文用大鼠原代皮层神经元的数据去支撑食蟹猴全脑保护的机制主张，跨物种、跨制备（体外急性给药 vs 体内 48 h 给药）的跳跃在文中没有过渡说明。

### 无法核实（需补充材料）

随机化的具体实施与是否分层；四组的基线体重、摄食与行为数据；Nissl 计数的切片数、视野数、分母定义与判读者盲法；脑含水量"恒重"的判据与烘干温度选择的依据；是否存在 HH+溶媒对照组；测序批次与分组的具体对应关系以及是否做过 ComBat 之类的批次校正；D 期与 F 期给药相关 DEG 的重叠基因数；伪组自检的检验力评估；[Ca2+]i 实验的 TRIOL 浓度梯度、独立培养批次数与统计方法；PROG 与 TRIOL 在猴体内的药代参数与脑内暴露；死亡与剔除动物的完整清单（正文只提到两例 RNA 质量问题的剔除）；文内引用标记在抽取文本中全部缺失，无法判断具体论断对应哪条文献，这一点很可能是文本抽取所致而非作者疏漏。

DeepSeek
