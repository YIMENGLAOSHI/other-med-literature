# 姜黄素驱动肠道菌群与代谢组重编程改善帕金森病小鼠模型的运动障碍与神经炎症（Frontiers in Cellular and Infection Microbiology，2022）
证据基础：全文（PDF 全文；DOI: 10.3389/fcimb.2022.887407）

## 分组、剂量与时间轴

动物为雄性 C57BL/6，6 至 8 周龄，20 至 30 g，购自上海斯莱克，SPF 条件下 23±2 摄氏度、45±5% 湿度、12/12 小时明暗。MPTP 按 30 mg/kg 连续 5 天给药构建亚急性模型；姜黄素设 25、100、400 mg/kg 三个剂量，灌胃，每日一次，共 4 周，从 MPTP 前 2 周开始。主实验因此是五组：对照、MPTP、MPTP+姜黄素 25、100、400。行为学每组 10 只，免疫组化与免疫荧光 5 只，免疫印迹 3 只，硫磺素 S 3 只，16S 测序 8 至 10 只，血清代谢组 7 只，qPCR 3 至 6 只。这套设计的优点是剂量梯度齐全、时间轴清楚（第 15 天开始 MPTP、第 28 天取材），缺点是每类指标的动物数不同且未说明是否为同一批动物——这一点在后面的相关性分析里会变成硬伤。

## 一处必须澄清的矛盾：MPTP 的给药途径

方法写"the mice were intraperitoneally injected for 5 consecutive days to construct the sub-acute PD model"，结果 3.1 节却写"Given that we sought to confirm the role of CUR on the gut microbiota, we administered MPTP via the intragastric route"。同一篇里同一种毒物有两种给药途径，且这句解释暗示作者为了让药物接触肠道菌群而改了途径。这是本文最需要作者澄清的一句：腹腔注射的 MPTP 几乎不直接接触肠腔，若真改为灌胃，模型的血药浓度、脑内 MPP+ 累积与死亡率都会不同，此前所有以腹腔注射建立的剂量—效应关系都不能直接沿用。无论是笔误还是实际改动，读者目前无法判断实验究竟怎么做。

## 剂量—效应曲线不是单调的，作者没有解释

行为学结果显示 100 mg/kg 的改善最明显，"No significant improvements were observed in mice receiving 25 mg/kg or 400 mg/kg"；但同一段又写"a significant increase in the number of DA cells in the SNpc and their projecting fibers in the striatum were detected with all three doses"。两句话放在一起，读者会问：如果三个剂量都保住了多巴胺神经元，为什么只有中间剂量改善了行为？可能的解释包括高剂量吸收饱和、代谢物干扰、或行为学检验的效能不足，但文中一句都没有。作者最后的处理是"the dose of CUR is critical"，把非单调曲线收进一个形容词里。

## 抗生素与菌群移植的设计细节

抗生素饮水为 1 g/L 氨苄西林、1 g/L 新霉素、1 g/L 甲硝唑、0.5 g/L 万古霉素，持续 5 周，文中称可清除约 99% 的肠道菌群，但没有给出任何验证数据（粪便涂布计数、qPCR 或测序）。时间轴在方法与图注之间不一致：方法写抗生素"four weeks prior to the administration of CUR"，Figure 4A 的图注写抗生素"from the beginning to the end"，姜黄素从第 36 天开始、MPTP 在第 50 天、第 63 天取材。菌群移植部分，供体为对照、MPTP、姜黄素三组小鼠，粪便按 1 粒/mL PBS 稀释、离心、加 20% 甘油冻存，受体每日 200 微升（原文写作 200 ml）、浓度 10^8 CFU/mL，连续 14 天；抗生素预处理为第 1 至 35 天，移植为第 36 天起两周。最关键的一点全文没有写清：受体小鼠在接受移植前后是否也注射了 MPTP。若没有，那么"FMT MPTP 组行为变差"说明的是供体菌群单独足以致病（类似无菌鼠移植实验）；若有，则说明菌群放大了毒素效应。两种解释对应的结论完全不同。

## 统计方法与多重比较

统计写"All results are analyzed by GraphPad Prism 7 software using one-way ANOVA"，没有说明事后检验方法（Tukey、Dunnett 还是 Bonferroni），没有说明是否做了双因素方差分析（剂量×MPTP 本应是双因素设计），也没有说明行为学训练期（连续 5 天）的数据是否用重复测量。代谢组用 VIP>1 且 p<0.05 定义差异代谢物，16S 的 LEfSe 用 LDA>4.0，相关性分析用 Pearson，均未做多重比较校正。以本文的比较数量（约五十个组织学与分子指标、数百个代谢物、数十个菌属—指标配对）计，未校正的 p<0.05 会带来大量假阳性。相关性分析还有一层结构问题：把三组动物合并后计算"菌群丰度与行为/病理的相关系数"，组间差异本身就会产生相关，无需任何个体层面的因果联系。

## 测序与代谢组的参数层面

16S 采用 V3-V4 区、338F/806R 引物、Illumina MiSeq 双端 300 bp，分析用 QIIME 3.3.1。这个版本在 2022 年已明显落后（当时主流为 QIIME 2），且原文没有报告抽平深度、测序深度、去除嵌合体的方法、以及每组的序列数；这些参数直接决定 α 多样性的可比性。文中给出 MPTP 组 Shannon 指数 p=0.001、Chao 指数 p=0.037，姜黄素组分别为 p=0.000 与 p=0.002，但没有说明检验方法与是否多重校正。代谢组用 UHPLC-MS（TripleTOF 6600），XCMS 3.2 提取峰，OPLS-DA 求 VIP；血清取样量写作"40 mg"，色谱柱写作"2.1 mm × 10 mm，1.7 μm"——血清按质量计、柱子长度仅 10 mm 都不合常理，至少应核对为微升与 100 mm。此外没有质控样本、没有内标、没有报告代谢物鉴定的证据等级（一级还是二级），4672 个"代谢物"这一数字因此难以评估。

## 组织学的判读

结肠 H&E 采用五项评分（隐窝结构、炎症细胞浸润、肌层增厚、隐窝脓肿、杯状细胞耗竭），每项 0 至 3 分或 0 至 1 分，合计为总分。评分规则写得清楚，但没有说明由几位病理医生独立评分、是否盲法、分歧如何解决。免疫组化与免疫荧光（TH、Iba1、GFAP、α-突触核蛋白、pSer129）同样只写"quantified using ImageJ"，没有说明每只动物取几张切片、每张切片取几个视野、阳性细胞计数的阈值如何设定。

## 盲法与随机化

文中唯一出现"randomly"的地方是开场实验"mice were randomly placed anywhere in the open field test chamber"，那是放置位置，不是分组随机。没有说明 MPTP 与姜黄素的分组如何分配、行为学评分是否盲法、ImageJ 定量是否由不知分组的人完成、组织切片选取是否随机。"representative results are one of the independent experiments"这句话暗示做过重复，但没有给出重复次数与各次结果的一致性。

## 样本量与终点

没有样本量估算，没有排除标准，没有预设主要终点。行为学、组织学、测序、代谢组四类指标的动物数从 3 到 10 不等，而结论覆盖的是"运动功能、神经炎症、α-突触核蛋白聚集、菌群、代谢组"五个层面。以 3 只动物支撑免疫印迹的组间比较，在 2022 年已属偏低；作者没有讨论这一点，也没有报告任何一只动物被排除。

DeepSeek
