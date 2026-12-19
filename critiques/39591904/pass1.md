# 牛樟芝三萜经 SNW1/RXR/ALDH2 轴减轻心肌肥厚（*Redox Biology*，2024）
证据基础：全文（*Redox Biology*，2024；DOI: 10.1016/j.redox.2024.103437）

## 第一遍：研究方法与统计

### 全文找不到一个样本量

在 Methods 与九张图的图注中检索 "n ="，一次也没有出现。Ang II 灌注、TAC 缩窄、ALDH2 敲除与野生型各三组、每组口服 200 mg/kg 给药两三周，究竟每组件多少只小鼠，只能靠读者从柱状图的散点数猜。离体实验同样如此：NRCM 的 MTT、RT-PCR、Western blot 都没有重复次数。图注统一写 "Mean ± SEM, *p < 0.05, **p < 0.01, ***p < 0.001"，没有一处写出 n、没有精确 P 值、没有自由度。这类缺失使读者无法判断 4-HNE 或 HW/BW 那点差别是否有统计功效支撑，也无法复算。

### 一个 2×3 的析因设计被压成六组单因素比较

核心主张是"ALDH2 依赖"，即基因型（WT vs ALDH2⁻ᐟ⁻）× 处理（Control / Ang II / Ang II+ACT）的交互作用。Methods 却只写 "one-way ANOVA for multiple comparisons with a Tukey test"，把六组放在一起做两两比较。六组两两比较要跑十五次，Tukey 虽然控制了族错误率，但它检验的是"任意两组是否不同"，而不是"ACT 的效应在两种基因型中是否不同"。要支持"依赖性"，必须给出交互项；用六组 Tukey 得到的"KO 组里给药与不给药无差异"是一个阴性结果，不能替代交互检验。TAC 模型与 ALDH2⁻ᐟ⁻ 的四组比较存在同样问题。

### 方差齐性的说法没有对应的检验

Statistical analysis 写 "Tukey tests were run only when F achieved P < 0.05 and there was no significant variance inhomogeneity"，但全文没有报告任何方差齐性检验的名称与结果。从柱状图看，4-HNE 与 HW/TL 的组内离散度差异不小。若确实存在方差不齐，正确的路径是 Welch ANOVA 加 Games–Howell，而不是"看起来齐"就继续用 Tukey。这一段把统计决策写成了事后判断，读者无法复核。

### 给药剂量与疗程没有剂量-反应依据

体内一律 200 mg/kg、灌胃每日一次；体外 ACT 用 25 μg/mL 以下（MTT 判定的安全上限），DSA 的浓度在第 2 图的 MTT 里给了一个范围。缺的是剂量-反应：体内没有低/高两个剂量，因此无法判断 200 mg/kg 是否接近最大效应，也无法判断"KO 小鼠无效"是否只是因为剂量不足。TAC 模型给药从术后第二天开始、持续三周，Ang II 模型给药两周，两个模型的疗程不同却没有说明理由。

### 心功能一项也没测

判断心肌肥厚的指标是 HW/BW、HW/TL、H&E 形态与 Anf/Bnp/β-MHC 的 mRNA，全部是结构或分子替代终点。没有超声心动图（室壁厚度、LVEF、E/A）、没有血流动力学、没有心导管，也没有 TAC 后的压差测定来确认缩窄程度一致。TAC 手术本身在 Methods 里只写"结扎主动脉"，没有结扎针号、没有术后压差分层，这意味着不同小鼠的负荷增重可能相差很大，而"ACT 有效"可能部分反映的是手术严重度的组间不均衡。

### "必要性"的分子论证只做了表达量

SNW1 过表达使 ALDH2 升高、SNW1 敲低使 ALDH2 下降、bexarotene（RXR 激动剂）在 SNW1 敲低背景下失效——这三步构成了 SNW1/RXR 调控 ALDH2 的表达层面证据。但没有 ALDH2 启动子的荧光素酶报告、没有 ChIP 或 ChIP-qPCR 证明 SNW1 与 RXR 结合在 ALDH2 启动子的 RXR 反应元件上，也没有 SNW1 与 RXR 的共免疫沉淀。摘要所述的 "synergistic interaction with the transcription factor RXR" 在文中找不到直接的蛋白-蛋白或蛋白-DNA 证据。

### 两处阴性结果处理得比多数论文诚实

第一处是 CETSA 与 SPR 都显示 DSA 不与 ALDH2 直接结合（Figs. S1a–c），作者据此转向"间接调控"，没有硬把 DSA 说成 ALDH2 配体。第二处是 "target fishing" 筛出 57 个 z-score 大于 1 的结合蛋白，并明确写没有找到直接调控 ALDH2 转录的转录因子。这两步的自我否定是本文方法上最可信的部分，值得在评价时记上一笔。

DeepSeek
