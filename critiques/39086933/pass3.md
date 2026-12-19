# 影响动脉瘤性蛛网膜下腔出血患者改良 Fisher 分级的相关因素（*Frontiers in Physiology*，2024）
证据基础：全文（*Frontiers in Physiology*，2024；DOI: 10.3389/fphys.2024.1373925）

## 第三遍：写作、报告规范与可复现性

### Methods 部分的机器学习参数描述不充分

文中同时用了 XGBoost、CatBoost、LightGBM 三个 tree-based model，但没有报告：① 每个模型的具体超参数（如 XGBoost 的 max_depth, learning_rate, n_estimators）；② grid search 的搜索空间和网格大小（如果有 100 个组合，为什么这么少？如果有 1000 个，耗时多久？）；③ 模型训练的迭代次数和 early stopping rounds；④ 特征工程处理（categorical variables 是 one-hot encoded？还是 CatBoost native categorical handling？缺失值如何处理？）。这些是复现模型训练结果所必需的，文中只写"grid search was used to optimize model parameters"一句话带过。

### Table 1 的特征分布完整性

Table 1 报告了 888 例患者的 baseline characteristics，但：① 所有 continuous variables 的分布是 mean ± SD 还是 median (IQR)？如果是 mean ± SD，normality assumption 是否被验证？② Categorical variables 的缺失值（如 smoking 信息缺失的患者有多少？）没有报告；③ Modified Fisher grade 的 305 vs 583 分布是否与原文一致（305/888 = 34.3%）。

### 伦理声明和数据可得性

Methods 里写"All participants in this study provided informed consent, and this study was approved by the Institutional Ethics Committee of Tangshan Gongren Hospital"——有声明但没有伦理批准号。全文没有 Data Availability Statement——888 例患者的原始数据（CT 影像、临床变量、实验室指标）是否存放在某个数据库？是否匿名化？原始 CT 影像是否可用（Fisher grade 评分的依据）？这些信息完全缺失。

### Machine learning 术语的准确性

文中"Modified Fisher grade 3 和 4 作为标签（target）"——Modified Fisher grade 是有序分类变量（1, 2, 3, 4），作者将其 dichotomized 为 1-2 vs 3-4，变成了 binary classification 问题。但 tree-based model（XGBoost, CatBoost, LightGBM）的默认输出是 binary classification 的 probability，作者没有说明为什么选择 binary 而不是 ordinal regression（如 XGBoost 的 ordinal objective）或 multi-class classification。这个选择影响了模型评估和 feature importance 的解释。

### 无法核实（需补充材料）

三个机器学习模型的完整超参数、grid search 空间、特征工程处理和缺失值处理方式；训练/测试集划分的具体比例和分层方式；模型的 calibration curve、confusion matrix 和 decision threshold；Fisher grade 评分者间一致性和 batch effect 处理；伦理批准号和原始数据存放位置；为什么选择 binary classification 而非 ordinal regression 的解释——这些决定独立复现能否实现的关键信息，正文均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中未记录 peer_reviewed 字段。所据文本为出版方 PDF 抽取（含期刊排版页眉 "Zhao et al. Frontiers in Physiology (2024) 15:1373925" 和 Received 21 January 2024 / Accepted 24 June 2024 / Published 17 July 2024 的完整时间戳），可确认是最终出版版本。Frontiers in Physiology 期刊的同行评审类型为开放评审（Open Peer Review），正文中也明确显示了两位审稿人身份（Tangming Peng, University of Macau 和 Rongcai Jiang, Tianjin Medical University General Hospital）。全文未提及预印本、勘误、更正或后续版本更新信息。

DeepSeek
