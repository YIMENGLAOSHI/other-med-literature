# 基于区域健康大数据与机器学习的卒中风险预测模型开发与验证（*International Journal of Nursing Sciences*，2025）
证据基础：全文（*International Journal of Nursing Sciences*，2025；DOI: 10.1016/j.ijnss.2025.10.011）

## 第一遍：研究方法与统计

### 重采样发生在划分之前，验证集里混着合成病例

Methods 的顺序是：全队列 92,172 人（436 例卒中）→ "SMOTE was employed to augment the stroke cases to 10,000, and random undersampling was utilized to reduce the non-stroke cases to 10,000" → 得到 1:1 的 20,000 人平衡集 → "The balanced dataset was randomly split into training and validation sets at a ratio of 7:3"。也就是说，SMOTE 生成的两万余例合成病例在划分之前就已进入数据集，随后有 30% 落进验证集。合成样本由其近邻线性插值产生，同一个真实病例的多个合成副本极可能同时出现在训练侧与验证侧；随机森林与未剪枝决策树会把近邻区域的点完整记住，于是验证集上的 0.98 AUC 主要反映"能否认出同一真实病例的插值副本"，而不是"能否预测新发卒中"。这是本文最根本的方法学问题，也是后文全部性能数字的前提。

### 92,172 人被压缩成 20,000 人，丢掉的是 99.5% 的对照

原始对照 91,736 例被随机下采样到约 10,000 例，等于把绝大多数真实阴性样本排除在建模之外。下采样在类别极不平衡时可以提高少数类的可见度，但代价是模型对"绝大多数人不会卒中"这一先验失去校准；由此得到的概率输出不再是绝对风险，而只是"在 1:1 人为流行率下的相对位置"。作者用这些概率去确定 0.789 的切点，再把它写成"high-risk (>0.789)"，等于把一个只在人造流行率下成立的数值直接搬进临床语境。

### 表 1 的准确率与真实流行率不可能同时成立

Table 1 报告 RF 在验证集的 accuracy 0.919、precision 0.912、recall 0.929。若把这套模型放回真实人群（436/92,172 ≈ 0.47%），在灵敏度 0.929、特异度约 0.90 的条件下，阳性预测值会落到个位数百分比。文中没有给出任何一行"按真实流行率换算后的 PPV/NPV"，也没有讨论每筛查一万人会产出多少假阳性。对一篇以"社区护士筛查工具"为落点的论文，这是最该给、也最容易给的数字。

### 事件数与建模策略不匹配

436 例事件、13 个预测变量，按 10 EPV 的通行经验尚可；但样本量一节是按"预期纳入 30 余个变量"计算 EPV，随后又在单因素筛选中砍到 13 个，实际使用的 EPV 依据与文中写的计算过程对不上。五个模型（LR、DT、RF、XGBoost、BPNN）没有任何超参数搜索、没有交叉验证、没有正则化说明；BPNN 的层数、节点、学习率、迭代轮数全部缺失。在这种条件下比较五种算法并宣布 RF 最优，比较的是"默认参数下的实现"，而非"各算法的最优能力"。

### 缺失值处理前后矛盾

Methods 写"Continuous variables were imputed using the mean value, whereas categorical variables were imputed through multiple imputation techniques"。均值填补与多重填补是两种逻辑不同的方法，混用会破坏变量间的相关结构；更重要的是，顺序上未说明填补是在重采样之前还是之后——若在 SMOTE 之后填补，合成样本的缺失模式会进一步扭曲分布。缺失率本身也只以">30% 剔除"一句带过，没有给出各变量的缺失比例表。

### 变量筛选混合了统计学与"可干预性"两种标准，且不可复核

单因素分析给出 25 个 P < 0.05 的变量，最终纳入 13 个（年龄、BMI、腰围、SBP、FBG、TC、LDL-C、HDL-C、卒中家族史、高血压、糖尿病、饮食习惯、体力活动）。从 25 到 13 的取舍依据是"modifiable risk factors are more actionable"，但哪些变量因不可干预被剔除、哪些因共线被剔除，文中没有逐项交代。作者还明确表示"deliberately refrained from further multivariable analysis"，即没有做多变量校正就进入机器学习。单因素筛选加人工取舍，会使后续的特征重要性排序带有选择偏倚，而这张排序正是讨论中"护士应优先干预血压与血糖"的证据来源。

### 切点在被评估的同一集合上确定

"Youden's index"用于选切点，但未说明是在训练集、验证集还是合并集上计算。若在验证集上取最优，0.789 这个数字本身就带有乐观偏倚；即便在训练集上取，也需要在独立数据上复核。文中把它写成"a validated cut-off value for future clinical application"，"validated"一词没有对应证据。

DeepSeek
