# 细胞自主的 GABA_A 受体对 NMDAR 介导的突触传递、LTP 与空间记忆不可或缺（*EMBO Reports*，2025）
证据基础：全文（*EMBO Reports*，2025；DOI: 10.1038/s44319-025-00538-x，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 电生理的 n 是细胞数，N 是小鼠数，两者被当作独立样本合并

全文每一个电生理面板都以"n = 细胞数, N = 小鼠数"报告，例如 Figure 2A 写 "n = 9, N = 4"，Figure 5A 的 LTP 写 "n = 7, N = 3"，Figure 6A 写 "n = 6/6/7, N = 3"。同一只小鼠取两到三个 CA1 神经元，这些细胞共享同一套病毒注射、同一批切片、同一个手术日，彼此并不独立。"Quantification and statistical analysis" 一节只列了 Student's t 检验、one-way ANOVA 加 Bonferroni、two-way repeated-measures ANOVA，没有任何按小鼠聚类的处理（混合效应模型、以小鼠为随机截距、或聚类稳健标准误）。后果是自由度被高估：Figure 5A 用 3 只小鼠的 7 个细胞去检验 LTP 的有无，得到的 P = 0.0015 里含有无法分摊的鼠间变异，真实的置信区间应比图上显示的宽。全文没有一处说明同一只小鼠最多贡献几个细胞，也没有说明当一只鼠只贡献一个细胞时该鼠是否仍计入 N。

### PTZ 实验每组 4 只小鼠，却承担了"易感性升高"的结论

Figure EV5C 的图注写 "n = 4 male mice/group, unpaired t-test"，时间进程给 *P = 0.01，总分给 **P = 0.0059。四只小鼠的分钟级评分被求和成"total seizure scores"，再按连续变量做 t 检验；评分本身的取值范围是 0–5 的有序档位，求和后既不连续也难称正态。作者用这组数据在正文写 "β123-CRISPR mice exhibited heightened seizure severity following PTZ administration (40 mg/kg)"，并把它并入"GABAAR 缺失提高神经元兴奋性"的证据链。四只动物既无法估计方差，也无法承受任何一只的异常值，这条证据在统计上不具备支撑结论的分量。

### 两处 DCS 挽救的暴露方式不同，却被并成一句话

"Drug treatment" 一节写：切片内 LTP 实验用 25 μM DCS 灌流，从基线记录前 10 分钟开始持续到实验结束；在体行为用 20 mg/kg 腹腔注射，Y 迷宫前 90 分钟给药。一个是离体灌流到突触局部浓度未知，一个是全身给药后脑内浓度未知且时程跨 90 分钟，两者之间没有任何药代动力学桥接。摘要却把它们合成 "Pharmacologically restoring NMDAR function in β123-CRISPR mice rescues both LTP and spatial memory deficits"，读起来像同一次干预的两个读数。更实际的问题是 Y 迷宫的分组：Figure 6C 只有 Control n = 15、β123-CRISPR n = 9、β123-CRISPR + DCS n = 9 三组，而方法里写 "Saline was administered at equal volume as a vehicle control"，图上找不到独立的盐水组，读者无法判断那 9 只未给 DCS 的小鼠是否就是盐水对照。

### 水迷宫的显著性是逐日 t 检验挑出来的

Figure 5C 的图注写 "Day 4, *P = 0.04; Day 5, *P = 0.02, n = 10, 9, unpaired t test"，即在五天训练里对第 4、5 天各做一次独立 t 检验，没有对训练天数做重复测量模型，也没有对多重比较校正。同一图还并列了穿台次数（**P = 0.004）、目标象限时间（**P = 0.0013）与游泳距离（P = 0.138）三个终点，均未校正。正文用 "β123-CRISPR mice exhibited a slight but statistically insignificant progressive improvement in escape behavior" 来描述学习曲线，这句判断建立在逐日检验的结果之上，而不是建立在一个整体时间×组别交互项上。游泳距离只在探针试验中测量，无法排除训练期运动能力或游泳速度差异对潜伏期的影响。

### 体内敲除效率只用电生理的阴性结果替代定量

"Functional GABAARs require the β subunit in vivo" 一节的证据是：EGFP-Cre 在海马 CA1 的表达（Figure 1D）与 mIPSC 消失（Figure 1E，n = 8、13）。全文没有对 β1、β2、β3 三种蛋白在体内做免疫染色定量，没有对 CRISPR 靶点做 indel 测序以估计编辑效率，也没有做脱靶位点预测或 GUIDE-seq。作者引用自己此前的体外验证（"The efficacy of the GABAAR KO vector was previously validated ... in primary cultured neurons"）来替代体内验证。mIPSC 记录不到是一个阴性结果，其说服力取决于记录了多少细胞、记录质量如何，而正文未给出"未能记录到 mIPSC 的细胞数/尝试记录数"这一分母。

### 记录条件里有一处会系统性压低 NMDAR 电流的设定

"Electrophysiology" 一节写 "Series resistance was monitored and not compensated, and cells in which series resistance varied by 25% during a recording session were discarded"。NMDAR/AMPA 比值的测法是：先在 −70 mV 记 AMPAR-EPSC，再把同一细胞钳到 +40 mV 记 NMDAR-EPSC（Figure 2A）。在 +40 mV 下不补偿串联电阻，空间钳制误差与电压误差都会更大，而 CRISPR 组的输入电阻显著升高（Figure EV5B 报告 input resistance 显著增强），两组在同等未补偿条件下的失真程度因此并不对等。比值是把两个不同钳制电位下测得的量相除，任何一组系统性偏低都会直接改变结论方向。

### 无法核实（需补充材料）

每组小鼠的实际只数与每只鼠贡献的细胞数分布；体内 β1–3 蛋白敲除效率与 indel 比例；脱靶评估；电生理记录中因串联电阻漂移或双突触特征被剔除的细胞数；Y 迷宫是否设独立盐水组、各组注射与测试顺序；水迷宫训练期的游泳速度与路径长度；行为学评分与电生理分析是否盲法；是否做过样本量估算；DCS 在脑内的实际浓度；动物伦理批号——以上正文与图注均未提供，本批判无法核实。

DeepSeek
