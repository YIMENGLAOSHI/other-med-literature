# 重性抑郁障碍的表观遗传预测（*Molecular Psychiatry*，2021）
证据基础：**非全文批判（仅摘要+元数据）**（DOI: 10.1038/s41380-020-0808-3）

## 第一遍：研究方法与统计

### 训练集与测试集的关系没有任何描述

摘要给出的规模是：MRS 在 1223 例 MDD 与 1824 例对照上训练，在一个"independent sample"中测试，该样本含 363 例与 1417 例对照。两句之间没有说明这两个样本是否来自同一队列的不同批次、同一国家的不同中心，还是同一批家庭结构中的不同成员。这一点在后文出现线索：遗传力分解给出"22% additive genetic effects、19% pedigree-associated genetic effects、16% shared couple environment"。能估计出配偶共享环境成分的样本，必然包含成对的家系结构；若训练集与测试集出自同一登记系统，个体间的亲缘与配偶关系会使"独立样本"这一表述需要限定。

### 全篇没有 AUC，也没有敏感度与特异度

摘要的结论句是"DNAm-based risk scores of MDD significantly discriminated MDD cases from controls in an independent dataset"。判别能力的标准读数是 ROC 曲线下面积，必要时加上在既定阈值下的敏感度与特异度；本文给出的全部是回归系数与解释方差（β = 0.338，p = 1.17×10⁻⁷；R² = 1.75%）。回归显著与判别有用是两件事，尤其在病例占 20%（363/1780）的不平衡样本里，一个解释 1.75% 方差的分数对应的 AUC 通常只略高于 0.55。摘要没有给出这个数字，读者无法判断"discriminate"到了什么程度。

### 校正生活方式之后，解释方差降到不足一半

同一批数据的三个模型给出的量递减：未校正时 β = 0.338、R² = 1.75%；校正生活方式因素后 β 降到 0.219、R² = 0.68%（p = 0.001）；与 PRS 同时纳入时 β = 0.327（p = 5.66×10⁻⁷），而 PRS 自身 β = 0.384（p = 4.69×10⁻⁹）。也就是说，MRS 的效应量在校正后损失约六成，且在与 PRS 并列时其系数小于 PRS。摘要把这组数字并列表述为"MRS remained associated"，事实层面无误，但"remained"一词掩盖了效应量的大幅衰减。

### 惩罚回归的关键参数一个都没有

方法只写"Using penalised regression on genome-wide CpG methylation"。惩罚回归的可复现性依赖四项：平台（450K 还是 EPIC）、进入模型的 CpG 数（约 45 万还是 85 万）、惩罚类型（LASSO、弹性网、岭回归）与 λ 的选择方式（交叉验证的折数与规则）、以及是否做了批次、细胞类型构成与年龄的校正。这四项全部缺席。缺少它们，读者无法判断 MRS 的系数是如何被压缩的，也无法判断模型是否过拟合。

### 61 个行为表型的比较没有提多重校正

摘要写"We tested the association of MRS with 61 behavioural phenotypes"，结论是"whilst PRS were associated with psychosocial and mental health phenotypes, MRS were more strongly associated with lifestyle and sociodemographic factors"。61 次检验的多重性问题没有被提及，也没有给出任何一项的具体系数与 P 值，读者无法判断"more strongly"是基于全部 61 项的比较，还是基于其中若干项的印象式总结。

### 前瞻样本的 n 与随访间隔未给

"incident cases of MDD who were well at recruitment but went on to develop MDD at a later assessment"给出 β = 0.193、p = 0.016、R² = 0.52%。这个结果在概念上最接近"预测"（基线甲基化 → 后来发病），但摘要没有说明该子样本的例数、随访时长、发病判定的访谈工具与两次评估的间隔。p = 0.016 与 R² = 0.52% 并列时，读者最需要知道的正是 n，而它缺席。

### 无法核实（需补充材料）

训练集与测试集的来源、重叠与亲缘结构；ROC 分析与阈值下的敏感度/特异度；甲基化平台与 CpG 数；惩罚类型与 λ 选择；细胞类型构成与批次校正；61 个表型的逐项结果与多重校正；前瞻子样本的 n 与随访间隔；MDD 的诊断工具与用药信息——摘要均未提供，本批判无法核实。

DeepSeek
