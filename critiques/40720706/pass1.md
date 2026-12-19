# 糖酵解酶 HK2 磷酸化 nSMase1 促进星形胶质细胞外泌体生成并加重急性缺血性卒中损伤（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202501894，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 全部图注没有一处给出 n，重复次数无从判断

从 Figure 1 到 Figure 7，七条图注的收尾句式完全一致：只交代 "Data were presented with Mean ± SEM" 与所用检验（unpaired Student's t-test 或 one-way ANOVA 加 Tukey/Dunnett），没有一条写出每组动物数、独立细胞制备批次数或独立实验重复次数。细胞实验里"一次原代制备算一个 n 还是三个复孔算三个 n"是决定 P 值可信度的关键，本文把它留给读者猜。更实际的问题是：RNAi 筛选用的是 16 个酶的干扰库（Figure 3C、3D），这类筛选通常需要多复孔与多批次才能排除批间漂移，而图注连单批次的孔数都未标明，"HK2 效应最显著"因此只是一位小数级别的排序，不具备统计含义。

### 四套物种系统混用，磷酸化位点的跨物种保守性未核对

"Result" 一节的主体实验在小鼠原代星形胶质细胞上完成，Figure 5 的共定位与突变体实验换成人星形胶质细胞系，体外激酶 assay 用 293T 表达的 His-nSMase1 加重组人 HK2，而 Figure 4 的图注明确写 "primary rat astrocytes infected with HK2 siRNA"。同一篇论文里 HK2 与 nSMase1 分别来自小鼠、人、大鼠三种序列，而作者从未给出这三个物种在推测磷酸化位点附近的序列比对，也未验证小鼠来源的 siRNA 在人细胞中是否有效（Figure 5B、5C 的敲低效率只在小鼠细胞上做）。磷酸化位点若不保守，"HK2 直接磷酸化 nSMase1"这一提法在跨物种之间就只剩同源性推断。

### 激酶失活突变体同时废掉了糖酵解活性，立论根部被混淆

全文"非代谢功能"的核心证据是 MuHK2（D209A/D657A）转染后 ILV 数下降（Figure 5H、5I）。正文把该突变体描述为 "containing D209A/D657A mutations with inactivate kinase function"，但 D209 正是己糖激酶催化葡萄糖磷酸化的位点；把它换成丙氨酸，废掉的不只是新提出的蛋白激酶活性，还有 HK2 的 canonical 糖酵解活性。于是 Figure 5H 的下降至少有两种解释：蛋白激酶活性丧失，或细胞内糖酵解通量塌陷导致的普遍性分泌障碍。要在两者之间做判别，需要另设一个保留糖酵解、只破坏蛋白激酶活性的突变体，或回补葡萄糖-6-磷酸，本文两者皆无。这一处混淆不是细节，它决定了摘要那句 "non-metabolic role" 能否成立。

### 体外激酶 assay 的底物不是纯品，磷酸化也没有定位

Figure 5M 的体系是：pcDNA3.1-His-nSMase1 转染 293T，用 anti-His 磁珠 IP 后与重组 HK2 共孵育，再用 anti-Phosphoserine/threonine/tyrosine 泛抗体检测。这里有两个问题。其一，IP 得到的 nSMase1 与细胞内源激酶共沉淀，未被洗脱到纯品，因此"只有 HK2 能磷酸化它"的排他性无法从该体系推出；其二，泛磷酸抗体只能说明某处丝/苏/酪氨酸被磷酸化，全文没有做质谱定位、没有点突变验证、没有磷酸化位点的功能实验（例如把该位点突变为丙氨酸后 ILV 是否不再增加）。lonidamine 在 100 µM 下使信号消失（Figure 5N），但该化合物对 HK2 的选择性与线粒体脱靶效应在正文中未被讨论，它只能作为辅助证据。

### 用"没有共定位"证明"不影响降解"，逻辑方向反了

Figure 4A–C 的逻辑是：Flotillin 标记的 ILV 与 LAMP1 在各组都不共定位，Manders 重叠指数与 Pearson 系数也无差异，因此 "HK2 does not affect the degradation process of ILVs within lysosomes"。不共定位只能说明在当前时点、当前分辨率下两者未相遇，不能说明降解速率不变。要证明"不影响降解"，需要做溶酶体阻断（bafilomycin A1、leupeptin 或氯喹）后的 ILV 累积量比较，或测 ILV 的半衰期；而且 LAMP1 是溶酶体限膜蛋白，MVB 与溶酶体融合之前，腔内 ILV 本就不会与 LAMP1 共定位，这个阴性结果的信息量接近于零。

### 分组剔除写在方法里，剔除数量却没写

"Neurological Score" 一节写 "We excluded experimental mice with a score of 0 or 5"，即把无神经功能缺损与死亡的小鼠都排除在后续分析之外。这是 MCAO 研究里的常规做法，但本文没有报告每组造模数、剔除数与最终进入统计的动物数，Figure 7H、7J 的 Bederson 评分与梗死体积因此缺一个可复算的分母。此外 Bederson 评分是五级有序分类变量，图注却写用 one-way ANOVA 加 Dunnett 处理，有序变量当连续变量做参数检验，配合未校正的多终点（ILV 数、脑脊液与外泌体浓度、行为学、梗死比、phos-nSMase1 五类读数），I 类错误没有被任何一处控制。软件仅写 "GraphPad Prism version 7.0"。

### 无法核实（需补充材料）

人源血浆样本的例数、采样时间窗、卒中分型与年龄性别匹配；每个图的具体 n 与独立实验批次数；16 个糖酵解酶 siRNA 的靶序列与各条敲低效率；MuHK2 的糖酵解活性验证（是否另做葡萄糖消耗或乳酸生成）；nSMase1 磷酸化位点的质谱或点突变证据；astro-exo 的给药剂量（颗粒数或蛋白量）；GW4869 的给药浓度；MCAO 各组造模数与剔除数；是否设置 AAV9-shNC 体内对照；HK2 抑制剂在体内的疗效数据——以上正文与图注均未提供，本批判无法核实。

DeepSeek
