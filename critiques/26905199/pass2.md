# EVA1A/TMEM166 通过自噬调控胚胎神经发生（*Stem Cell Reports*，2016）
证据基础：全文（*Stem Cell Reports*，2016；DOI: 10.1016/j.stemcr.2016.01.011）

## 第二遍：证据强度、偏倚与结论边界

### "自噬流被阻断"是一个没有测过的结论，而且与作者自己的转录数据相反

正文先报告 Eva1a 缺失皮质中 Atg5 与 Lc3b 的 mRNA 下降（Fig. 4A），随后报告 LC3B-II 减少、LC3B 斑点减少、SQSTM1 升高并聚集成团，最后以"indicating blockage of autophagic flux"收尾。这三组数据合起来最自然的解释是自噬体生成减少：Atg5 是 LC3 脂化所必需，其转录下降直接压低 LC3-II；LC3-II 低而 p62 高，正是"合成不足、底物堆积"的典型图像，而不是"降解受阻"。要区分二者，必须做溶酶体抑制剂（巴弗洛霉素 A1、氯喹）阻断后的通量实验，或双荧光 LC3 报告体系；本文两者皆无。文中引 Klionsky 2012 支持"SQSTM1 水平可作为自噬流的标志"，但该共识的前提正是在有/无抑制剂条件下比较 p62 的周转，单测静息水平不足以判定流向。

### 通路的因果地位靠药物而非遗传学建立

作者观察到 p-PIK3CA、p-AKT 升高、p-TSC2 下降、p-mTOR（Ser2448）、p-RPS6KB1、p-EIF4EBP1 升高，这条链的每一环都只是同一时刻的磷酸化状态，属相关。唯一的干预是过表达 EVA1A 与三种药物（perifosine、rapamycin、LiCl）：过表达证明"补回 EVA1A 可以逆转"，药物证明"抑制上游可以部分逆转"，两者都不等于"EVA1A 通过这些分子发挥作用"。真正能定位顺序的实验——敲低 PIK3CA、表达组成型活化 AKT、敲低 TSC2 看能否取消 EVA1A 缺失的表型——一项也没有。此外 perifosine 除抑制 AKT 外还作用于其他脂质信号环节，作者用"at least partly rescued"表述，等于承认药理学证据的边界，却在摘要写成"Eva1a depletion activated the PIK3CA-AKT axis"，把相关写成了激活。

### 甲基丙酮酸救援不能证明"能量供应"是限速因素

MP 以 10 mM 加入分化培养 6 天，同时在培养基中补 1.5 mg/ml 碳酸氢钠"to maintain the pH balance in the presence of MP"，并且每 24 小时换液。这三点透露了混杂：10 mM 是一个远高于生理循环代谢物水平的浓度；MP 会改变培养基酸化，补碱说明作者知道这一点；每 24 小时换液意味着对照组也经历了同样的操作强度。更关键的是，全文没有任何能量学读数——没有测 NSC 或皮质的 ATP、没有测 AMPK 磷酸化、没有测耗氧率。作者写"suggesting that energy availability is a significant factor"，而支撑这句话的只是一个能进入三羧酸循环的代谢物改善了分化。MP 也可能通过回补苹果酸-天冬氨酸穿梭、改变氧化还原状态或直接作为碳源促进生物合成，这些都不需要"自噬供能不足"这一前提。

### 锂盐实验的阴性结果被反向解读

作者用 rapamycin（mTOR 依赖）与 LiCl（mTOR 非依赖）两种诱导自噬的化合物处理 Eva1a 缺失细胞：rapamycin 有效，LiCl 无效，据此写"indicating that the autophagy impairment caused by Eva1a deletion is associated with the mTOR activity"。可 LiCl 按作者自己的分类是 mTOR 非依赖的，它在 KO 细胞中失效只能说明该化合物在这批细胞里没有产生预期的自噬诱导（可能因为 GSK3 抑制不足以启动自噬、或 KO 细胞的自噬机器本身已缺件），并不能反证 mTOR 是必需中介。若要以"非依赖途径失效"论证"依赖途径主导"，还需要证明 LiCl 在同一批细胞里确实抑制了 GSK3 并诱导了野生型细胞的自噬——图 S4C、S4D 只显示 LiCl 在野生型中增强自噬，未给 GSK3 的靶点验证。

### 体内表型停在切片计数，无法区分"生成减少"与"发育延迟"

全部在体证据是两个时间点（E12.5、E16.5）的切片计数：NESTIN+BrdU+ 减少、β-TUBULIN III+BrdU+ 由约 31.66% 降到 14.33%。这两个数字既可由"新生神经元绝对减少"产生，也可由"同一批细胞的成熟时间后移"产生——后者在计数上给出完全相同的图像。文中没有脑重、皮层厚度、胚胎体重、切片总面积这些能把"密度"与"总量"分开的指标，也没有出生后（P0 以后）的存活、脑形态或行为学追踪。摘要写"Eva1a depletion impaired the generation of newborn neurons, both in vivo and in vitro"，"generation"一词超出了时间点计数的分辨力。

### 结论链的每一环都需要额外假设

把全文的主张拆开：EVA1A 缺失→自噬减弱（静息标志物，未测通量）；自噬减弱→mTOR 激活（同一时点磷酸化，无顺序实验）；mTOR 激活→分化受损（rapamycin 可部分逆转，但逆转幅度与是否回到野生型水平未报）；分化受损→神经发生缺陷（体外分化比例）。四环中只有第三环有干预证据。结论句"EVA1A regulates embryonic neurogenesis by modulating autophagy"因此是把一个相关性网络压缩成一条单线因果。文末"potential implications for understanding the pathogenesis of neurodevelopmental disorders caused by autophagy dysregulation"更进一步——全文没有疾病模型、没有患者样本，这句外推没有对应的数据。

### 无法核实（需补充材料）

溶酶体抑制剂处理后的 LC3-II 与 p62 变化；PIK3CA/AKT/TSC2 的遗传学干预结果；MP 处理组的 ATP、AMPK 与耗氧率；LiCl 组 GSK3 磷酸化水平；出生后小鼠的脑形态与行为；EVA1A 过表达后的表达量（是否回到生理水平）；rapamycin 救援的效应量——正文均未提供，本批判无法核实。

DeepSeek
