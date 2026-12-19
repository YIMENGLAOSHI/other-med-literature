# WDR45 经与 Caprin-1 相分离调控应激颗粒解聚（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-60583-x）

## 第二遍：证据强度与结论边界

### 一句话里出现了两种强度

摘要写 "Using iPSC-derived midbrain neurons from a BPAN patient, we demonstrate delayed SG recovery, directly linking WDR45 dysfunction to neurodegeneration"。Discussion 的结尾却写 "Future studies are required to directly link these mechanisms to neuronal degeneration"。同一篇文章里，"已直接建立联系"与"尚需研究才能建立联系"并存。患者神经元里测到的是应激后 SG 清除变慢，这在时间上先于、但不等于神经元死亡；文中没有任何活力、凋亡、轴突退化或铁沉积的读数，因此"与神经退行直接相连"这一句超出了数据。

### 竞争模型缺一个能定量描述竞争的实验

作者的主张是 WDR45 通过 WD5 与 Caprin-1 相分离，把 G3BP1 从 Caprin-1 上竞争下来，从而削弱 SG 核心网络、促进解聚。支持它的证据是：WDR45 与 Caprin-1 的共免疫沉淀随恢复期增强（Fig. 3a、b）、WDR45 KO 中 G3BP1–Caprin-1 的共沉淀增强（Fig. 3e、f）、CAPRIN1 KO 能"挽救" WDR45 KO 的解聚缺陷（Fig. 3c、d）。这些是遗传学上的上位关系，不是竞争。要证明竞争，需要 Caprin-1 与两者结合的解离常数、在相同体系内随 WDR45 浓度变化的 G3BP1 占据率、或体外三元体系的相图；本文给的是双元混合（Fig. 2l）与逐渐增加 G3BP1 浓度的定性观察，没有给出任何 Kd 或竞争指数。此外"CAPRIN1 KO 挽救 WDR45 KO"也可以用"去掉一个正调控因子后整体解聚加快"来解释——文中自己也注意到 CAPRIN1 单敲使解聚更快，这一点与"竞争"叙事并不完全自洽。

### 患者神经元的证据只有一个时间窗、一条系

Fig. 6a 的恢复时点是 120 min 与 150 min，SA 处理 30 min；差异出现在 150 min（**p < 0.01，two-way ANOVA）。三个问题：其一，时点少，看不到恢复曲线的形状，"延迟"与"平台更低"无法区分；其二，只有一条患者系与一条对照系，而对照来自另一实验室赠送的健康 iPSC（Methods 记为 "iPSCs healthy control were kindly gifted from JiaYu Chen lab"），两条系的重编程背景、分化批次、X 失活状态都不同；其三，患者突变是剪接位点变异导致 C 端截短，截短蛋白是否仍被表达、是否通过显性负效应或单倍剂量不足起作用，文中在 U2OS 里用回补实验部分回答（Fig. 6d、e 显示该突变不能挽救解聚缺陷），但没有在患者细胞里测蛋白量与转录本。

### ALS 外推建立在瞬转过表达上

Fig. 6 之外，作者用 FUS WT 与 FUS R521C 瞬转 U2OS，观察 WDR45 KO 背景下 FUS 阳性颗粒增多，据此写 "exacerbates amyotrophic lateral sclerosis-associated pathological SGs, highlighting its broader relevance to neurodegenerative diseases"。FUS R521C 在 HEK/U2OS 中过表达形成的颗粒是否等同于 ALS 患者的病理包涵体，本身在领域内仍有争议；没有原代神经元、没有 FUS 敲入小鼠、没有患者组织。把这一句放进摘要，等于把一个细胞过表达模型升格为疾病相关性证据。

### 遗传学层面的混杂没有处理

八个突变横跨 WD1（R13P）、WD2（N61K、L98P）与 WD5（N202K、G204D、A209D、S210P、S251del），其中 S251del 是缺失、其余是错义。不同结构域突变对蛋白折叠、稳定性、WD40 β-螺旋完整性的影响完全不同，Fig. 5 只统一报"成相能力下降"，没有分别给出表达量与可溶性。图注也承认 R13P、L98P "retained phase separation properties" 却仍有神经退行表现，这说明成相缺陷既非必要也非充分；作者在 Discussion 里用"不同突变走不同机制（自噬 vs 相分离）"来解释，但这一解释本身没有实验区分，只是把异质性命名了。

### 体外浓度离生理有多远

成相实验用纯化重组蛋白，在 150 mM NaCl 下做，浓度梯度与 PEG/RNA 条件列在 Supplementary Fig. 3g；WDR45 在细胞内的丰度是否达到体外成相所需浓度，文中没有估算。若体外阈值远高于胞内浓度，那么"WDR45 通过相分离进入 SG"就要改为"WDR45 被招募进已有的 SG 相"，机制方向会反过来。这是一个用细胞内定量（如荧光相关谱或校准的荧光强度）就能回答的问题，本文未做。

DeepSeek
