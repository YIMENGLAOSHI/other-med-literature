# 光疗对卒中后抑郁患者生物蝶呤、新蝶呤、色氨酸及行为学神经炎症反应的影响（*Scientific Reports*，2024）
证据基础：全文（*Scientific Reports*，2024；DOI: 10.1038/s41598-024-68799-5，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 所有患者都接受了静脉溶栓，而这与纳入标准直接冲突

`## Patient treatment plan` 写「All patients first undergo routine stroke treatment」，随后「the patient was given intravenous thrombolytic therapy with 0.9 mg/kg alteplase」，初始 10% 在 10 分钟内推注，其余 90% 一小时内泵入。这段描述用于全部入组患者。但 `## Inclusion criteria` 写纳入「history of ischemic stroke or hemorrhagic stroke」，`## General information` 写「The stroke duration of the selected stroke patients in this study was 1 week」。出血性卒中患者接受阿替普酶静脉溶栓属于明确禁忌；发病已一周的患者也早已超出静脉溶栓的时间窗。这不是文风问题，而是方案层面不可能执行的描述：要么入组人群不是出血性与一周病程，要么溶栓并未对所有人实施。无论哪一种，读者都无法据此判断两组患者在基线接受了什么、这些治疗如何影响炎症因子与氧化应激指标。一篇以生化指标变化为全部结局的论文，如果基础治疗描述不成立，后续所有组间差异都失去了归因前提。

### 随机化、盲法与安慰剂三项声明都没有落地

`## General information` 只说「The participants were randomly assigned to either the control group or the experimental group」，没有随机序列的产生方式（随机数字表、区组、分层）、没有分配隐藏（信封、中心分配）、没有实施者与评价者是否分离。`## Exclusion criteria` 一节末尾却突然出现「Both the experimental group and the control group received placebo treatment and implemented a double-blind design」，而全文没有任何一句描述安慰剂是什么——对照组的干预在 `## Patient treatment plan` 里写的是「standard treatment for post-stroke depression, including medication therapy and psychotherapy」，既不是安慰剂，也没有说明与实验组的基础治疗是否相同。光疗是一种可见的干预，双眼对着光源 30 分钟，患者不可能不知道自己接受的是光还是非光；要维持盲法，必须用外形相同、滤除有效波长的装置，并说明评价者独立于实施者。这些都没有。摘要与正文反复使用 randomly assigned，却没有一处能支撑「随机对照」这一证据等级。

### 只有治疗后一次采血，却报告了治疗前后的比较

`## Detection of plasma neuroinflammatory factors`、`## Analysis of plasma BH4, BH2 and Trp`、`## Analysis of oxidative stress level` 三节各自的第一句都是「The detection time ... is after completion of treatment」。也就是说，生化指标只在治疗结束后测了一次，没有基线采血。但 `## Amino acid neurotransmitter indexes before and after treatment in the two groups` 一节写「the levels of GABA, Glu, and Asp in both groups significantly increased after treatment compared to their respective levels before treatment (P < 0.01)」，表 3 的标题也叫「before and after treatment」，可表内只有「Control group (n = 50)」与「Experimental group (n = 50)」两行、各一列数值，没有任何前后两列。要么表 3 漏掉了治疗前那一列，要么正文所说的前后比较根本没有数据。同理，表 2、表 4 至表 7 全部只有治疗后一个时点，读者无法知道两组的 HAMD、炎症因子、蝶呤与氧化应激指标在治疗前是否可比——而 `## Baseline characteristics` 只比较了性别、年龄、BMI、家族史、吸烟、饮酒、高血压、高脂血症与糖尿病，没有一个生化指标。

### 表 1 的统计量与行列计数对不上

表 1 报告吸烟 8 例（16.00%）对 6 例（12.00%），统计量为 4.005，P = 0.214。两组的这一差异对应 2×2 表，χ² 最大也只有零点几，不可能得到 4.005；而 4.005 在自由度 1 下对应的 P 约为 0.045，也不是 0.214。高血压 13 例对 15 例报告 χ² = 4.136、P = 0.635，同样不可能：13/50 与 15/50 的差异对应的 χ² 约 0.2。年龄 46.24 ± 6.35 对 49.33 ± 7.48 报告 t = 1.927、P = 0.219；BMI 23.16 ± 2.05 对 23.66 ± 1.99 报告 t = 3.225、P = 0.662——t 值与 P 值的方向互相矛盾：t 越大 P 应越小，这里却是 BMI 的 t 值大于年龄的 t 值，而 P 值反而更大。还有一处独立的算术问题：`## General information` 写全部 100 例的平均年龄 48.62 ± 6.74 岁，而两组均值分别是 46.24 与 49.33，两组各 50 例，合并均值应为二者的算术平均，即 47.79 岁，不可能是 48.62。这些数字不是四舍五入误差，而是彼此不相容。

### 统计方法与数据结构不匹配，误差定义前后不一

`## Statistical analysis` 只列了「unpaired t-tests」「one-way analysis of variance」「Student–Newman–Keuls test」。本研究的设计是两组、两个时点（若确有基线），正确做法是重复测量方差分析或线性混合模型，把时间、分组与交互项同时纳入；用独立样本 t 检验逐指标比较，既浪费了配对信息，也无法回答「光疗是否改变了随时间变化的轨迹」这一核心问题。同一节还说数据以「mean ± S.E.M.」呈现，而表 1 至表 7 的表头一律写「x̄ ± s」，即标准差。SEM 与 SD 相差 7 倍（n = 50），把二者混用会让读者低估或高估离散程度。样本量没有任何功效计算，`## Discussion` 末尾两段重复写了「small sample size」与「very small sample size」，同一个局限说了两遍，却没有说清楚 100 例能检出多大的效应。

### 无法核实（需补充材料）

随机序列的产生与分配隐藏方法；安慰剂的形态与遮光方式；评价者是否独立于干预实施者；治疗前的生化指标与量表基线值；抗抑郁药的种类、剂量与合并心理治疗的内容；光疗的波长、照度、照射距离、设备型号与眼睛暴露方式；8 周内的脱落、剔除与不良事件；HAMD 与 BDI 的评定者一致性；统计分析中 SEM 与 SD 的实际使用；表 1 各统计量的计算方式。以上均无法从正文核实。

DeepSeek
