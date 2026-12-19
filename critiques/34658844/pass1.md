# 丰富环境可预防手术引起的持续性神经抑制与认知功能障碍（*Frontiers in Aging Neuroscience*，2021）
证据基础：全文（*Frontiers in Aging Neuroscience*，2021；DOI: 10.3389/fnagi.2021.744719，PMC 正文 HTML）

## 第一遍：研究方法与统计

### "14 月龄"被当作老龄，而这是中年

"Animals" 一节写 "Adult (3-month-old) and aged (14-month-old) C57BL/6 mice"。C57BL/6 小鼠的 14 月龄通常被归为中年（middle-aged），多数老龄研究以 18–24 月龄为"aged"。本文全部"衰老使脑更脆弱"的推论，都建立在 3 月龄与 14 月龄这一组对比上。这个选择并非不可用，但它决定了结论的强度：文中的"aging"更准确的表述是"中年"，而摘要写的是 "Aging increases the susceptibility to PND"，读者会理解为老年群体。值得注意的是，14 月龄小鼠在基线已经表现出认知差异（NOR 辨别指数 54.58% 对 67.84%），说明这个年龄点确实捕捉到了变化，但把它称为 aging 的模型仍需限定。

### 钙成像以细胞为统计单位，且时间进程用了非重复测量的检验

Figure 2 的图注写 "adult: n = 323 cells from 5 mice, aged mice: n = 169 cells from 5 mice"，"n = 79 cells from 3 mice"、"n = 126 cells from 4 mice"。也就是说，每组的统计量来自 3–5 只小鼠的几十到三百个细胞，细胞被当作独立样本。同一只小鼠的细胞共享同样的麻醉深度、颅窗质量、激光功率与脑搏动条件，把它们拆开会让标准误被大幅低估。更严重的是，同一批细胞在 –2、0、2、4、6 h 五个时点被反复成像，这是典型的重复测量设计，而统计一节只写 "For more than two groups, one-way ANOVA or two-way ANOVA analyses were performed"，没有重复测量模型，也没有说明是否做了球形性校正。文中还有 "2 h vs. –2 h, 0.36 ± 0.02 vs. 0.37 ± 0.02, P = 0.7417" 这样的表述——同一批细胞的配对比较用了非配对检验。

### 麻醉时长没有匹配，这是"手术而非麻醉"结论的软肋

全文最关键的一条对照是"手术组"与"仅麻醉组"：前者在丙泊酚麻醉下接受 4 cm 正中开腹、依次探查双肾、脾、肝与肠管，"The entire procedure usually took less than 30 min"；后者的麻醉持续时间文中完全没有交代。若仅麻醉组在注射后较短时间即被唤醒并成像，那么两组之间除了"有无手术"之外，还差着一段长短不等的麻醉暴露。丙泊酚的镇静深度与持续时间直接决定神经元活动的恢复速度，而"老龄鼠在手术后 6 h 仍未恢复、仅麻醉组很快恢复"这一核心差异，恰恰可以用麻醉时长不同来解释。要排除这一解释，需要把仅麻醉组的麻醉时长匹配到 30 min，或增加一组"麻醉 30 min 但不手术"的对照。文中没有。

### 手术组还多了一次局部麻醉与一套应激

"Laparotomy" 一节写 "To reduce the postoperative pain, we injected lidocaine (10 mg/kg) in the incision margins"。利多卡因是钠通道阻断剂，切口局部注射后会有部分吸收入血，对中枢活动有潜在影响；仅麻醉组没有这一步。此外手术组经历了开腹、脏器牵拉、缝合、术后置于加温容器观察数小时，其应激、疼痛与炎症负荷都远高于仅麻醉组。"手术"因此是一个复合变量，包含麻醉时长、切口、脏器牵拉、局部麻醉、疼痛与应激，本文把它当作一个整体与"仅麻醉"对比，结论只能写成"手术这一复合处理"，而不能拆出"手术"本身的作用。

### 图 2 的对照数据被图 4 反复复用

Figure 4B、4C 的图注写 "n = 169 cells from 5 mice for aged sedentary group from Figure 2"，Figure 4J、4K 写 "n = 323 cells from 5 mice for adult sedentary group from Figure 2"。也就是说，EE 组与"非 EE 组"的比较里，后者直接取自另一批实验的数据。这在实践中常见，但它带来两个问题：一是两组并非同期、同批成像，激光功率、颅窗质量与操作者的差异都进入比较；二是同一批数据被多次用于不同图的不同比较，而全文没有对跨图的多重比较作任何校正。文中对 EE 效应的关键结论（"EE significantly shortened the recovery time"）正是建立在这组跨图比较上。

### Iba1 计数仍是"切片当样本"

"Immunofluorescence" 一节写 "3–5 slices from both sides of the mPFC were randomly selected from each animal"，"Cell density was calculated as the number of Iba1+ cells divided by the total area of the chosen field"。Figure 3B 与 Figure 5B 报告的是"每个组的 Iba1 阳性细胞数"，但图注没有给出每组动物数，正文也没有；从 qPCR 的 n=4 与 n=6 推测，组化部分的动物数不会更多。若每只动物贡献 3–5 张切片且切片被当作独立样本，P 值的可信度就与切片数而非动物数挂钩。这与同期同组其他论文的统计习惯一致，但在本文中尤其要紧，因为"EE 完全阻止了小胶质细胞活化"（279.38 对 398.61，P<0.0001）是全文的第二根支柱。

### 时间轴在三套指标之间没有对齐

钙成像只覆盖到术后 6 h（–2、0、2、4、6 h）。小胶质细胞计数与细胞因子 qPCR 的取材时点，正文与图注都没有写；行为学测试（NOR、FCT）在术后第几天进行，也没有写。作者用"early"与"delayed"两个词把三者串成一条"神经活动下降 → 神经炎症 → 认知障碍"的链条（摘要写 "The prolonged decrease in neuronal activity was accompanied by surgery-induced microglial activation and proinflammatory cytokines expression"），但三个环节的测量时点互不相同，且没有一个实验去检验时序关系（例如在炎症被阻断时看认知是否改善）。这三套指标因此是三组平行观察，而不是一条被验证的通路。

### 无法核实（需补充材料）

仅麻醉组的麻醉持续时长与唤醒判定标准；小胶质细胞与 qPCR 取材的术后时点；行为学测试距手术的天数；每组动物数（组化、行为）；Iba1 计数是否盲法；手术与 EE 分组是否随机、是否盲法；NOR 中总探索时间过短的动物是否剔除；FCT 的冻结合分析是否盲法；EE 组与 sedentary 组的社会饲养密度是否一致（"10 animals per cage"只写在 EE 笼，sedentary 笼的动物数未写）；影像细胞的选取是否偏向高信噪比细胞；跨图复用数据是否作过校正。

DeepSeek
