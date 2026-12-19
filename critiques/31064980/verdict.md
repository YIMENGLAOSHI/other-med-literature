# miR-181a-5p 与 miR-181a-3p 协同抑制血管炎症与动脉粥样硬化（*Cell Death & Disease*，2019）
证据基础：全文（*Cell Death & Disease*，2019；DOI: 10.1038/s41419-019-1599-9）

## 结论汇总

**三条核心问题**

1. **题名的"协同"只在培养细胞里成立，动物身上从未联合给药（第二遍发现，最要害）**：体内实验（Figure 2、3、7）始终是对照、miR-181a-5p 单给、miR-181a-3p 单给三个平行组，没有一组同时接受两条链；四条链的比较只出现在 HUVEC 共转染（Figure 8）。判定协同需要双因素方差分析的交互项或析因设计，而 Statistical analysis 只声明 "unpaired two-tailed Student t test or one-way analysis of variance (ANOVA) followed by Bonferroni's multiple comparison post hoc test"。因此题名中的 "cooperatively restrict ... atherosclerosis" 在动脉粥样硬化这一终点上没有任何数据支撑。

2. **递送与剂量在方法一节里出现三种互斥写法，且全文只有一个剂量点（第一遍发现，最要害）**："Animal experiments" 先写 atelocollagen 与 miRNA 混合成复合物，紧接着写 "adenovirus expression of negative control, miR-181a-5p mimics or miR-181a-3p mimics ... were injected intravenously ... twice a week for the last 4 weeks"，而 Figure 7e、7j 的图注又把体内试剂称作 "agomir"。三种制剂对应三种完全不同的药代与表达动力学，文中既未说明各组实际接受哪一种，也没有给出每次注射的核酸量、腺病毒滴度与累积剂量。只有一个剂量点，意味着无法区分"3.1 倍内膜过表达导致斑块面积从 49.8% 降到 19.1%"是真正的剂量效应，还是高剂量核酸制剂的非特异效应。

3. **人血浆的组别人数在方法里与图注里互换，且循环 miRNA 用 RNU43 归一化（第一遍与第三遍共同发现，重要）**：Methods 写 "15 patients who were diagnosed as coronary artery disease ... and 20 healthy controls"，Figure 1 图注写 "human subjects without (n = 15) or with CAD (n = 20)"，两处病例与对照的人数正好对调。定量部分 "MiRNA expression level was normalized to that of the U43 small nuclear RNA (RNU43)"，血浆中 U43 丰度低且随溶血与血小板活化波动，全文没有外源 spike-in 回收率对照，也没有溶血评估。这两点叠加，使"CAD 患者血浆 miR-181a-5p/3p 降低"这一人体观察的可靠性打了折扣。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**。如需引用，只能这样写：**"该研究在 HUVEC 中显示，miR-181a-5p 与 miR-181a-3p 分别经 TAB2 与 NEMO 的 3′-UTR 抑制 TNF-α 诱导的 NF-κB 活化（p65 核转位、IκBα 与 IKKβ 磷酸化下降）及 VCAM-1/ICAM-1/E-selectin 表达与单核细胞黏附，Ad-TAB2 与 Ad-NEMO 可逆转相应效应；在 apoE−/− 小鼠中，尾静脉给予任一链的 mimics 4 周可减小主动脉与主动脉窦的油红 O 斑块面积，而不改变血脂。上述结果支持'两条链各自经 NF-κB 通路抑制内皮活化'这一定性结论；'协同'仅在体外共转染中观察到，体内未联合给药，不宜作为协同抗动脉粥样硬化的证据引用。"**

理由：机制层的骨架是可核的。两条链分别做了荧光素酶报告基因与种子序列突变体对照（Figure 7c、7h），排除了只靠预测算法下结论的做法；p65 核转位与 IκBα、IKKβ 磷酸化按 15、30、60、90 分钟取样（Figure 6），把"受体近端到转录因子入核"这条链补全了；Ad-TAB2、Ad-NEMO 回补后黏附分子与单核细胞黏附同步回升（Figure 7d、7i），方向一致。动物侧以六个切面平均作为一只动物的斑块值，避免了把切面当独立样本的伪重复，这一点值得肯定。扣分集中在三处：体内从未做联合给药，"协同"越界；递送方式三种写法并存且无剂量，"多大剂量、以什么形式起效"无法判断；人体样本组别对调、归一化未做 spike-in，使唯一的临床观察难以复核。此外 miR-181a-5p 降低 NEMO 蛋白却不作用于其 3′UTR 这处反证未被解释，5p 的通路归属因此仍有一部分悬空。综合起来，本文能支撑"两条链各自抑制内皮 NF-κB 活化"，不能支撑"协同"，也不能支撑治疗策略。

**无法核实清单**

- atelocollagen 复合物、腺病毒载体与 agomir 三者的实际使用情况；
- 每次注射剂量、病毒滴度、注射体积与累积量；
- 腺病毒 Ad-TAB2/Ad-NEMO 插入片段是否含 3′UTR；
- 各组 n 在 5、6、7 之间变化的剔除原因；
- 随机化与斑块定量盲法；
- 人血浆样本的年龄、性别、血脂与他汀使用；
- 血浆 miRNA 定量的 spike-in 回收率与溶血指标；
- Table S1、S2 的血脂数值；
- miR-181a-5p 降低 NEMO 蛋白的间接机制；
- 体内功能缺失（antagomir/inhibitor）实验。

**最关键的三条修改建议**

1. **把"协同"降级或补做体内联合给药**：若要保留 "cooperatively"，需在 apoE−/− 小鼠中增设 5p+3p 联合组，并以双因素方差分析报告交互项，或按析因设计检验"联合效应是否大于单链之和"；若不补，题名与摘要应改为"两条链各自抑制血管炎症"，Figure 8 的表述改为"叠加效应"。
2. **把递送与剂量写成一份可执行的方法**：明确体内使用的是 atelocollagen 复合物、腺病毒还是 agomir，给出每次注射的核酸量（µg/只）或病毒滴度（PFU/只）、注射体积、次数与总累积量，并补一个低剂量组以显示剂量-反应；同时说明 Ad-TAB2/Ad-NEMO 的插入片段是否含 3′UTR，若含，则回补实验只能作为"剂量对抗"而非"靶点中介"的证据。
3. **重做人体样本部分**：统一方法节与图注的组别人数（15 例 CAD、20 例对照或反之），补齐年龄、性别、血脂与他汀用药并做校正；血浆 miRNA 定量改用外源 cel-miR-39 作回收率对照，报告溶血程度，必要时以绝对定量或标准化血浆体积替代 RNU43。

DeepSeek
