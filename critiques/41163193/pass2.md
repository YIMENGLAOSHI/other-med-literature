# 用 FIND 模型在人类近期适应背景下区分变异的有害性与性状调节效应（*Genome Biology*，2025）
证据基础：全文（*Genome Biology*，2025；DOI: 10.1186/s13059-025-03843-9，PMC 正文 HTML）

## 第二遍：证据强度与结论边界

### 七成八的 VUS 被判为有害，这个数字本身就值得停下来

`FIND offers fine-grained reclassification for ClinVar variants` 一节的核心数字是"In our analysis of 1,078,756 VUSs recorded in ClinVar (2023–12–30 version), 78% were identified by FIND as deleterious and 18% as trait-modulating variants, with the remaining 4% categorized into the other two classes"。临床遗传学对 VUS 的经验是：随着证据积累，大多数 VUS 最终被重新分类为良性或可能良性，只有少数升级为致病。一个模型把近八成的 VUS 判为有害，与这一经验方向相反。作者对另一处类似现象的解释是"even within the ClinVar likely benign variant set, FIND still predicted a significant proportion as deleterious. This discrepancy could be due to ClinVar's reliance on ..."，把偏差归给数据库标签。这个解释有可能对，但在给出校准分析之前，更自然的解释是模型输出的先验偏移。这一段是全文与临床距离最近的地方，也是最应该给校准曲线的地方。

### 有害性不等于致病性，作者承认了，但结论没跟上

讨论里写得很清楚："the FIND_D model assesses the 'potential of deleteriousness' rather than the 'potential of pathogenicity', although these two properties are highly correlated"，并补了一句"interpretations of variant obtaining FIND_D type and its predictive scores require further integration of genetic statistics, phenotypic data, and clinical information"。这段话是恰当的限定。但摘要写"Applying FIND to the interpretation of clinical variants demonstrates its substantial potential in reclassifying variants of unknown significance"，结论段写"FIND demonstrates strong potential to reclassify variants of uncertain significance, effectively bridging evolutionary insights with biomedical relevance"。摘要与结论都没有带上那句"需要结合遗传统计与临床信息"，读者拿到的印象是"这个分数可以直接用来重分类 VUS"。对一个面向临床的工具，这个落差是实质性的。

### 跨人群泛化只被一个方向的结果支撑

训练用的 class I 来自"GWASs in individuals of European (EUR) ancestry"，作者自己也写"This ancestry-specific training dataset raises concerns about the model's generalizability and its performance in classifying variants from other ancestry"。测试的结果是"slightly higher performance on the AFR ancestry dataset compared to the EUR and EAS datasets"，解释是"favorable variants identified in the AFR cohort using DeepFavored are more easily distinguished from neutral variants within this dataset"。这个解释其实是在说：非洲人群的测试集更容易，而不是模型在非洲人群上更准。跨人群泛化的真正检验应当是"用 EUR 训练、在 EAS 或 AFR 的真实 GWAS 因果集上评估"，而本文的 EAS/AFR 正样本来自 GWAS Catalog 的显著变异（"3,643 variants were identified in individuals of East Asian ancestry (EAS), 83,494 in those of EUR, and 92,175 in the overall population"），这些是关联信号而非因果变异，含大量搭车位点。用含噪的正样本去评估，得到的"AUC 相近"既可能是真的稳健，也可能是噪声把差异抹平了。

### 十七种工具的比较混着"信息叠加"与"新原理"

`Fig. 3A` 的比较里，FIND 用到 289（或 906）个特征，其中明确包含"genome-scale deleteriousness/pathogenicity scores (including Eigen, PAFA, and ReMM scores)"与进化指标（GERP、priPhyloP、mamPhyloP、bStatistic）。也就是说，被比较的十七种工具里至少有三种（Eigen、ReMM、CADD 类分数）本身就是 FIND 的输入特征。在这样的设定下，FIND 表现更好在很大程度上是"把对手的答案也当作输入"的结果，这在堆叠模型里是正常的，但不能被读成"FIND 的原理优于这些工具"。要分离这两件事，需要做消融实验：把 Eigen、ReMM 等既有分数从特征集中去掉，看性能掉多少；或者只用手工特征训练一个简单模型作为基线。文中做的是"feature reduction strategies, including correlation-based filtering and L1 regularization"，结论是"did not significantly improve"，这与"去掉既有分数后是否仍优于它们"是两个不同的问题。

### 演化区的分析有样本选择问题

`Fig. 4C` 与 `Fig. 4D` 比较 HAQER 与 HAR 区域内变异与侧翼区变异的分类比例。HAQER 是"human ancestor quickly evolved regions"，HAR 是"human accelerated regions"，两者都是经过挑选的、在人类谱系上异常的区域，其变异谱与全基因组不同（例如 HAR 通常高度保守、变异稀少）。在这样的区域里，"变异更常被判为 F"或"更常被判为 D"既可能是模型的真实信号，也可能只是因为这些区域的变异类型组成不同（更少的 missense、更多的调控区变异）。文中没有按变异类型分层，也没有做与匹配对照区（GC 含量、基因密度、重组率匹配）的比较，只有"flanking regions"作为对照，而侧翼区在序列组成上与目标区高度相似，作为对照偏保守也偏弱。

### 四分类的必要性没有被直接检验

论文的立论是"传统二分类不足以刻画适应与疾病易感之间的权衡"，因此提出四分类。这个立论在概念上有说服力，但文中没有做一个关键的对比：把 FIND 的四类输出合并成二分类（D 对其余），与"二分类模型 + DAF 分层"相比，性能是否真的更好？`Fig. 3B` 与 `Fig. 3D` 的两组对比（GWAS Catalog 对 ExWAS、DeepFavored 对 ClinVar）用的是 FIND 的某一类分数与既有工具比，没有与"同样的特征 + 二分类标签"的消融模型比。缺了这一组，"四分类带来分辨率的提升"这一核心主张就只有间接支持。

### 特征归因告诉我们模型在看什么，不告诉我们模型学到了什么

`Fig. 5` 用 SHAP 给出十五个关键特征，并写"Freq100bp contributed most significantly to the FIND_I model, indicating its relevance in identifying favored alleles"。Freq100bp 是"每 100 bp 的突变频率"，LND 是"局部核苷酸多样性"，这两个特征都与"该区域变异多不多"直接相关。模型用它们来识别 class I，意味着 class I 的判定在很大程度上依赖"所在区域的变异密度"，而变异密度又受选择、重组率、测序质量与比对难度共同影响。SHAP 值能说明模型依赖哪些输入，不能说明这些输入与"性状调节"之间有因果联系。文中把归因结果写成"identifying new features that enhance the model's interpretability"，interpretability 这个词在这里指的是"可解释模型为什么这样判"，不是"解释了生物学"。

DeepSeek
