# 白花丹醌在体外与体内抑制视网膜色素上皮细胞的上皮-间质转化（*Medical Science Monitor*，2018）
证据基础：全文（*Medical Science Monitor*，2018；DOI: 10.12659/MSM.906265，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 全部功能实验都缺一条存活率读数，迁移与杀伤无法分离

`## Scratch wound assay` 与 `## Transwell chamber assays` 的设计是：兔 RPE 细胞在 0、5、15、25 μM 白花丹醌（PLB）中作用 24 小时，划痕区结晶紫染色后计数，Transwell 下室计数。`## PLB inhibited migration and invasion of rabbit RPE cells` 给出的四组划痕区细胞数是 (98.7±12.2)、(72.3±5.1)、(37.7±4.0)、(7.3±3.5)，最高剂量组只剩对照的 7.4%；Transwell 下室细胞数从 (184.0±11.1) 降到 (51.3±9.1)。在一项以「抑制迁移」为结论的实验里，最高剂量组的细胞数量本身减少了约 93%，而全篇没有 MTT、CCK-8、LDH 释放、台盼蓝或流式凋亡中的任何一项。这意味着 25 μM 组观察到的「迁移减少」在数据结构上无法与「细胞死亡或增殖停滞」区分：划痕区没有细胞，既可以因为它没有迁移过去，也可以因为它已经不在培养皿里。

这不是可以靠讨论弥补的缺口，因为作者自己提供了反向线索。`## Discussion` 开头写「In a previous study, PLB was identified as a proliferative suppressor because of its role on cell apoptosis [14]」，即 PLB 在同一细胞类型上已知的第一效应是凋亡。既然如此，把 0 到 25 μM 的剂量梯度读成「浓度依赖的抗迁移效应」之前，至少需要一个相同浓度、相同时间点的存活率曲线，用来确立「亚毒性浓度」的边界。文中没有给出这个边界，后续所有体外结论都建立在一条未标定的剂量轴上。

### Transwell 未包被基质胶，却以「侵袭」命名并写入结论

`## Transwell chamber assays` 的描述是「the wells of 24-well culture plates were separated into upper and the lower chambers with 8-μm pore size inserts」，通篇没有 Matrigel、胶原或任何细胞外基质包被的记载；下室放的是含 10% FBS 的完全培养基，属于趋化迁移的经典设置。但 `## PLB inhibited migration and invasion of rabbit RPE cells` 把它写成「the relative cell invasion rate were (0.69±0.05), (0.50±0.07) and (0.28±0.05)」，摘要也写「PLB significantly inhibited the migration and invasion of RPE cells」。孔径 8 μm 的裸膜只能测穿过孔的运动能力，测不到降解基质屏障的能力；而本文讨论的核心机制恰恰是 MMP-1 与 MMP-2 下调（`## PLB modulated expression of EMT-related proteins and MMPs in RPE cells`），侵袭表型才是这两种酶最直接的对应读数。用迁移实验的数据支撑一个降解相关的机制，是测量与命题的错位。

### 剂量-反应的说法与 ZO-1 的数据方向相反

`## Statistical analysis` 声明「Differences between control and treated samples were evaluated by one-way analysis of variance (ANOVA) followed by Tukey's multiple comparison procedure. A Pearson test was performed for correlation」。结果部分把 Pearson 当成趋势检验反复使用：迁移「dose-dependently (Pearson test; p =0.000)」、收缩「in a dose-dependent manner (Pearson test; p =0.000)」、MMP-1/MMP-2「dependent on the concentration of PLB (Pearson test; p =0.000)」。

这里有两层问题。其一是检验的性质：Pearson 相关是把四个浓度当作等距变量，与四个组的均值做相关，既没有利用组内的三个重复来估计误差，也没考虑高浓度组的方差随均值一同收缩（25 μM 划痕组 SD 为 3.5，对照组为 12.2）。单调趋势应当用线性对比（linear contrast）或 Jonckheere–Terpstra 检验，并在 ANOVA 框架内给出趋势的 F 与自由度。其二是结论与同一批数据打架：α-SMA 的四个剂量值是 0.98、0.88、0.75、0.63，对应的 p 是 0.104、0.002、0.000，最低剂量组并不显著，作者仍称「decreased significantly ... dose-dependently」；ZO-1 的四个剂量值是 0.39、0.42、0.44、0.40，p 为 0.067、0.001、0.918，Pearson 给出 p =0.672，时间序列的 ZO-1 是 8.2%、11.4%、4.1% 的升高（p =0.027、0.004、0.324，Pearson p =0.512）。两项都是非单调的，最高剂量回到基线水平，趋势检验也不显著。摘要在这种数据上写「the protection of ZO-1」，等于把一个 p =0.918 的端点当作阳性结果。

### 蛋白定量的上样量单位、内参与重复次数都不足以复现

`## Western blot` 的技术描述相当细（RIPA 裂解、BCA 定量、8–10% 胶、95℃ 变性 5 分钟、100 V 4℃ 转膜 2 小时、抗体货号 ab38929、ab92536、ab124964、ab96587、二抗 7074S），但关键参数有三处缺口。第一，「Each protein sample at 50 ng」——50 ng 总蛋白上样比常规的 20–50 μg 低三个数量级，若真按此执行，MMP-1、MMP-2 这类低丰度蛋白不可能显影；若单位写错，则实际线性范围未知。第二，内参只有 GAPDH 一支，没有第二种内参交叉确认，而 PLB 是萘醌类氧化还原循环化合物，对 GAPDH 这类含活性半胱氨酸的酶本身可能有影响，单内参的归一在机制上并不安全。第三，图注统一标「n=3」，但没有区分「三次独立培养的细胞」与「同一张膜上的三个孔」；对 Western blot 而言两者的统计含义完全不同，前者可以算生物学重复，后者只是技术重复。文中也没有提供未裁剪的原始膜图。

### 体内两套实验的分母互相对不上

`## Animals` 写「Thirty-four New Zealand albino rabbits weighing between 2.5 kg and 3 kg were used」，34 正好等于 12 加 22，总数是自洽的。问题出在分组。`## Toxicity study` 写「Twelve rabbits were divided into three groups: four eyes accepted intravitreous injections through pars plana with 25 μM PLB, four eyes with 50 μM PLB while four eyes with DMSO (0.5‰) only as the control group. Each right eye was treated with the left eye as the control one.」三组共 12 只眼；既然每只兔只处理右眼、左眼作自身对照，12 只处理眼只对应 6 只兔，与「Twelve rabbits」相差一倍。若真是 12 只兔，则应有 12 只处理眼，每组 4 只眼只剩 4 只兔，另 6 只兔的处理去向未交代。

`## Efficacy study` 的算术同样悬空：「co-injected with 2 x 10 5 RPE cells ... of either 25 uM PLB in DMSO (11 eyes experimental), or DMSO alone (11 eyes control)」，22 只眼即 22 只兔；随后「One rabbit died of overdose anesthesia and another rabbit suffered severe vitreous hemorrhage which were excluded during the study period」，排除 2 只后每组应剩 10 只。后文的比例「20% versus 60% on day 14, and 30% versus 70% on day 21」只有分母为 10 时才是整数（2/10、6/10、3/10、7/10），分母为 11 时无法得到这四个百分数。也就是说，作者实际按每组 10 只计算比例，但全文没有任何一处写出排除后的最终 n，读者只能靠反推。牵拉性视网膜脱离是本研究的硬终点，它的分母不该靠读者做除法才能确定。

### 独立两组的等级资料用了配对检验

`## Statistical analysis` 写「For in vivo studies, the Wilcoxon signed-rank test was chosen to compare the degree of PVR between the two groups」，`## Efficacy study` 随后给出「The PVR grades of treated group were markedly lower than those of control group on days 3, 7, 14, and 21 after injection of RPE cells (p =0.043, 0.009, 0.023, 0.035 respectively)」。

Wilcoxon 符号秩检验的前提是成对观测，差值需要在个体内有意义。但疗效实验中的治疗眼与对照眼来自不同的兔子（注射方案写的是每只兔的右眼，左眼并未作为疗效对照），两组之间没有配对结构。对 Fastenberg 0–5 级这样的有序分类，独立两组应使用 Mann-Whitney U 检验，或按等级做趋势检验／有序 logistic 回归。把配对检验用于非配对数据，一般会低估标准误并给出偏小的 P 值；而这里四个时间点的 P 值分别是 0.043、0.023、0.035，三个都贴着 0.05。换成正确检验后是否仍然显著，无法从正文判断，因为作者没有给出任何一组的中位数等级、四分位数或各组在各等级上的例数分布。

另有两处统计设计缺口：全文没有样本量估算或功效计算，22 只兔与每组 10 只的规模没有依据；也没有随机化与盲法的任何交代，只写「All examinations were accomplished by the same observers」，这在观察一致性上是优点，在偏倚控制上则是缺点——同一人既知道分组又判定等级。

### 无法核实（需补充材料）

PLB 在兔玻璃体内的最终浓度与半衰期（注射的是 0.1 mL 25 μM 溶液，但注入后与 0.1 mL 富血小板血浆、0.1 mL BSS 及残余气体混合，终浓度未给）；体外 15–25 μM 与体内暴露量的换算依据；细胞的来源兔只数、代次、是否鉴定与支原体检测；ARPE 与兔原代 RPE 究竟指哪一套细胞；每组划痕与 Transwell 的视野数、计数者与计数方式；Western blot 每组的独立实验次数与原始膜图；ERG 各组的具体 b 波振幅（文中只给右/左比值）与「not significantly different」所依据的检验；组织学切片每组的样本数与判读方式；毒性实验中 6 只兔与 12 只眼的对应关系。以上均无法从正文核实。

DeepSeek
