# 慢性眼压升高小鼠初级视皮层的突触与树突棘被消除（*Neural Regeneration Research*，2026）
证据基础：全文（*Neural Regeneration Research*，2026；DOI: 10.4103/nrr.nrr-d-24-00394，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 第 8 周时眼压已回到基线，却被称作"8 周慢性高眼压"

结果第一节写得很清楚："By the 8th week, no significant difference in mean IOP was observed between the OHT eyes and eyes in the NC group (Figure 2B)"；眼压在第 4 周达峰，"a statistically significant difference persisted between the two groups until the 7th week post-injection"。也就是说，所谓 8 周慢性高眼压，实际的眼压升高窗口只有约 7 周，而全部突触、树突棘、胶质细胞与 RNA-seq 的终点都取在第 8 周——即眼压已经正常化的时点。更麻烦的是双光子成像的最后一个观察窗（6–8 周），恰好横跨眼压从高位回落的阶段。作者在讨论中承认"we were able to maintain elevated IOP for only 8 weeks following a single magnetic bead injection, after which we observed a decrease in IOP"，但正文与图注通篇使用 "8 weeks of OHT"、"after 8 weeks of ocular hypertension" 的表述。这一措辞差异不是小事：若第 8 周眼压已正常，那么该时点的突触丢失既可以归因于"持续的高眼压"，也可以归因于"此前损伤的延迟效应"，两种解释对机制的含义完全不同，而本文的设计无法区分。

### 缺少假注射对照，靠对侧半球做内部对照

实验设计是左眼注射磁珠，比较注射眼同侧（OHT-ipsi）与对侧（OHT-contra）的脑区，再与未处理的 NC 组比较。这个设计的长处是：ipsi 与 contra 来自同一只动物，可以抵消注射操作、麻醉、磁珠本身与全身性因素带来的影响——这在一定程度上替代了假注射组。但它替代得不完全：小鼠约 90% 的视神经交叉投射，"only 5%–10% of optic nerves project ipsilaterally"（讨论中写 "only approximately 5% of optic nerves project into the ipsilateral brain region"），意味着 ipsi 侧并非未受影响的对照，而是接受了少量输入的一侧。文中没有一组"注射等体积生理盐水或不含磁珠的微球"的假手术动物，因此无法排除角膜穿刺、前房注射、散瞳药与表面麻醉药、手持磁铁以及反复眼压测量这些操作本身的效应。考虑到这些操作会引发前房炎症，而炎症正是本文要测量的变量之一（GFAP、Iba1、TNF-α、IL-1β），缺假注射组是一个实质缺口。

### 成像队列长期使用地塞米松，而炎症是主要结局

双光子一节写 "Mice were injected intraperitoneally with dexamethasone (5 mg/kg; Cat# GC31658, GLPBIO) every 2 days to prevent inflammation until the end of the observation period (which lasted up to 8 weeks)"。地塞米松是糖皮质激素，每两天 5 mg/kg 连续 8 周，会系统性抑制小胶质细胞与星形胶质细胞的活化、压低 TNF-α 与 IL-1β 的表达。而"胶质细胞活化与炎症"恰恰是本文的三大结局之一（Figure 6）。文中没有说明这个用药是否也用于免疫组化与 ELISA 队列；从方法描述看，它写在双光子一节内，只针对 Thy1-YFP 小鼠。若如此，两个队列的炎症背景截然不同：成像队列在激素保护下，组化队列没有。这既影响组间可比性，也可能解释为什么 V1 的细胞因子在第 8 周"没有显著升高"——而这一阴性结果被作者写成了"Unexpectedly"。

### 动物数与每组 n 加不起来

方法一节给出总数："A total of 138 C57BL/6J mice were used in the experiment, including 36 mice used for intraperitoneal... 36 for immunofluorescence, 30 for enzyme-linked immunosorbent assay, 6 for RNA-seq (two groups, three time points); and 15 Thy1-YFP mice were used for two-photon continuous in vivo imaging"。四个分项相加恰为 138，账目自洽，这一点值得肯定。但把分项与图注对上就出问题了：免疫荧光在 4、6、8 三个时点、三个组（NC、ipsi、contra）各取 n = 5–6，仅 VGAT/gephyrin 一项就需要 3×3×6 = 54 只，而该分项总共只有 36 只；免疫组化同样是 30 只对 3×3×5 = 45 只的需求。此外 "6 for RNA-seq (two groups, three time points)" 这句话内部就矛盾：RNA-seq 只在第 8 周做了一次，何来三个时点；而 Figure 7A 的 PCA 又写 n = 3/group、共三组，即 9 个样本。若 ipsi 与 contra 来自同一批 3 只动物，则它们本是配对样本，而 DESeq2 的组间比较把两者当作独立样本，这会让配对设计的信息被浪费、差异基因的假阳性风险上升。

### 同一张图里 n 不一致

Figure 4 的图注中，VGlut1 与 PSD95 的定量写 "n = 5/group"，VGAT 与 gephyrin 的定量写 "n = 6/group"。四个标志物来自同一批切片、同一批动物、同一套染色流程，n 却不同，文中没有一句解释（是补做了动物，还是某些切片被剔除）。Figure 3 的神经元计数与胞体面积一律 n = 5/group，Figure 6 的 GFAP/Iba1/ELISA 也是 n = 5/group，只有 VGAT 与 gephyrin 是 6。这种不成体系的差异，会让读者怀疑分组与取材的记录是否完整。

### 重复测量被当作独立分组

双光子部分在同一批神经元上于第 0、2、4、6、8 周反复成像（"the same neuron in the same brain region of the same mouse was imaged repeatedly at weeks 2, 4, 6, and 8"），统计却统一用 "two-way analysis of variance followed by Sidak's multiple comparisons test"。同一细胞、同一动物的纵向数据存在相关性，用普通双因素方差分析会把个体内变异当成个体间变异，自由度被高估。tonic 的对照做法是重复测量方差分析或混合效应模型（动物为随机效应）。同样的问题出现在眼压曲线（同一只眼反复测量）、胞体面积（同一只动物多个视野）与胶质细胞面积（"three distinct areas (400 µm × 300 µm) in each brain region were selected to calculate the average optical density"——文中说取了平均，这一点做对了，但 n 究竟按动物还是按视野计，图注没有说明）。

### 有结论却没有检验

结果写 "the percentages of reactive astrocytes and microglia in the contralateral LGN and SC were similar at all time points tested (4, 6, and 8 weeks); no significance test was performed"。既然没有做检验，就不能写 "were similar"；正确写法是"未作统计比较"。同一段还有 "a marginal decrease in PSD95-positive punctum density ... (although this difference was not statistically significant)"，把不显著的趋势写进结果，随后在讨论中又用它来支撑"突触丢失"的叙事（"we observed a decreasing trend in PSD95 expression via immunofluorescence"）。这两处都属于把未检验或未显著的观察当作支持性证据。

### 无法核实（需补充材料）

免疫荧光与免疫组化的动物数如何分配到三个时点；RNA-seq 的 6 只动物与 9 个样本的对应关系；地塞米松是否用于组化与 ELISA 队列；DESeq2 的差异基因阈值（FDR 与 log2FC 截断）；KEGG 富集的背景基因集与校正方法；双光子数据的统计单位（动物、树突段或单个棘）；剔除标准（颅窗质量、Z 漂移）；RNA-seq 原始数据的登记号（数据可得性只写"包含在本文或附加文件中"，而附加文件仅有一张眼压曲线）；随机化的具体方法；组织学与成像分析的盲法；两性动物是否做过性别分层分析。

DeepSeek
