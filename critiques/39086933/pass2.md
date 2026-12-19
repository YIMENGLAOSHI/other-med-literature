# 影响动脉瘤性蛛网膜下腔出血患者改良 Fisher 分级的相关因素（*Frontiers in Physiology*，2024）
证据基础：全文（*Frontiers in Physiology*，2024；DOI: 10.3389/fphys.2024.1373925）

## 第二遍：证据强度、偏倚与结论边界

### "coagulation parameters are top predictive features"的生物学解释严重不足

XGBoost feature importance 显示 platelet, thrombin time, fibrinogen, APTT 四个凝血相关指标占据了 top 6 中的 4 个位置。这一发现很有意思，但作者没有给出任何生物学机制解释——凝血功能与 aSAH 出血量之间的关系是双向的：① 异常凝血可能导致动脉瘤更容易破裂（pre-bleeding）；② 大量出血消耗凝血因子导致凝血指标异常（post-bleeding）。本文是横断面观察研究，测量的是出血后的凝血指标——那到底是"凝血异常导致了更多出血"还是"更多出血导致了凝血异常"？作者没有测量 pre-admission 的凝血功能（如果有的话），也没有讨论这个方向问题就直接把凝血指标作为"predictor"——但 predictor 暗含了"在出血前就可用来预测出血量"的方向，而作者实际测量的是出血后的数据。

### Multi-center 数据集的外部效度声称有局限

作者强调"multi-center study was conducted"作为数据质量的优点，但 5 家医院全部是河北省的三甲医院。中国不同地区的 aSAH 发病率、动脉瘤类型分布（如 PCA vs ACom）、出血模式、患者就诊时间都可能不同——河北的 multi-center data 能否推广到南方或其他地区？作者没有讨论这个局限。更重要的是，5 家医院的样本量分布（每家多少例？）没有报告——如果主要样本来自某一家医院，"multi-center"就是表面文章。

### Model comparison 的评价指标选择

文中只报告了 AUROC、AUPRC、Accuracy、Precision、Brier score 五个指标来比较三个模型。但：① 为什么选这五个？为什么没有 sensitivity/specificity（Fisher grade 3-4 的 prevalence 只有 34.3%，AUPRC 比 AUROC 更反映 imbalance 数据上的性能）；② CatBoost 和 LightGBM 比 XGBoost 低 0.009 和 0.017 AUROC——这个差异是否有统计显著性（如 DeLong's test）？作者只说"XGBoost has the highest AUROC"但没说这个差异是否显著。

### "these risk factors should be controlled in the treatment of unruptured aneurysms"的结论越界

文中结语写"These risk factors should be controlled in the treatment of unruptured aneurysms, and appropriate treatment can be given if necessary to reduce the risk of severe hemorrhage after aneurysm rupture"——但本文的数据全部来自**已经破裂的** aSAH 患者。unruptured aneurysms 的 risk factors（大小、位置、age、hypertension history 等）和 ruptured aneurysms 的出血**严重程度**是两个不同的医学问题。作者从"什么因素与 Fisher grade 3-4 相关"跳到"什么因素可以预防未破裂动脉瘤的严重出血"，这是一个完全不同的推论链，没有数据支撑。

### Preadmission systolic blood pressure 的因果方向

Preadmission systolic BP 也是 top feature 之一——但 preadmission BP 是患者出血前的 BP 还是入院时的 BP？Methods 里写"preadmission systolic blood"但没定义"preadmission"是入院前多久。如果是入院时的 BP，那已经受到出血和应激的影响，不是真正的"preadmission"血压。

### 无法核实（需补充材料）

凝血指标与 Fisher grade 关联的生物学方向讨论；5 家医院各自的样本量分布和患者特征差异；模型比较的 AUROC 差异是否显著（DeLong's test）；model calibration 和 decision threshold 选择依据；是否做了 external validation；"preadmission"的精确定义；从破裂患者数据推断到未破裂动脉瘤预防的文献支撑——这些决定结论能否落地的关键信息，正文均未提供，本批判无法核实。

DeepSeek
