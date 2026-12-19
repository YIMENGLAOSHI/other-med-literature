# PKM2 聚集驱动衰老过程中的代谢重编程（*Nature Communications*，2024）
证据基础：全文（*Nature Communications*，2024；DOI: 10.1038/s41467-024-50242-y）

## 第一遍：研究方法与统计

### 支撑"衰老"的那张图没有样本量、没有年龄、没有性别

全文关于"体内衰老"的第一处证据是 Fig. 2c，图注只有一句："Immunofluorescent imaging of PKM2 in frozen section of liver from young and aged mice. Scale bar, 20 μm."没有说明每组几只小鼠，"aged"对应几个月龄（18 月？24 月？），小鼠性别，取材与切片数，也没有说明量化方式——而正文据此写"PKM2 exhibited more aggregation in the liver and brain tissue of aged mice"。

这是全文因果链的起点：先有"衰老个体中 PKM2 聚集增多"，才有后面的酶活下降、化合物筛选与寿命实验。起点处的证据却是定性的代表性图像，无 n、无定量、无统计。Supplementary Fig. 3a 承担脑组织部分，同样未在图注中给出动物数。对一项以"aging process"为标题的研究，这一处空缺无法用其他图的严谨性来补偿。

### 图像计数与技术重复被写成了 n

多处图注把"随机拍摄的图像数"直接标为 n：Fig. 1f 为"n = 4 (four randomly captured images)"，Fig. 5d 为"n = 5 (randomly captured images)"，Fig. 5i 为"n = 6 (randomly captured images)"，Fig. 5n 为"n = 5"，均为同一类操作。图 4 系列则混用两种口径：Fig. 4b 与 4d 标"n = 3 (technical triplicates)"，而 Fig. 4e、4h、4i、4l、4m 标"n = 3 (biological replicates)"。

作者把技术重复与生物学重复分别标注出来，这一点是透明的，值得肯定。但问题在于：技术三重复只能反映一次实验内的测量误差，把它当 n 做 t 检验或 ANOVA，p 值反映的是移液精度而不是生物学变异。凡以图像计数为 n 的定量（SA-β-gal 阳性率、PKM2 聚集体面积占比），其变异主要来自视野选择，而视野是同一张切片上随机取的，既非独立样本，也未说明是否对不同切片分层抽样。

### 一个队列被拆成三种 n

AAV9 递送 Pkm2 的体内实验（Fig. 2i, 2j）是"聚集驱动衰老"的关键证据。图注写：握力"n = 9 mice"，转棒"n = 8 mice"，血清 IL6/TNFα/IL1α 的 ELISA"n = 5 mice"。三组读数来自同一批动物，却给出三个不同样本量，文中没有解释缺失的 4 只去了哪里（是转棒脱落、采血失败，还是分组本就不等）。

n 从 9 降到 5 对结论影响不小：Fig. 2j 的 IL6 在 Scramble 与 Del A2 之间的 p 值为 0.0481，正落在临界线上；若按 9 只分析或按 5 只重新取样，这个结论可能不成立。作者没有报告任何一只动物的排除原因，也没有说明三个 n 之间是否存在样本重叠。

### 寿命实验缺少最基本的生存报告要素

Fig. 6b（多柔比星加速衰老模型）与 Fig. 6j（自然衰老）都做了寿命曲线，检验用 log-rank（Mantel-Cox），分别给出 P = 0.0001/0.0002 与 P = 0.0153/0.0169。但正文只写"K35 and K27 could signiﬁcantly increase the median lifespan of naturally aged mice"，中位生存的具体天数没有出现在正文或图注中。

同时缺三类信息：删失规则（是否有因非衰老原因死亡或处死的个体被删失）；死亡原因（有无剖检、有无肿瘤或器官病变记录）；组间规模为何不等（Fig. 6b 中 K35 组 n = 7，其余两组 n = 8）。自然衰老队列 Fig. 6j 统一为 n = 14，但 18 月龄入组后到死亡可能跨越半年以上，期间的自然损耗没有任何交代。生存分析的价值全在这些细节上，仅给一个 p 值不足以判断"延长寿命"是真实的寿命效应还是早期死亡分布的改变。

### 多组比较的 p 值成串给出，未提校正

Fig. 6 的每个面板都在图注里列出若干成对 p 值，例如 Fig. 6p 有六个（IL6 与 TNFα 各两个、IL1α 两个），Fig. 6f 与 6g 各有六个，Fig. 5q 与 5r 各列三到四个。统计方法只写"one-way ANOVA"，未说明事后检验类型（Tukey、Dunnett 或其他）、未说明是否对同一面板内的多重比较做校正，也未给效应量。

"Statistics and Reproducibility"一节写"Information on the statistical tests used, precise P values, sample sizes, and n values are provided in each ﬁgure legends"，把报告责任全部推给图注；而 Fig. 2c、Fig. 3 等图注恰恰缺 n，Fig. 2a–2h 也没有任何 n。这一句承诺与实际执行之间存在明显落差。

### 方法节与结果节对同一实验的诱导剂记载不一致

Methods 的"Lysosome immunoprecipitation"一节写："These cells were treated cells with 5-FU for different days and the cells were harvested and homogenized to collect the mixture containing intact lysosomes"。而 Results 第一节描述的是依托泊苷诱导的衰老："Low doses of etoposide were applied to induce senescence in HEK 293T cells"，Fig. 1d 的图注也是"treated with 2 μM etoposide (ETO) for indicated days"。

图 1 是全文的入口实验（溶酶体蛋白组发现糖酵解酶富集），其诱导剂在方法与结果中不一致。这可能是笔误，也可能是两组实验混写；无论哪种，读者都无法判断 Fig. 1b–1f 的样本究竟来自哪一种衰老模型。

### 无法核实（需补充材料）

Fig. 2c 与 Supplementary Fig. 3a 的动物数、月龄与性别；SA-β-gal 与免疫荧光定量的切片数与视野抽样方案；AAV9 实验三套 n 的对应关系与排除原因；寿命实验的中位生存天数、删失规则与死亡原因；18 月龄队列的性别与来源批次；事后检验类型与多重比较校正；Fig. 3 各面板的 n；溶酶体免疫沉淀所用诱导剂的最终归属。以上均未提供，本批判无法核实。

DeepSeek
