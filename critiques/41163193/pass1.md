# 用 FIND 模型在人类近期适应背景下区分变异的有害性与性状调节效应（*Genome Biology*，2025）
证据基础：全文（*Genome Biology*，2025；DOI: 10.1186/s13059-025-03843-9，PMC 正文 HTML）

## 第一遍：模型设计与统计

### 平衡的四类训练集与全基因组的真实先验不是一回事

正文写"We constructed a training dataset comprising approximately two million variants, ensuring a balanced representation across four distinct categories"。四类各占四分之一，这是分类器训练的常规做法，但它与基因组的真实分布相差极远：在全基因组里，固定变异与中性变异占绝大多数，真正有害的变异是少数，而"trait-modulating"这一类在定义上就是稀少的。用一个四类等量的训练集训练出来的模型，其输出的四类概率反映的是"在平衡先验下哪一类更可能"，不是"在全基因组先验下哪一类更可能"。作者随后把这些概率转换成 PHRED 分数并在全基因组尺度上比较（"An ensemble average of FIND model was then applied to score all possible single nucleotide variants (SNVs), totaling over 8.6 billion"），却没有做任何先验校正或校准（calibration）分析。这一点在临床应用那一节产生了直接后果：`Fig. 6A` 报告"in our analysis of 1,078,756 VUSs recorded in ClinVar (2023–12–30 version), 78% were identified by FIND as deleterious"。判为有害的比例如此之高，与"VUS 中多数最终被证实为良性"这一临床常识相悖，而作者把这一现象归因于"ClinVar's reliance on ..."，没有考虑先验错配这一更简单的解释。

### 构建训练标签时用了与论文主张相反的单因果假设

`GWAS causal variant fine-mapping` 一节写"We employed the FINEMAP ... This tool was applied individually to each LD block and associated trait, with assumption that there is a single causal variant within each LD block"。而论文的核心叙事恰恰是"复杂位点里多重因果普遍存在"（引言与讨论反复强调 LD 污染使精细定位困难）。用"每个 LD 块只有一个因果变异"的假设去生成 class I 的标签，会把同一 LD 块里其余真实因果变异排除在正样本之外，也会把搭车的非因果变异误标为因果。作者在局限里承认"the inclusion of non-causal GWAS variants in the FIND_I category"，但没有说明这个假设对标签质量的定量影响。对一篇以"提升分辨率"为卖点的模型论文，训练标签的噪声水平应当给出估计。

### 微平均的 AUC 不能与二分类工具直接比

`Fig. 2A` 的图注写"ROC and area under the receiver operating characteristics curve (AUROC) for FIND model ten-fold cross-validation evaluation (micro score was calculated because of four-classification task)"，给出的数字是平均 AUROC 0.970 与 AUPR 0.926。微平均在多分类任务上把四个类的预测合并成一个二分的"对/错"问题，在类别平衡时它近似于准确率，因此 0.970 这个数字比二分类工具常见的 0.8 到 0.9 看起来高很多，但两者不可比。正文另写"our TabNet model showed improvements in predictive accuracy ranging from 6.6% to 17.2% over ensemble learning methods such as AdaBoost and conventional logistic regression model"，这个区间是"六个指标里的最小到最大"还是"某一指标在不同数据集上的范围"，正文没有说明；对比的基线也只有 AdaBoost 与逻辑回归两种。

### 特征数在两处相差三倍

结果一节写"we systematically computed and integrated 289 variant annotation features across the entire genome"，`Fig. 1D` 的图注也写"Heatmap of 289 features"。方法一节却写"There are a total of 906 features after feature engineering and subsequently utilized for model training"。289 与 906 之间是三倍多的差距，可能的解释是前者指"原始注释特征"、后者指"独热编码与扩展后的矩阵列数"，但正文没有任何一句话把这两个数字连起来。对一个以"特征工程"为方法核心的论文，特征数的定义必须唯一，否则读者无法判断 `Fig. 5` 的 SHAP 归因（"a union of 15 critical features"）是在哪个层级上做的。

### 用 DAF 派生量去验证由 DAF 定义的类别

`FIND captures evolutionary footprint under recent human adaptation` 一节用两个统计量做验证："The DDAF is the difference in the frequency of derived alleles between the EUR and other four populations"与"Weir and Cockerham's fixation index (FST)"。问题在于类别的定义本身就建立在 DAF 上：class F 的定义是"a DAF of at least 95%"，class D 的定义与"deleterious alleles depleted in fixed regions"相关，class I 被描述为"alleles that have adapted ... exhibit a susceptibility or resistance"。用 DDAF 与 FST 去验证这些类别，等于用频率去验证由频率定义的标签，`Fig. 4A-B` 那个"striking decay"在数学上接近必然。真正独立的验证应当是功能实验、表型关联或独立队列的适应性表型，而不是同一套 1KGP 频率数据的另一种汇总。

### 致病性验证集小到无法给置信区间

`Fig. 3F` 的两组数据是"44 pathogenic variants, 58 benign variants from ClinVar"与手工程整理的"43 high-confidence pathogenic non-coding regulatory variants, supported by functional experimental evidence, alongside same 58 benign non-coding variants"。在这个规模上算出的 AUPR 0.906 与 AUROC 0.882，置信区间会很宽；一枚变异的位置变化就可能让 AUC 动几个百分点。文中没有给自助法置信区间，也没有给两两工具之间的显著性检验（如 DeLong 检验），却写"FIND_D exhibited a considerable advantage ... surpassing commonly used tools for predicting non-coding pathogenic variants such as CADD, ReMM, and FATHMM-XF"。同样的规模问题出现在 `Fig. 3A` 的四分类测试集："446 random variants from each filtered data category"，共约一千八百个变异，用来比较十七种工具。

### 十七种工具的 PHRED 尺度不能直接放在一张热图上比

`Fig. 3A` 与 `Fig. 3C` 是十七种工具加 FIND 的 PHRED 分数热图，`Fig. 6B-D` 又把五种工具的 PHRED 分布放在一起做 Wilcoxon 检验。各家工具的 PHRED 变换虽然都是负十倍的 log 变换，但底数的来源不同（有的是 1 减累积频率，有的是相对某个参考集的比例），尺度并不通用。把不同工具的 PHRED 值放进同一张热图做相对排序，结论"FIND_D scoring the highest"可能反映的是各工具 PHRED 分布的偏移，而不是判别力的差异。要比较判别力，应当用同一批阳阴样本上的 AUROC 或 AUPR，而不是比较分数本身的绝对高低。

DeepSeek
