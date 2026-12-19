# 氨苯砜保护高脂饮食诱导 LDL 氧化下的脑微血管完整性（*Cell Death & Disease*，2018）
证据基础：全文（*Cell Death & Disease*，2018；DOI: 10.1038/s41419-018-0739-y）

## 第一遍：研究方法与统计

### Methods 说"剂量依赖"，实际只做了一个剂量

High-fat diet 一节写 "Mice were randomly divided into (1) control group (normal diet), (2) HFD group, and (3) HFD with dose-dependent DDS treatment group"，但 Drug administration 紧接着只给一个数字："The mice were exposed daily to 5 mg/kg DDS of body weight by drinking water"。全文的体内实验没有第二个剂量，也没有阳性对照药，所谓"剂量依赖"在正文与图 1 至图 6 中都不存在。经饮水给药还带来一个未解决的问题：饮水量随体重、饲料与个体差异变化，实际摄入的毫克每千克无法确定，而文中没有任何饮水量或血药浓度数据来换算真实暴露量。若要支持"剂量依赖"，最低限度应设两到三个剂量并给出量效曲线；现在这一表述与其说是设计，不如说是写作时的顺手之词。读者若按"剂量依赖"去检索本文的补充材料，只会找到一个浓度。

### 载体对照没交代清楚，DDS 降体重这一混杂未被处理

DDS 溶解于 "absolute ethyl alcohol containing 10% PEG-300"，随后写 "Control animals received 0.5% ethanol and 0.05% PEG-300"，但"control animals"究竟指正常饮食组、HFD 组，还是两者都包括，文中无法判断。若只有正常饮食组接受了载体，那么 HFD 与 HFD+DDS 两组之间除了药物还差一个溶剂，比较就不干净。更关键的是 Results 自己写 "DDS also significantly decreased the body weight of HFD mice"，而体重下降本身就会降低 oxLDL、改善内皮功能；作者既没有做配对喂养，也没有把体重作为协变量，保护效应因此无法与"吃得少、长得慢"分开。这一问题在 HFD 研究里属于常见陷阱，通行做法是配对喂养或把体重作为协变量纳入模型，两项本文都没有，讨论中也没有提及。

### 统计量的报告方式在同一句里混用 F 与 R²

Fig. 1c 的括号写 "(Fig. 1c, F = 28.55, R2 = 0.7920, p < 0.0001, n = 6)"，Fig. 1d 写 "(Fig. 1d, F = 9.964, R2 = 0.6242, p = 0.041, n = 5)"。F 值是方差分析的统计量，R² 是回归或模型拟合的指标，两者并列出现在同一括号里，读者无法知道作者究竟做了哪种分析。若按三组、每组五只的单因素方差分析换算，F = 9.964 对应的 p 值应在千分之几量级，与括号里的 p = 0.041 不在同一数量级；这说明括号里混入了不同来源的数字，或 p 值实际对应某一次事后比较。无论是哪种情况，这处报告都不可复算。类似的混用还出现在 Fig. 5b 的 "(F = 37.69, R2 = 0.5258, p = 0.0179)"，三处括号结构一致，说明作者把模型拟合输出与组间检验输出直接粘贴进了结果句。

### 每组的动物数在三处给了三个区间

Fig. 1c 写 "n = 6 animals per group"，Fig. 1d 写 "n = 5 animals per group"，Fig. 2 写 "mean ± SEM, n = 6–10 animals per group"，Methods 则只写 "12–16 week old male C57BL/6J mice" 而没有总数。同一批 HFD 实验在不同图里用了不同的样本量，作者没有说明是部分动物被剔除，还是不同图来自不同的动物批次。对于以体内渗漏为主要终点、效应量本就不大的研究，每组五只与每组十只的检验效能相差近一倍，"n = 6–10" 这种区间式报告使读者无法评估任何一次比较的把握度。按文中给出的线索，Evans 蓝实验与双光子实验用的不是同一批动物（n = 5 与 n = 6），两组结论在实际是两套独立样本，却常被并列陈述为"一致"。这里需要说明的是，两套实验的终点不同，一致性本身有信息量，但样本量不一致会使合并解读失去依据。

### 把细胞当作独立观测，与图注声明的 n = 3 冲突

Results 写 "up to 61.81% lysosomes in oxLDL-treated cells had diameters larger than 1.5 μm (counted from 55 cells)"，随后写 "34 cells of 55 cells in oxLDL group vs 17 cells of 57 cells in oxLDL + DDS group"。这是以细胞为单位的计数，两组的细胞数还不相等（55 与 57）；而 Fig. 5b 图注声明 "The results were represented as mean ± SEM, n = 3 independent experiments per group"。统计单元到底是三次独立实验还是上百个细胞，文中没有写明，两种读法给出的置信区间宽度完全不同。用细胞比例做组间检验，若把细胞当独立样本，等于把皿间变异全部计入误差项之外。反过来，若 n = 3 指的是三次独立实验，那么每次实验中计数的细胞数（约 19 个）应作为该次的汇总值参与检验，而不是把 55 个细胞混在一起。两种处理中只有后者与图注自洽，而正文的写法支持前者。

### 体外两套系统的 DDS 浓度相差三个数量级

无细胞体系用 "dose-dependent DDS (1 µM, 10 µM, 25 µM, 50 µM, 100 µM)" 抑制铜离子诱导的 LDL 氧化，细胞实验的优化条件却是 "25 nM and 24 h were the optimal conditions for DDS treatment"（Supplementary Fig. 1B）。25 nM 与 25 μM 相差一千倍，作者没有解释这一落差，也没有在细胞实验中验证 25 nM 是否真正改变了细胞内 oxLDL 含量或溶酶体功能。更常见的情形是：无细胞体系需要高浓度才能竞争性抗氧化，而细胞实验的有效浓度受摄取与代谢限制，两者本不可直接换算；但本文既未测细胞内药物浓度，也未做浓度梯度下的量效关系。一个可检验的推论是：若 25 nM 真的是细胞实验的最优浓度，那么在细胞裂解液中直接测 DDS 或测培养基中残留浓度，应能看到一个与 25 nM 同量级的数值；这一步并不需要新设备。

### 蛋白组学只有一句结论，没有方法与阈值

Results 写 "Using proteomic analysis, we discovered that lysosome function was significantly involved in this process (Fig. 4a and Supplementary Fig. 2A-D)"。全文没有说明用的是何种质谱平台、几个生物学重复、差异蛋白的筛选阈值（倍数变化与 FDR）、富集分析的背景基因集与校正方式；数据也没有存入 PRIDE 或 ProteomeXchange。以这样一句描述支撑"溶酶体功能显著参与"这一关键判断，读者无法评估该结论是数据驱动还是先验假设驱动。后续所有 LAMP1、LC3、组织蛋白酶实验都建立在这个未经展示的组学结论之上。读者甚至无法知道"changed proteins"是以哪一组为对照定义的：是 oxLDL 对 control，还是 DDS 对 oxLDL，两者给出的通路方向完全相反。这一句描述承担了全文机制的起点，却没有对应的表格或清单可以核对，属于报告密度与论证权重不匹配。

### 体外"完整性"没有功能读数

HBMEC 实验的终点是 ZO-1 免疫荧光与免疫印迹、油红 O、透射电镜形态与共定位率。没有跨内皮电阻（TEER），没有荧光葡聚糖或辣根过氧化物酶的单层通透实验，也没有细胞旁通路示踪。紧密连接蛋白的丰度变化不等于屏障功能变化：ZO-1 可以在蛋白总量不变的情况下重新分布，而通透性可以在蛋白量下降时通过细胞骨架代偿维持。TEM 图只给代表性视野，没有紧密连接长度、strand 数或间隙宽度的定量。因此"protects brain microvascular integrity"在体外这一半缺少功能学支点。体内一侧有 TMR-葡聚糖与 Evans 蓝两种渗漏指标，设计上比体外强；这也意味着全文的功能证据全部来自动物，细胞实验只能算支持性材料。

### 无法核实（需补充材料）

体内 DDS 的实际摄入量与血药浓度；正常饮食组与 HFD 组各自是否接受载体；配对喂养或摄食量数据；各组实际动物数与剔除原因；Fig. 1c、1d 中 F 与 p 的对应关系；细胞计数与独立实验次数之间的关系；蛋白组学的平台、重复数、阈值与数据存放；TEER 或单层通透性数据；TEM 的定量——正文与所附材料均未提供，本批判无法核实。

DeepSeek
