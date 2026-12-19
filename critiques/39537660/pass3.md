# 冠心病合并亚临床甲状腺功能减退患者焦虑和抑郁危险因素的 Logistic 回归分析（*Scientific Reports*，2024）
证据基础：全文（*Scientific Reports*，2024；14: 12627；DOI: 10.1038/s41598-024-62423-6）

## 第三遍：写作、报告规范与可复现性

### 摘要和全文的笔误暴露撰写质量问题

摘要写"social support, quality of life, social support"——social support 出现两次，是明显的复制粘贴错误。Table 1 的 HAMD 范围写"8.00-11.00"但 control 组的 HAMD 阈值是 "<10"，这意味着 control 组的 HAMD 应该从 0 到 <10，而不是 8-11——这些数字前后矛盾。

### 统计方法报告严重不足

Methods 关于统计方法只写了："All statistical analyses were performed using SPSS 26.0. Continuous variables were expressed as mean ± SD or median (IQR). Categorical variables were expressed as frequencies and percentages. The correlation between variables was analyzed by Pearson correlation coefficient. Binary logistic regression was used to identify risk factors for anxiety and depression. P < 0.05 was considered statistically significant"。

缺失的关键信息：

（1）正态性检验用了什么方法（Kolmogorov-Smirnov？Shapiro-Wilk？），结果如何——因为正文说用了"mean ± SD"，但 TSH 和 HAMA/HAMD 评分都是典型的偏态分布，用 mean ± SD 会有问题；
（2）相关性分析对二分类变量（焦虑/抑郁组 vs 对照组）用 Pearson 的理由——应该用点双列相关或 Spearman；
（3）Binary logistic regression 的具体参数——是 forward stepwise 还是 backward elimination？还是 enter method？是否报告了每步纳入/剔除的变量？
（4）Hosmer-Lemeshow 拟合优度检验结果——这是判断 logistic regression 模型拟合度的最低要求，Scientific Reports 要求报告；
（5）多重共线性诊断（VIF 值）——没有报告。

### Table 3 的结果呈现

Table 3 只报告了 OR 值和 P 值，**完全没有报告 95% CI**——这是统计报告的硬伤。OR 值的点估计（例如 1.12）如果没有 95% CI（可能是 0.98-1.28 或 1.01-1.25），读者完全无法判断效应的精度和不确定性范围。Scientific Reports 要求作者报告"exact P-values or confidence intervals"，本文两者都没给——正文只写了"P < 0.05""P < 0.01"这种模糊的阈值，没有给精确值。

### 分组标准的不透明

Table 1 显示 control 组 n=95、anxiety 组 n=33、depression 组 n=47，总共 175 例（Methods 说 168 例）——这两处数字矛盾。此外，同时满足 HAMA ≥ 14 和 HAMD ≥ 10 的患者有多少？如果有，他们被分到了哪一组？正文完全没有说明分组规则。

### 伦理声明

Methods 写"Ethics approval was obtained from the Ethics Committee of Hebei Medical University"但没有给出具体的批准号和批准日期。回顾性研究的伦理批准通常还需要说明是否豁免了知情同意、豁免的理由是什么。

### 术语的使用

"亚临床甲状腺功能减退症"的英文缩写正文用了 SCH，但有些文献用 sHT（subclinical hypothyroidism），两种缩写都可以，但应该在 Methods 里首次出现时给出全称和缩写。

### 版本与同行评审状态

本文元数据中无 peer_reviewed 字段记录。所据文本来自 Scientific Reports (Springer Nature) 出版方 PDF，页眉标注"Zhang et al. Sci Rep 14: 12627"与 DOI 10.1038/s41598-024-62423-6，可确认是最终出版版本而非接收稿。Scientific Reports 采用双盲同行评审，本文正文中未声明评审模式；接收日期 2023 年 12 月 29 日、接受日期 2024 年 6 月 19 日，从接收到接受长达约 6 个月，说明可能经历了多轮审稿；当前 PDF 中未见勘误、更正或版本更新的痕迹。

DeepSeek
