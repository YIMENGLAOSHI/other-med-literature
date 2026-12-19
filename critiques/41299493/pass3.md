# 基于尸检的心脏病变评估系统助力心源性猝死的定量诊断：机器学习模型的开发与多中心验证（*BMC Medicine*，2025）
证据基础：全文（*BMC Medicine*，2025；DOI: 10.1186/s12916-025-04529-6，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 声称遵循 TRIPOD+AI，但预测模型最关键的一类报告项整块缺失

「Study design」一节的最后一句是「The reporting of this study follows the STrengthening the Reporting of OBservational studies in Epidemiology (STROBE) and Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis (TRIPOD) + artificial intelligence guideline」。STROBE 部分完成度不错：流程图、纳入排除、变量定义、缺失处理、敏感性分析都有。

TRIPOD+AI 的核心要求则大面积缺席。其一，模型本身没有被完整给出——「Model construction」只说用了 LR 与列线图，Fig. 3C 画了一张 nomogram，但回归系数、截距、变量的具体编码方式（连续变量的单位、是否取对数）一概没有；读者若要用自己的数据复算，只能去点那个 Shiny 计算器，而计算器不提供透明公式。其二，校准（calibration）完全没有报告：没有校准曲线，没有校准斜率与截距，没有 Brier 评分。对预测模型而言，区分度（AUC）与校准是两个并列的维度，只报前者等于只报了一半。其三，没有决策曲线或净获益分析，而本文的落点正是「辅助法医决策」。

### 数字在摘要与正文之间对不上，且区间报告方式掩盖了模型选择偏倚

摘要写 MI 模型「yielded an AUC of 0.697 (95% CI: 0.587–0.817)」，正文写「yielded an AUC of 0.697 (95% CI: 0.578–0.817)」。同一个点估计，置信区间下限相差 0.009。这类不一致在自动化摘要生成或多次改稿后很常见，但在预测模型论文里格外需要警惕，因为读者往往只读摘要，而 0.578 与 0.587 在判断「是否优于随机」时给人的印象不同。

另一处是区间报告方式。「0.840–0.907 across external validation cohorts」这个区间把 SMU 的 0.840 作为下限，而 SMU 正是用来挑选最终模型的那一份数据。把它与四个真正独立的中心放在同一个区间里，会让读者以为外部验证的整体水平是 0.84 起，而实际上独立验证的最低值是 GMU 的 0.841——数字巧合地接近，但性质不同：一个是被优化过的，一个是未被优化过的。规范的做法是分两行报告：模型选择集（SMU）与独立验证集（CMU、JNU、XJTU、GMU），并注明前者不构成外部验证。

### 「intersection」在正文里被写成「interaction」，且出现在方法定义句上

方法节的原文是「The intersection of these two methods was employed for the model construction」，这一处用词正确。但到了结果与临床转化部分，同一个概念被写成了另一个统计学术语：「The interaction, which included RCA, LAD, LCX, age, LVWT, RVWT, cPA, and sex」，以及 Fig. 4 的图注「Model 3 includes all the converted variables in the interaction of LASSO and RF-RFE methods」。

在统计学里 interaction 指交互作用（效应修饰），与 intersection（交集）是完全不同的概念。把「两种特征选择方法的交集」写成「interaction」，会让读者误以为模型里加入了交互项，而全文并没有任何交互项的说明。这不是孤例：同一篇文稿里还有「logistics regression」（应为 logistic regression，Fig. 3 图注两处）、「The nomogram specializing at high sensitivity」这类语病，说明英文稿件未经母语级润色。

### 表格与图注的信息密度不均衡：有的过度解释，有的缺关键量

Table 2 的表注写得相当规范：「The ORs were adjusted by age and sex for demographic variables and further adjusted by body height and abdominal subcutaneous fat thickness for cardiac morphological variables in multivariate logistics regression models」——它明确了每个 OR 的校正变量集，这一点在很多观察性研究里都做不到，值得肯定。

相比之下，Fig. 3 的图注虽然长，却只描述曲线代表什么，不给出各模型在各中心的 AUC 数值与样本量；Fig. 3D 列出六个中心的 n（741、216、567、178、181），却没有训练集与各中心的 SCD 事件数——而事件数才是判断 AUC 置信区间宽窄的依据。Table 1 的问题更基础：百分比的分母在行间变化却不加注，且「test set」一列把五个外部中心合并，读者无法从中看出中心间的病例构成差异，只能去翻 Additional file 1: Table S1。

### 代码与数据都不可得，在线计算器承担了本应由论文承担的透明性

「Data availability」只有一句：「The datasets generated for this study are available on reasonable request from the corresponding authors.」统计与建模只交代了「R software (version 4.3.2)」，没有列出任何 R 包的名称与版本（missForest、glmnet、randomForest、rms、pROC 等都在文中被隐含使用），也没有提供特征选择、调参、评估的脚本。

与此同时，论文提供了一个可交互的 Shiny 计算器（https://lich283.shinyapps.io/ML_model_forensic_diagnosis_SCD_sysu/），并在讨论中把它列为优势之一。问题在于，计算器是一个黑箱：用户输入八个变量得到一个概率，却看不到背后的系数与截距，也无法离线复现。对于法医鉴定这种需要出庭质证的场景，「请打开一个网页输入数值」并不是一个可审计的证据链。至少应当把完整的回归方程与 nomogram 的点数换算表写进正文或附件，并说明计算器的托管期限与版本。

### 多中心伦理与知情同意的表述不完整

「Ethics approval and consent to participate」写的是：「The study was approved by the Medical Ethics Committee of Sun Yat-sen University (Approval No. 2024–062) and the First Affiliated Hospital of Sun Yat-sen University (Approval No. 2024–599). Informed consents were obtained from the bereaved of victims in forensic centers and patients in the clinical cohort.」

这里只有两家机构的批件号，而研究涉及六所大学的法医中心。跨机构使用尸体解剖资料，通常需要各中心伦理委员会分别批准或由牵头单位出具覆盖全部参与中心的备案文件；文中没有说明属于哪一种。「the bereaved of victims in forensic centers」这一表述也没有说清：是每个中心分别取得家属同意，还是由牵头单位统一取得；对于非刑事死亡的法医解剖，家属同意的法律地位与豁免条件在不同地区并不相同。这些信息对读者判断样本的代表性与合规性都有直接影响。

### 无法核实（需补充材料）

八变量 LR 模型的系数、截距与变量编码；nomogram 的点数换算表；各中心与训练集的校准曲线、斜率、截距与 Brier 评分；决策曲线与净获益；各中心 SCD 事件数与病例年份；Table 1 各行百分比的分母；五个外部中心的纳入排除流程；missForest 插补前后的分布对比；所用 R 包名称与版本；建模脚本；Shiny 计算器的托管期限与版本；其余四家法医中心的伦理批件；家属知情同意的取得方式。以上信息在正文与可见补充材料中均未给出，本批判无法核实。

## 版本与同行评审状态

本文所据为 *BMC Medicine* 2025 年发表版本（DOI: 10.1186/s12916-025-04529-6），文本包含 Background、Methods、Results、Discussion、Conclusions、Abbreviations、Authors' contributions、Funding、Data availability、Declarations 等完整章节，属规范的研究型论文结构，但未标注收稿、接收或修回日期。*BMC Medicine* 采用匿名评审并可选公开评审历史，本文件未见审稿报告或作者回复链接，故无法判断上述校准缺失与循环预测问题是否在评审中被提出。全文未提及预印本、勘误或版本更新。因此本批判的结论仅针对这一份文本。
DeepSeek
