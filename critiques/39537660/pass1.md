# 冠心病合并亚临床甲状腺功能减退患者焦虑和抑郁危险因素的 Logistic 回归分析（*Scientific Reports*，2024）
证据基础：全文（*Scientific Reports*，2024；14: 12627；DOI: 10.1038/s41598-024-62423-6）

## 第一遍：研究方法与统计

### 三组（对照/焦虑/抑郁）的定义存在重叠

作者将 168 例患者按 HAMA（汉密尔顿焦虑量表）和 HAMD（汉密尔顿抑郁量表）评分分为 control（n=95, HAMA < 14 且 HAMD < 10）、anxiety（n=33, HAMA ≥ 14）、depression（n=47, HAMD ≥ 10）三组。但问题是：HAMA ≥ 14 和 HAMD ≥ 10 分别是"疑似焦虑"和"疑似抑郁"的临床筛查阈值，不是独立的诊断。很多患者会同时满足两个阈值（既有焦虑又有抑郁症状）。正文没有报告有多少例患者同时 HAMA ≥ 14 且 HAMD ≥ 10、这些患者被分到了 anxiety 组还是 depression 组——这种分组方式会导致组间样本不独立，违反 logistic regression 的假设。

更根本的问题：这是一个回顾性的临床观察研究，没有用结构化临床访谈（如 SCID）来正式诊断焦虑障碍或抑郁障碍，只用了量表评分的阈值。HAMA 和 HAMD 是症状严重程度的测量工具，不是诊断工具，用它们来定义"anxiety group"和"depression group"在心理学和精神病学研究中被视为方法学缺陷。

### 焦虑/抑郁组的样本量偏小，logistic regression 效应估计不稳定

anxiety 组 n=33、depression 组 n=47，而 control 组 n=95。这意味着 binary logistic regression 中"阳性事件"的数量分别只有 33 和 47。一个被广泛接受的经验法则是：logistic regression 中每个自变量至少需要 10-15 个阳性事件。正文在 Table 3 的 logistic regression 模型中纳入了至少 8-9 个自变量（年龄、性别、受教育程度、婚姻、病程、合并高血压、LVEF、TSH、fT3、fT4 等），这意味着 anxiety 组每个变量只有 33/9 ≈ 3.7 个阳性事件，depression 组只有 47/9 ≈ 5.2 个——远低于 10-15 的最低要求。这会导致 OR 值的估计极不稳定（标准误膨胀）、可能出现完全分离或准完全分离的问题。

### 统计方法的多处问题

（1）相关性分析：Methods 写"The correlation between variables was analyzed by Pearson correlation coefficient"——但焦虑/抑郁的发生率是二分类变量，Pearson 相关不适合处理这类数据，应该用点双列相关（point-biserial correlation）或 Spearman 秩相关（当数据非正态时）。此外，TSH 是偏态分布（甲状腺功能异常的患者 TSH 值右偏严重），Pearson 会受极端值影响；

（2）Table 3 的 logistic regression 结果只报告了 "OR" 和 "P"，没有给出 95% 置信区间——Scientific Reports 要求报告 OR 的 95% CI，这是基本的统计报告规范；

（3）没有报告 Hosmer-Lemeshow 拟合优度检验——这是判断 logistic regression 模型拟合度的标准检验；

（4）没有报告是否做了多重共线性诊断（VIF 检验）——甲状腺功能指标（TSH、fT3、fT4）之间高度相关，如果同时纳入模型会导致估计不准；

（5）TSH 作为暴露因素：亚临床甲减的定义是 TSH 4.0-10.0 mIU/L（正常 T4），但正文没有报告各组 TSH 的具体数值范围。如果对照组也有 TSH 偏高的患者（可能只是没达到甲减诊断），这会稀释组间差异。

### 亚临床甲减的诊断标准与排除标准

Methods 写"Patients with SCH were diagnosed according to the Chinese Guidelines for the Management of Thyroid Diseases in Pregnancy and the Chinese Guidelines for the Treatment of Thyroid Diseases 2020"，但没有给出具体的诊断阈值（TSH > ? mIU/L + fT4 在正常范围）。正文 Table 1 显示三组的 TSH 均值分别是 control 2.42、anxiety 3.05、depression 3.18——差异很小，但作者用了 one-way ANOVA，正文没说这个 ANOVA 的 p 值。

Methods 说排除了"伴发其他疾病影响甲状腺功能"的患者，但没有说哪些疾病（妊娠？垂体疾病？药物如胺碘酮？），也没有说是否排除了使用甲状腺激素或抗甲状腺药物的患者。这些排除标准不严谨会导致混杂。

### 冠心病的诊断标准不明确

Methods 只写了"patients with coronary heart disease (CHD) and subclinical hypothyroidism (SCH)"，但没有说明冠心病是如何诊断的：是通过冠脉造影证实？还是心电图和心肌酶学？还是仅凭临床症状？不同诊断方法的准确性差异很大。此外，168 例患者中冠心病的严重程度（单支 vs 多支病变、是否有心肌梗死病史、LVEF 平均值）也没有报告。

### 摘要中的笔误

摘要里写"social support, quality of life, social support"——social support 出现了两次，这是明显的复制粘贴错误，说明这篇论文可能是匆忙撰写的。

### 无法核实（需补充材料）

按 SCID 等结构化诊断工具正式诊断的焦虑/抑郁病例数；TSH 偏态分布下相关性分析改用 Spearman 的结果；logistic regression 模型的完整 OR（含 95% CI）、Hosmer-Lemeshow 检验结果、多重共线性诊断结果；各组 TSH 的精确数值范围；同时满足 HAMA ≥14 和 HAMD ≥10 的患者数量及其分组；冠心病诊断的金标准方法与严重程度；甲状腺功能排除标准的完整列表——正文均未提供，本批判无法核实。

DeepSeek
