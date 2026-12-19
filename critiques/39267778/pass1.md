# βAR–mTOR–lipin1 通路介导 PKA-RIIβ 缺失诱导的脂肪褐变（*Theranostics*，2024）
证据基础：全文（*Theranostics*，2024；DOI: 10.7150/thno.97046）

## 第一遍：模型、分组与统计

### 全身敲除撑不起"外周机制"的定位

RIIβ-KO 是全身性基因敲除，而作者要论证的是"脂肪细胞内的 βAR–mTOR–lipin1 轴"这一外周环节。全身敲除意味着下丘脑、交感节前神经元、肾上腺与脂肪细胞同时缺 RIIβ，任何表型都可能经由中枢起效。作者用两条遗传/药理工具来切断这条歧义：Adrb3 双敲除（Figure 4）与 6-OHDA 局部去神经（Figure 3、5）。这两步方向正确，但仍不能把"脂肪细胞自主"与"交感张力升高后的继发适应"分开——后者恰恰是本文未讨论的替代解释。

Figure 7A 写"we crossed RIIβ-KO mice with adiponectin-Cre mice"，随后用 AAV-shRNA 在 iWAT 敲低 mTOR/lipin1。若 AAV 载体不是 Cre 依赖（方法里给的 shRNA 序列是组成型 U6 启动，Figure 7B 也未提 DIO），那么引入 Adipoq-Cre 的目的是什么，全文没有交代。这是一处无法从文本复原的设计缺口：读者无法判断 Figure 7 的六组小鼠里，Cre 是用于实现脂肪细胞特异敲低，还是仅仅作为一个遗传背景标记。

### 基因型效应小于批次效应

Figure 1 在 22 °C 下给出 WT 26.2±0.4 g、RIIβ-KO 24.9±0.4 g，差值 1.3 g。到了 Figure 4，WT 为 31.0±0.8 g、RIIβ-KO 为 29.1±0.6 g，差值 1.9 g；Figure 7 的 WT shCtrl 又是 28.4±0.3 g。也就是说，同一基因型的 WT 在不同图之间从 26.2 g 漂到 31.0 g，跨度 4.8 g，比基因型本身的 1.3 g 差别大三倍多。作者只写"littermates were utilized""matched for sex and age"，没有给出各批小鼠的周龄、饲养批次与体重区间。在这种漂移下，"lean phenotype"的组间显著性很可能依赖单批对照，跨图不可比。

### 代谢笼的"校正"只有一句

Methods 的 Metabolic chamber 一节末尾写"to account for variations in mouse adiposity, adjustments were made to the recorded metabolic parameters"。这是全文唯一与能量消耗（EE）归一化有关的句子：没有说用协方差分析、没有说以体重或瘦体重为协变量、也没有给出回归斜率。而 RIIβ-KO 的 iWAT 只有 WT 的约一半（Figure 1 中 0.31 g 对 0.14 g），在这种体型差下直接比较绝对 EE，结论方向可以被归一化方式翻转。Figure 7I 的"mTOR/lipin1 敲低降低 EE"因此需要在 ANCOVA 框架下重算才站得住。同一段方法还列了 motor activity，但结果部分从未报告活动量，而这正是解释 EE 差异时最常被忽略的替代变量。

### 三个 n 系统混用

bulk RNA-seq 是 WT n=3 对 KO n=3（Figure 2A 图注）；代谢笼与部分体内实验 n=10；Figure 7 的 AAV 实验每组 n=9；而人脂肪细胞实验写成"siCtrl Veh n = 6; siCtrl β3AR activation n = 6……"（Figure 8C、8D 图注），Figure 8E 更明确是"n = 6 wells for control and 6–8 wells per treatment"。以孔为 n、且未说明这些孔来自几名供者，是把技术重复当生物学重复的典型写法；六孔里的六个数不构成六次独立实验。全文没有一处交代人脂肪细胞前体（hAPC）来自几位受试者。

### 人体样本的 6 对 41

Human subjects 一节写共 47 例皮下脂肪：肥胖（BMI≥28）6 例、非肥胖 41 例，且分别取自减重手术与良性腹部手术。两个来源的手术类型、麻醉、禁食时长、取材部位深度都不同，而这些恰恰影响脂肪组织的炎症与代谢基因表达。Figure 8F 的相关性分析把两组混在一起跑 Pearson，n=47 里只有 6 个点位于高 BMI 端，回归斜率对这几个点高度敏感。文中没有给出分层分析，也没有给出按手术类型分层的敏感性检验。

### 统计描述与检验选择

"Data distribution was assessed using the Kolmogorov-Smirnov test"——在 n=3 至 n=9 的组里，正态性检验的功效极低，几乎不可能拒绝正态假设，这一步实际上没有筛选作用。随后统一用非配对双尾 t 检验，多组用单因素/双因素 ANOVA 加 Tukey。问题不在检验本身，而在报告：图注只给星号与 n，不给精确 P、不给效应量、不给置信区间；Figure 8E 的呼吸曲线是多时间点重复测量，却按 two-way ANOVA 处理，未考虑时间内的自相关。

### 一处方案自相矛盾

Methods 的 OCR 步骤写依次注入"5 μM oligomycin、10 μM isoproterenol、1 μM FCCP、5 μM rotenone/antimycin A"；Figure 8E 图注写的是"5 μM oligomycin, 0.5 μM isoproterenol, 1 μM FCCP, and 5 μM antimycin A"。异丙肾上腺素浓度差 20 倍，末次注射一种还是两种抑制剂也不一致。呼吸参数（ basal、ATP-linked、maximal、spare）由这些药物节点定义，节点不同则数值不可复现。

### DESeq 的版本与阈值

差异表达用 DESeq（版本 1.10.1）加 BH 校正，阈值 adjusted P<0.05。这个版本属于早期实现，与现代 DESeq2 的离散度估计不同；对 n=3 对 3 的设计， shrinkage 与否会明显改变基因排序，而 Figure 6D 的火山图与后续"mTOR、lipin1 显著上调"的结论正是从这份排序里读出来的。文中未提供 counts 矩阵或标准化后的表达值。

DeepSeek
