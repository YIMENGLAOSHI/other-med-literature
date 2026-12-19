# Hsa_circ_0002496 经 miR-433-3p/YWHAZ 级联促进乳腺癌细胞生长、血管生成与干性（*Thoracic Cancer*，2023）
证据基础：全文（*Thoracic Cancer*，2023；DOI: 10.1111/1759-7714.14806，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 50 对组织的来源、"正常对照"是什么，全文没有交代

`Patients and tissue samples` 写收集了乳腺癌组织与"normal controls"，结果部分写"Circ_0002496 expression was enhanced in primary tumors (N = 50/group)"，临床相关性分析又写"patients with BC included I, IIII and III periods"（16 例Ⅰ期、21 例Ⅱ期、13 例Ⅲ期，合计 50）。

三个问题叠在一起：其一，"normal controls"是癌旁组织、还是良性病变、还是其他来源，一句未写；其二，若为癌旁组织，则同一患者的癌与癌旁是配对数据，应当用配对检验，而方法只写"Student's t-test"；其三，只报告了分期分布，没有 ER、PR、HER2、Ki-67、淋巴结状态，也没有任何随访与生存分析。一篇以"circRNA 在乳腺癌中高表达"为起点的论文，若不能说明对照组织的性质，其"高表达"这一最基本的结果就无法被评估。

同一段写"patients with BC included I, IIII and III periods"——"IIII"不是一个分期，读者需要猜它是Ⅱ期还是Ⅳ期；若确有Ⅳ期患者，则与"手术切除标本"的前提冲突。

### 动物实验用了多少只小鼠，全文没有出现

`Materials and methods` 列了"Xenograft tumor model in nude mice"，`Results` 用一小段描述 si-circ 组与对照组的瘤体生长差异，Figure 7 给出瘤体照片与生长曲线。但小鼠的数量、随机化方法、每组几只、瘤体测量的频率、终点（时间还是瘤体大小上限）、以及是否评估体重与毒性，全部没有。

`Results` 中"the tumor growth was significantly inhibited"这类句子若没有 n 与统计量，就无法判断差异是否超出个体间变异。方法段的统计说明写"Data are presented as mean ± SEM (n ≥ 3 independent repetitions)"，"n ≥ 3"是体外实验的表述，不能替代动物数量。

### 统计只有 t 检验与单因素方差分析，没有 post hoc

`Statistical analysis` 写"Statistical analyses were performed with one-way ANOVA or Student's t-test. Data are presented as mean ± SEM (n ≥ 3 independent repetitions)... p < 0.05 was regarded as significant."

三组以上的比较（如 si-NC、si-circ-1、si-circ-2，或 mimic-NC、miR-mimic、miR-inhibitor）在这里只被交代为"one-way ANOVA"，没有说明 post hoc 方法（LSD、Tukey 还是 Dunnett）、是否做了多重比较校正。全文八张图、几十组比较，只用一个 0.05 的阈值，没有一处报告效应量与置信区间，也没有一处给出确切 P 值（图中只有星号）。

对以"敲低一个 circRNA 后表型改变"为核心的研究，最需要报告的是效应量而不是星号：增殖下降 20% 与下降 80% 都能画成三个星。

### 体外实验的细胞系与培养条件不足以支撑"干性"结论

`Cell culture` 写使用 MDA-MB-468、MCF-7 与正常乳腺上皮细胞 MCF-10A（正文另处出现"MCF-7A"的写法）。成球实验被放在"干细胞特性"名下，方法却写细胞"cultured in a regular growth medium"。

肿瘤成球实验（mammosphere/tumorsphere）的标准做法是无血清、含 EGF 与 bFGF、低黏附培养板；用含血清的常规培养基，细胞会贴壁分化，形成的"球"很难被解释为干性富集。文中也没有给出成球率、球体直径与传代后自我更新能力的定量结果。

### 细胞系选择与"乳腺癌"的推论范围

体外实验用了 MDA-MB-468（三阴性）与 MCF-7（激素受体阳性）两株细胞，正常对照为 MCF-10A。两株细胞的遗传背景差异很大：MDA-MB-468 有 EGFR 扩增与 PTEN 缺失，MCF-7 依赖雌激素受体通路。

作者在两株细胞上做同样的敲低与表型实验，却没有分别报告结果，而是合并成"in BC cells"这一表述。若某一株细胞中敲低无效或表型相反，合并叙述会掩盖这一差异；若两株结果一致，则应当明确写出"in both cell lines"，以支撑结论的普遍性。文中对每项实验用哪一株细胞、结果是否一致，交代得不够清楚。

### 亚细胞定位与"海绵"功能之间缺少定量衔接

`Results` 报告 circ_0002496 主要位于细胞质（"was mainly distributed in the cytoplasm"），这是 ceRNA 假说的前提之一。但文中没有给出细胞质与细胞核的比例（如 qPCR 的百分比），也没有说明分离效率如何验证（如以 GAPDH 与 U6 作为质与核的标记）。

一张只有两条柱子的定位图，若无内参与比例，读者无法判断"主要在细胞质"是 60% 还是 95%。这一数字直接关系到海绵效应的可行性。

### 临床分期只用了罗马数字，符号本身无法解析

`Results` 写"patients with BC included I, IIII and III periods"，其中"IIII"不是任何一个分期。若指Ⅳ期，则与"手术切除标本"冲突；若指Ⅱ期，则应写Ⅱ。16、21、13 三个数字加起来是 50，说明这 50 例被分成三组，而三组的命名在文中不成立。

对一篇要把 circRNA 表达与分期关联的论文，分期符号写错会让读者无法判断"高表达与晚期相关"这一结论究竟成立在几期之间。

### 无法核实（需补充材料）

50 对组织的来源与配对关系；"正常对照"的定义；ER/PR/HER2/Ki-67 与淋巴结状态；随访与生存数据；动物实验的小鼠数量、随机化、瘤体测量频率与终点；裸鼠的伦理批号；post hoc 方法与多重比较校正；各图的确切 P 值与效应量；成球实验的培养基与定量结果；Transwell 与划痕实验的定量方式——正文均未提供，本批判无法核实。

DeepSeek
