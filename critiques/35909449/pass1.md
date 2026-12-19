# BDNF 缓解强迫症模型小鼠的小胶质细胞抑制与刻板行为（*Frontiers in Molecular Neuroscience*，2022）
证据基础：全文（*Frontiers in Molecular Neuroscience*，2022；DOI: 10.3389/fnmol.2022.926572，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 组化数据把切片当独立样本

"Immunofluorescence" 一节写 "five slices through the bilateral prelimbic cortex (PrL) of each animal were randomly selected"，Figure 2B 的图注写 "n = 3 or 4 mice; 3–5 brain slices were selected for each mouse"，而报告的检验是 "t27 = 7.331"、"t27 = 3.241"、"t27 = 2.336"——自由度 27 意味着参与统计的观测数约为 29 个，而独立动物只有 3 到 4 只。也就是说，每只小鼠贡献了 3–5 张切片，这些切片被当作彼此独立的样本进入 t 检验。同一只动物不同切片之间的差异（切片厚度、抗体渗透、成像焦面）远小于动物之间的差异，混在一起算会把标准误压低数倍，P 值随之被系统性放大。这在神经组化定量里是典型的伪重复，正确做法是以动物为单位先求均值，或用嵌套模型。

### 双光子只做组内前后比较，却用来支持组间差异

Figure 2E 的图注写 "paired t test, n = 3 mice, 2–3 cells per mouse, 7 cells in the control group, and 9 cells in the RU24969 group. Saline group: process volume change: P = 0.0530 > 0.05; motility index: P = 0.0959 > 0.05. RU24969 group: process volume change: P = 0.0034 < 0.01; motility index: P = 0.0012 < 0.01"。这是两组各自的"给药前 vs 给药后"配对检验。全文的核心判断是"RU24969 组的小胶质细胞运动性下降得比对照组更多"，这是一个组间差异问题，需要处理×时间的交互检验（如两因素重复测量方差分析），而文中给的是两个独立的组内 P 值。一组显著、另一组不显著，并不等于两组之间存在差异——这与"两个 P 值一大一小"的经典误用完全同型。此外，每组只有 3 只小鼠、7 与 9 个细胞，细胞来自同一只动物时同样不独立。

### 行为学缺少"运动量归一化"这一必需步骤

"Circling Behavior Test" 一节定义 "when the mouse completed a circling angle of 360°, this movement was recorded as one circle"，结果给出圈数与总时长。但同一批动物在旷场中的 "total distance of exercise was significantly higher in the RU24969 group than in the control group (Figure 1C)"，图注给出 241.4 ± 12.14 与 480.8 ± 18.45，约为两倍。在运动量翻倍的前提下，转圈次数与时长增加有很大一部分只是"动得多"的算术结果。要证明这是刻板行为而非活动量增加，至少应报告"单位距离内的转圈数"或"转圈时间占活动时间的比例"。文中没有做这个归一化，也没有讨论这一混杂。这一点直接关系到模型效度：RU24969 是 5-HT1A/1B 激动剂，其典型表型是血清素综合征（包括转圈、头部抽动、过度活动），把它整体称为"OCD 样行为"需要把刻板成分从活动量中分离出来。

### 统计口径含糊，多重比较未在方法中交代

"Statistical Analysis" 一节只写 "Student's t-test (unpaired t-test or paired t-test with Welch correction) or ANOVA"，"Welch correction" 通常用于非配对 t 检验，与"paired t-test"并列写在括号里，读者无法判断哪些比较用了哪一种。方差齐性与正态性检验没有提及。多重比较只在图注中出现（"one-way ANOVA followed by multiple comparisons with a Bonferroni correction"），而 Figure 1D、1E 在 9 个时间点上各做一次 t 检验（0.5、1、2、3、4、6、8、12、24 h），两个指标共 18 次比较，没有任何校正；Figure 4D、4E 的 5 个时间点用 ANOVA 加 Bonferroni，Figure 1 却不用，同一篇文章里两套标准。

### 各组样本量在同一篇里反复变化且未解释

"Animals" 一节写 "8–10 mice per group for the behavioral experiments, 3–4 mice per group for the immunofluorescence experiment, three mice per group for the two-photon experiment, four mice per group for real-time quantitative PCR, 10 mice per group for initial flow cytometry, and four mice per group for flow cytometry after rescue"。到了图注，Figure 1A 是 n = 10、Figure 1C 是 n = 9、Figure 1D 是 n = 11、Figure 4 是 n = 8、Figure 3B 是 n = 10、Figure 3C 是 n = 4、Figure 5B 是 n = 3、Figure 5C 是 n = 4。同一批行为实验出现 10、9、11 三个数，文中没有说明是剔除、追加还是分批进行；Figure 5B 的 n=3 又低于方法承诺的"3–4"。样本量的这种漂移会让读者无法判断每个结论的检验力，也无法复核。

### 剔除一个离群值的规则没有预先声明

Figure 3C 图注写 "n = 4 mice; one outlier was discarded from the IL-6 dataset"，随后 IL-6 的检验是 "t5 = 1.54, P = 0.1842"。剔除后自由度变成 5，说明该组只剩 3 个观测。离群值剔除本身可以是合理的，但必须事先声明判据（如 Grubbs 检验、>2 SD），并在方法中写明；本文既没有判据，也没有说明剔除前后结论是否改变。在 n=4 的组里剔除一个点，等于把 25% 的数据去掉，对 P 值的影响极大。

### 表达量绝对值在不同图之间相差一倍，未见批间归一

Figure 2B 的 Iba1 荧光强度是 "0.2636 ± 0.0007976 vs. 0.2058 ± 0.007571"，Figure 5B 的同类指标是 "0.1206 ± 0.001591 vs. 0.1391 ± 0.001328"。同一个"OD value"在两次实验里相差约一倍，而两图的对照组与处理组高低关系也不同（Figure 2 是处理组更低，Figure 5 是给药组更高）。这说明染色批次、成像激光功率或曝光时间在两次实验之间没有统一，文中也未做跨批归一（如以同一张片的白质背景或 DAPI 总量校正）。跨批比较的绝对值因此不可用，只能看组内相对关系，而作者在多处直接比较了不同图的数值。

### 无法核实（需补充材料）

切片层面与动物层面的方差分解；双光子成像时小鼠是否处于麻醉状态（microglial 过程运动对麻醉极度敏感，方法一节只写了颅窗手术用丙泊酚，未写成像时的状态）；"motility index" 与 "process volume" 的计算公式；流式细胞术的门控策略（CD45 高低、CD11b 阳性如何界定）；行为学评分是否盲法；随机化的具体方法；RU24969 组与对照组在体重、体温上的差异（血清素综合征常伴低体温，而低体温本身会降低小胶质细胞运动性）；icv 注射位点的组织学验证；BDNF 与海藻糖注射后脑内 BDNF 水平的实测值；Figure 1 各时点 t 检验的多重比较校正；离群值剔除的判据。

DeepSeek
