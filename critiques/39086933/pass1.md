# 影响动脉瘤性蛛网膜下腔出血患者改良 Fisher 分级的相关因素（*Frontiers in Physiology*，2024）
证据基础：全文（*Frontiers in Physiology*，2024；DOI: 10.3389/fphys.2024.1373925）

## 第一遍：研究方法与统计

### XGBoost AUROC = 0.772 的模型在临床应用中的实际价值

文中报告 XGBoost 模型的 AUROC = 0.772，优于 CatBoost (0.763) 和 LightGBM (0.755)。但 0.772 的 AUROC 属于"acceptable discrimination"（通常 AUROC > 0.80 为 good，> 0.90 为 excellent）——这意味着模型在 100 个患者中只能比随机好一些地区分出 Fisher 3-4 级。作者没有报告：① decision threshold 选在何处（默认 0.5？还是选了 Youden's J index？）；② confusion matrix（TP, FP, TN, FN）；③ sensitivity 和 specificity 的 trade-off；④ calibration curve（预测概率 vs 实际发生率是否一致）——这些是临床预测模型能否实际使用的关键评估指标，文中全部缺失。

### 训练集 vs 测试集的划分和交叉验证方式

Methods 里写"we divided the dataset into training and test sets at a ratio of 7:3"——但没有说明：① 划分是随机的还是按中心分层（multi-center study 有 5 家医院，不同中心的患者特征可能不同）；② 是否做了 k-fold cross validation（如果只做了一次 7:3 划分，模型性能的稳定性无法判断）；③ 是否有外部验证集（5 家医院中是否留了 1 家作为完全独立的 external validation？）。作者写"grid search was used to optimize model parameters"但没有报告：XGBoost 的超参数搜索范围（max_depth, learning_rate, n_estimators, subsample, colsample_bytree）、使用了什么 metric（AUROC？MSE？）、以及 grid search 用了多少个组合。

### Modified Fisher grade 的评分偏倚

Modified Fisher grade 是基于初始 CT 影像的出血量评分（0-4 分），作者将其 dichotomized 为 1-2 级 vs 3-4 级——305 例（34.3%）属于 3-4 级，583 例（65.7%）属于 1-2 级。但 Fisher grade 的评分本身受 reader variability 影响——不同放射科医生对"最厚 layer 的出血厚度"可能有不同判断。Methods 里没有说明：CT 影像由几位医生独立评分？评分者之间的一致性如何（Cohen's kappa 是多少？）？如有分歧，如何解决？

### 多中心数据的 batch effect 处理

5 家不同三甲医院（河北医科大学第四医院、唐山工人医院等）的 aSAH 数据合并——不同医院的 CT scanner 类型、放射科医生、实验室指标检测设备和方法（特别是 coagulation parameters 如 PT, APTT, TT, fibrinogen）都会不同，可能引入 batch effect。Methods 里没有报告：① 不同中心的数据在合并前是否做了标准化（如 z-score normalization within each center？）；② 是否做了中心间差异的检验（ANOVA 比较 5 家医院的平均 Fisher grade、PT、APTT 等）；③ 是否把"医院"作为一个 covariate 放入模型，还是忽略了这个分层因素。

### 特征重要性分析的解释

文中 top 6 feature variables 是 platelet, thrombin time, fibrinogen, preadmission systolic blood pressure, APTT, 和 CT examination 时间间隔——其中 4 个是 coagulation-related（platelet, TT, fibrinogen, APTT）。但作者没有解释：为什么 coagulation parameters 在 Fisher grade 预测中如此重要？可能的生物学机制是什么？（如凝血功能异常导致的脑实质出血量大？或者反过来，大出血消耗凝血因子？）此外，feature importance 是 XGBoost 的 gain 还是 cover？两种指标含义不同——文中写"feature importance graph"但没说明用的是什么度量。

### 无法核实（需补充材料）

训练/测试集划分方式（是否按中心分层、是否做 k-fold CV）；XGBoost/CatBoost/LightGBM 的超参数搜索范围和结果；模型的 calibration curve、confusion matrix、sensitivity/specificity at optimal threshold；Fisher grade 评分者间一致性（Cohen's kappa）；5 家医院之间的 batch effect 处理方式和中心间差异检验结果；feature importance 的具体度量方式（gain vs cover vs weight）——这些决定模型能否被临床采用的关键信息，正文均未充分提供，本批判无法核实。

DeepSeek
