# 肠道菌群特征用于血吸虫病无创检测的潜力（*Frontiers in Immunology*，2022）
证据基础：全文（*Frontiers in Immunology*，2022；DOI: 10.3389/fimmu.2022.941530，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 两套样本量对不上 56 只小鼠，子集如何划分从未说明

`Mice` 一节写"We purchased 56 male pathogen-free BALB/c mice"，而 Fig 1 的图注是"S. japonicum-infected (n = 24) and uninfected (n = 12) mice"，Fig 2 的图注是"S. japonicum-infected (n=39) and uninfected (n = 17) mice"。36 与 56 是两组不同的分母，前者是后者的子集；56 只对照的 17 只、感染的 39 只合计正好 56，说明 Fig 2 用了全部动物，Fig 1 只用了其中 36 只。正文从未解释为什么 Fig 1 要少用 20 只，也没有说明这 20 只是被排除、还是尚未取材、还是分在另一个时间点。感染设计本身有 5、15、20、60 四条剂量线与 49、56 两个时间点（"infected with 5, 15, 20 or 60 S. japonicum cercariae per individual ... treatment was continued for 7 or 8 weeks"），四剂量 × 两时间点共八格，56 只分摊下去每格约 7 只，而正文没有给出任何一张"剂量 × 时间 × 基因型"的样本数表。没有这张表，读者无法判断 Fig 1 的 36 只是否恰好覆盖了四个剂量，也无法判断"regardless of the treatment on mice"这句是哪来的。

### 随机森林在同一批数据上选特征又算 AUC，没有任何划分

`Microbiome Analysis` 一节写"we conducted random forest algorithms with 500 random permutations described in the previous study"，`Gut Microbiota Features Reflected ...` 一节给出"an AUC of 0.8385 ... and it is 0.9639 for the diagnosis of S. japonicum-infected and uninfected mice"。整条链路是：先用 LEfSe/STAMP 与 Spearman 在同一批样本里挑出 Bacteroides、Blautia、Enterococcus，再用这三个属在同一批样本上画 ROC。这不是诊断试验，而是对已选特征的回代拟合。AUC 0.9639 在这种做法下几乎是必然的：三个特征由数据选出、阈值由数据决定、评价也在同一批数据上完成。正文没有训练/测试划分，没有交叉验证，没有 bootstrap 校正的乐观度估计，也没有给出任何一个 AUC 的 95% 置信区间——而人的那组只有 11 例病例，AUC 0.8385 的区间宽到可能覆盖 0.6 到 0.95。

### 按分类单元设定不同的离群剔除比例，等于按结果调数据

Fig 5 的图注写"The rate of identified outliers of Bacteroides is 10% and the rate of identified outliers of Blautia and Enterococcus is 5%"，Table 1 的脚注写"The rate of identified outliers of the combination of bacteria is 10%"。四个模型用了三档不同的剔除比例，而正文没有说明剔除规则（是按丰度的 z 分数、按马氏距离，还是按 ROC 上的表现反复试出来的）。在 11 例病例、15 例对照的样本里，剔除 5% 意味着去掉约 1 例，剔除 10% 意味着去掉 2 到 3 例；去掉哪一例足以让 AUC 移动 0.05 以上。事后按模型调整剔除比例，是把评价指标当成了调参对象。

### 两段统计说明互相矛盾，组成数据被当作正态变量

`Microbiome Analysis` 一节列出 PERMANOVA、ANOSIM、Wilcoxon-test 等多种方法，`Statistical Analysis` 一节却只写"Data are expressed as the mean ± standard error of the mean (SEM). The differences between groups were analyzed by student's t-test using SPSS 19.0 software"。两段各说一套，读者无法判断某张图的 P 值来自哪一段。更实质的问题是数据类型：16S 相对丰度是组成型数据，既不独立也不正态，用 t 检验比较两个属的相对丰度会系统性高估显著性；文中虽然提到"For range adjustment, all pairwise comparison between two groups was tested using Wilcoxon-test"，但没有说这条规则适用于哪些图，也没有说明是否对组成数据做过中心对数比（CLR）或其他变换。

### 相关矩阵覆盖五个临床变量与上百个分类单元，没有一次多重校正

`Relationships Among Granulomatous and Fibrotic Area and Gut Bacterial Variables in Mice` 一节把颗粒肿面积、纤维化面积、羟脯氨酸、ALT、AST 五个变量与属水平的全部分类单元做 Spearman 相关，Fig 3 的图注写"The circle in color indicates P <0.05, P <0.01 or P <0.001"。以 56 只动物、属水平数十个分类单元计，五个变量就是数百次检验；按 α=0.05 计，即使全部为真零假设，也会有十几个"显著"的相关出现。正文没有 Benjamini-Hochberg 校正，没有把相关结果与随机置换的零分布对比，也没有说明这五个变量之间本身高度相关（纤维化面积与羟脯氨酸、ALT、AST 显然不是独立终点），因而不能当作五次独立验证。Fig 3 因此更像一张筛选图，而不是证据。

### 组合模型的 AUC 低于单特征，三分类与两分类结果完全相同

Table 1 给出的组合 AUC 是：人 Bacteroides+Blautia 0.8308、Bacteroides+Enterococcus 0.8385、Blautia+Enterococcus 0.8701、三者合用 0.8308；小鼠对应为 0.965、0.9446、0.8598、0.9538。两处异常没有被讨论。其一，人的三者合用 AUC（0.8308）与两者合用（0.8308）完全相同、P 值也完全相同（0.007684），说明加入 Enterococcus 后模型没有任何变化——这与正文"the combination of gut microbes could be used for the prediction ... with a high value of AUC"的表述不符。其二，人的 Bacteroides 单特征 AUC 是 0.8385，而 Bacteroides+Blautia 组合降到 0.8308，组合不如单特征，这通常意味着特征之间共线或样本量不足，正文未提。

### 三个 alpha 多样性指标轮换使用，没有一处说明为什么

Fig 1 的正文写"significantly different gut bacterial diversities (based on OTU number)"，Fig S2C 写"a significant difference in gut bacterial diversities (based on the Simpson index)"，Fig 2A 写"significant differences in gut bacterial diversities (based on Shannon index)"。三个指标分别是丰富度、均匀度加权与信息熵，对同一批数据的判断可以不同：OTU 数目只看"有多少种"，Simpson 更看重优势菌，Shannon 对稀有种更敏感。作者在三处各换一个指标，正文没有解释这种轮换的依据，也没有把三个指标同时报出来让读者看结论是否一致。这在菌群研究里是一个具体的方法学问题：如果换指标才显著，换指标才不显著，结论就会随指标而变。正确的做法是预先指定一个主要指标，其余作为敏感性分析，并在补充材料里给出全部三个指标的图。

### 无法核实（需补充材料）

每个剂量组与时间点的实际小鼠数；Fig 1 那 36 只与 Fig 2 那 56 只的取舍依据；随机森林的特征重要性排序、树的数目与调参过程；AUC 的 95% 置信区间与 DeLong 检验；是否有训练/测试划分或交叉验证；离群剔除的具体判据；OTU 聚类所用的参考数据库与版本；alpha 多样性稀疏化深度；人类样本的既往研究出处与再分析的伦理覆盖。以上信息在正文与可见补充材料中均未给出。

DeepSeek
