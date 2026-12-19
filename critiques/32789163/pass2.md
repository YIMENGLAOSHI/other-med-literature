# 全表观基因组分析识别出痴呆风险的 DNA 甲基化特征（*Alzheimer's & dementia*，2020）
证据基础：全文（*Alzheimer's & dementia*，2020；DOI: 10.1002/dad2.12078，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 全篇没有一例痴呆结局，暴露是风险评分

`INTRODUCTION` 把设计说得很清楚："by assessing associations between multiple measures of dementia risk and blood‐based DNA methylation in AD‐free participants"。参与者是没有痴呆的人，结局是甲基化，暴露是三个层面的风险度量：家族史、AD 遗传风险评分、以及四个复合风险评分。

在这个结构下，"dementia risk"不是一个临床结局，而是一组由问卷、体检与基因型拼出来的分数。标题写"DNA methylation signatures of dementia risk"，读者容易把它读成"痴呆的甲基化特征"；实际测到的是"与这些分数相关的甲基化差异"。两者的距离有多大，本文自己给出了一个刻度：CAIDE1 的效应在调整 BMI 后只剩 11/227，也就是说这条"痴呆风险签名"的主体，是与体重指数共享的甲基化变异。

这不是文字游戏。一个以风险评分为暴露的 EWAS，其结论的上限是"该评分的构成变量所对应的生物学过程与甲基化相关"。要跨到"痴呆的发病机制"，需要纵向的结局数据，而本文的讨论把这件事推给了未来："Longitudinal analyses should be performed to assess the pathogenic role of the identified loci."

### 遗传风险评分的关联方向与"风险→甲基化"的叙事相反

AD GRS 是 26 个位点的风险等位剂量按 GWAS 效应加权求和。把它当暴露去回归甲基化，得到的关联在因果图上是"遗传变异 → 甲基化"，中间的"痴呆风险"并不在通路上——GRS 只是痴呆风险的一个工具变量式代理，而它对甲基化的作用几乎全部经由 SNP 本身（cis mQTL）。

本文的 meQTL 分析恰好把这一点测出来了：49 个可测位点里"48 were associated in cis but not trans"，四个 CpG 位点自带 SNP 的位点里有三个显示"potential SNP effect on methylation"，且这三个 SNP 与 GRS 内的最近 SNP 完全或高度连锁（D' = 1、1、0.64）。

把这些结果合起来读，最简约的模型是：GRS 位点上的遗传变异直接改变了局部甲基化，GRS 只是把这些变异重新加权。这个模型不需要"痴呆风险"参与。作者在讨论里把这一步写成了支持："with methylation quantitative trait loci (meQTL) analysis supporting involvement of cis meQTLs"，方向是对的，但紧随其后的解读又回到"AD genetic risk"，例如"these findings suggest this locus to be a plausible AD-risk locus"（指 cg14354618）。一个 trans meQTL 落在帕金森病相关区域，被推为"可能的 AD 风险位点"，依据是"AD 与 PD 的临床与病理有重叠"以及"肥胖与高血糖是痴呆风险因素"——两条都是背景知识，不是本文的数据。

### 三个阴性结果被归因于功效，而它们恰恰最接近"痴呆"这个构念

`Other measures of dementia risk` 一节报告：家族史（FH）在发现集最小 P = 8.47×10⁻⁷、meta 最小 P = 1.15×10⁻⁶、DMR 最小校正 P = 0.439；Li 评分发现集最小 P = 3.91×10⁻⁸（这一处已越过 3.6×10⁻⁸ 的阈值边缘）、meta 最小 P = 1.80×10⁻⁶；Reitz 评分发现集 1.58×10⁻⁶、meta 8.99×10⁻⁷。三者都没有显著关联。

讨论的解释是"Our failure to observe significant associations for these traits may reflect a lack of statistical power, particularly as the samples available for the late‐life dementia risk scores were relatively small"。这句话对 Li 与 Reitz 可能成立（年龄 ≥60 与 ≥65 的参与者在本队列里确实少），但对家族史不成立：家族史是全队列可得的二分类变量，样本量应当最大，而它同样阴性。

家族史阴性这件事本身有信息量：如果血液甲基化真能标记"痴呆风险"，家族史（一个在 AD 遗传学里被反复验证的代理表型）应当是最容易检出关联的暴露之一。本文把它归为功效问题，没有讨论另一种可能——血液甲基化与痴呆风险之间没有稳定的关联。阴性结果被单向解释，是这类研究报告偏倚的常见形态。

### 富集分析的最强信号不是痴呆，而是 BMI 与饮酒

`The CAIDE1‐associated meta‐DMPs were explored using the EWAS and GWAS catalogs. Significant enrichment was identified for 16 EWAS traits/conditions, with "Body mass index [BMI]" being the most significantly enriched (P = 2.96 × 10−118). Two alcohol‐related traits: "alcohol consumption per day" (P = 9.70 × 10−29) and "gamma‐glutamyl transferase" (P = 8.55 × 10−25) also showed enrichment."

这三个 P 值比本文任何"痴呆"相关的富集都强若干个数量级（GRS 那边最强的 GWAS catalog 富集是 AD 或家族史，P = 1.77×10⁻²⁷，且那是用 34 个基因名做的查询，不是位点层面的富集）。作者对酒精这一支做了相当细致的排除：自报饮酒与多表观遗传酒精评分分别作为协变量加入后，效应估计的相关是 r = 0.948 与 r = 0.993，227 个位点里分别剩 166 与 191 个。这个分析是全文方法上最扎实的一段。

但对 BMI 那一支，处理停在"承认"。作者写"Our analyses revealed BMI to be the primary driver"，然后紧接着说"Our findings suggest that the risk factors contributing to the CAIDE1 score and alcohol consumption might confer risk for dementia via independent effects on common pathways"。前半句是数据，后半句是推测。在只有 11/227 个位点独立于 BMI 的情况下，"共同通路"这个说法缺少落脚点：剩下的 11 个位点是什么、是否可重复、是否与任何痴呆相关表型有关，文中都没有跟进。

### 血液与脑之间的距离，用一句"系统性因素"跨过去

讨论对组织问题的处理是一段自我辩护："Although it would clearly be desirable to study DNA methylation in brain tissue, growing evidence highlights the contribution of systemic factors to dementia pathogenesis. Thus methylation studies in the blood are necessary to provide a holistic characterization."

"necessary"这个词用得过重。血液甲基化研究可以提供补充信息，但"必要"需要论证：例如血液与脑在同一批个体的配对数据、或者血液甲基化对脑甲基化的预测能力。本文没有这类数据，能提供的只有旁证——BIN1 的一个高甲基化位点"is located only 31 bp from a site (that failed our quality control) at which increased methylation in the dorsolateral prefrontal cortex has been associated with neuritic plaque burden and AD diagnosis"。

31 bp 的邻近是一个有意思的线索，但它同时包含一个不利的信息：那个脑组织里被报告过的位点，在本文的血液数据里"failed our quality control"。一个是血液与脑的对应问题，一个是质控失败，两件事叠在一起，这条旁证的分量比作者赋予它的要轻。

### 没有给出任何预测性能，却在讨论里指向生物标志物

讨论写"profiling blood methylation permits both longitudinal analyses to characterize the dynamic processes underlying dementia pathogenesis and biomarker identification"。全文没有一例"用甲基化预测痴呆"的分析：没有 AUC、没有训练集与测试集的划分、没有校准、没有与现有风险评分的比较。

这一点与文章的定位有关。若定位是"机制探索"，那么不报预测性能是合理的；若定位包含"生物标志物"，就必须给出性能。文中两处都沾了一点，结果是读者可能记住"血液甲基化可用于痴呆生物标志物"，而支撑这句话的只有关联的方向与显著性。

### "首次"与"最大"两处声明都没有检索与时间限定

结论段写"Here we present the first comprehensive characterization of associations between blood DNA methylation and dementia risk, performed in the largest single‐cohort methylation samples collected to date"。

两处都需要限定。前一句的"first"取决于如何定义"comprehensive"与"dementia risk"（若把单个风险因素的 EWAS 也算进去，本文引言自己就列了 APOE、衰老、肥胖三项既往工作）；后一句的"largest ... to date"是一个随时间失效的判断，没有给出检索时间点，也没有给出比较对象（其它单队列甲基化样本的人数）。这类声明一旦进入引用链，会以"首个/最大"的形式被反复复制。

值得肯定的是与既有文献的对话部分。BIN1 那一段写得相当克制：作者指出自己识别的位点"none of the identified sites directly replicated those identified by previous studies"，然后给出一个 31 bp 的邻近关系和一个非编码 RNA 的假设，并明确写"This hypothesis should be assessed by future studies"。APOE 位点那一句也是同类写法："The APOE locus has not been identified previously by brain‐based epigenome‐wide association studies ... larger samples might be required"。这两处是本篇证据边界处理得最好的地方，问题在于这种克制没有贯穿到摘要与结论。

### 无法核实（需补充材料）

FH 阴性结果的实际样本量与功效；Li 与 Reitz 评分的样本量；BMI 调整后仍显著的 11 个位点清单与其独立复现；血液与脑甲基化的配对或预测数据；任何预测性能指标；"largest single‐cohort"的比较对象与检索时间；cg14354618 的 trans 信号在独立样本中的复现；APOE 位点在更大样本中的检验；家族史与 GRS 的一致性（家族史阳性者是否 GRS 更高）。以上几项分别对应"阴性结果是否只是功效不足""BMI 之外是否还有独立信号""血液能否代表脑""生物标志物是否可行""首次与最大是否成立"五个断言，正文均无对应材料。

DeepSeek
