# 应用纳米孔测序快速鉴定呼吸机相关性肺炎相关病原体（*Respiratory Research*，2021）
证据基础：全文（*Respiratory Research*，2021;22:310；DOI: 10.1186/s12931-021-01909-3）

## 第二遍：证据强度、偏倚与结论边界

### VAP 没有病理学金标准，输出只能是"一致性"而不是"敏感度"

VAP 的临床诊断本身依赖影像加临床指标，作者采用的正是 2018 年中国指南的复合标准，全文没有尸检、肺活检或任何独立验证。在这种情形下，Table 4 与摘要里的 "sensitivity"、"specificity" 严格来说只能表述为"与一个复合临床参考的一致性"。摘要写成 "the average sensitivity of metagenomic sequencing was approximately 2.4 times higher than that of clinical culture (89.15% vs. 37.77%)"，把一个方法学一致性问题转写成了效能优势。措辞的后果很具体：读者会认为"测序能查出培养查不到的病原"，而实际能说的是"测序与一个包含测序本身的复合标准更吻合"。

### 停止测序的规则把临床预期写进了结果

Methods 写 "Sequencing was continued for 1–2 h after the pathogens may cause VAP ... were identiﬁed. If no more pathogenic bacteria were detected, sequencing was stopped"，而"可能的 VAP 病原"是 "determined by clinicians from Respiratory Department of PUTH"，依据是既往研究与本院分离谱。也就是说，测序在"预期病原出现"之后再跑 1–2 h 才停。这条规则会系统性地提高与培养及临床判断的一致性：预期之外的病原得到的测序深度更少，被漏掉的机会更大。它同时让"5–6 h"这个时间指标依赖于阅片者的预期，而不是一个预先设定的测序深度或时长。诊断准确性研究要求指标试验独立于参考标准，这条规则恰好相反。

### "平均敏感度"是把七个不同分母的数字等权相加

Table 4 的逐病原培养敏感度为：A. baumannii 73.53%、P. aeruginosa 68.75%、K. pneumoniae 53.33%、S. aureus 18.75%、S. maltophilia 50%、S. pneumoniae 0%、E. coli 0%；七项相加为 264.36，除以 7 恰为 37.77%，与正文报告的"平均"完全吻合。同样，测序的七项（88.23、75、73.33、87.5、100、100、100）相加为 624.06，除以 7 得 89.15%。两处"平均"都是未加权算术平均。各病原的阳性例数不同、人群中的患病率不同，等权平均既不是任何人群的参数，也不对应任何临床决策场景。更值得单独提出的是 S. aureus：培养敏感度 18.75%（4.97–46.31%），而测序为 87.5%（60.41–97.8%），相差近五倍，这个差异最可能是培养法的固有缺陷（既往抗菌药物暴露后培养转阴），但作者没有单独讨论，只把它并入"平均 2.4 倍"里。

### 置信区间很宽，四格表不在正文

83 例分摊到 7 个病原后，每一格的阳性例数都很少：S. pneumoniae 培养敏感度 0%（0–53.71%），S. maltophilia 50%（20.14–79.86%），S. aureus 18.75%（4.97–46.31%）。这些区间宽到无法支持任何"优于/劣于"的判断。全文没有预先的样本量估算，也没有在正文给出每个病原的 TP/FP/FN/TN 四格表（据称在 Additional file 2），因此读者无法从正文复算任何一个百分比。对一项结论为"测序优于培养"的研究，四格表是比百分比更基础的信息。

### 外推边界：七个病原、一个中心、一段 16 个月

纳入的是 2019 年 9 月至 2020 年 12 月北京大学第三医院呼吸 ICU、综合 ICU 与急诊的成人患者；检测范围限定为 7 个细菌（A. baumannii、P. aeruginosa、K. pneumoniae、S. aureus、S. maltophilia、S. pneumoniae、E. coli），不含真菌、病毒、结核、厌氧菌，也不含耐药基因。Introduction 用 "these methods can only be used for speciﬁc pathogens and are not useful for the detection of unknown pathogens" 来衬托纳米孔测序的优势，但本文的判读流程只对这 7 个病原出结论，Kraken2 的分类结果如何映射到这 7 个种、阈值如何应用，方法节只写 "Kraken2 (v2.1.1) was used for sequence classiﬁcation"，没有数据库名称、版本与置信阈值。因此"可检测未知病原"这一引言的卖点，在本文的方法里并不存在。还有一层人群层面的边界：入组要求机械通气超过 48 h 且"疑似 VAP"，而 Discussion 自己指出"for patients with tracheal intubation for 48 h or more, the types of pathogens in the lower respiratory tract decreased with the extension of intubation time"，即插管时长本身会改变病原谱。本文没有按插管天数分层，也没有报告入组时的抗菌药物使用情况——对一项要"指导经验性用药"的方法，用药史是必须记录的分层变量。

### 阴性对照处理了，但结果从未报告

Methods 说 "Sterile saline solution was collected by aspiration through the sputum aspirator as a negative control, and the negative control was processed in parallel with the study samples"。这一设计是对的，对 mNGS 这类极易受试剂与环境污染的方法尤其必要。但全文没有任何一处给出阴性对照的 reads 数、分类结果或是否出现这 7 个病原的信号。既然阳性判定用的是"1 条 reads 且占病原基因组的 1%"这样低的门槛，阴性对照的背景水平就是判断假阳性的基准；缺了它，"特异度 98.8%"缺少最直接的支持。这一缺失还影响另一个结论：作者把 6 例培养阴性而测序阳性的 S. pneumoniae 归因于"培养法难分离 + 皂素损耗"，却没有排除"这 6 例是低门槛判读下的背景信号"这一可能，而后者正是阴性对照能够回答的问题。

### 无法核实（需补充材料）

每个病原的四格表与阳性例数；阴性对照的测序结果；Kraken2 数据库与置信阈值；测序深度是否足以覆盖低丰度病原；S. aureus 培养与测序差异的原因（是否做过既往抗菌药物暴露的分层）；7 个病原之外是否观察到其他病原及其处理方式——均无数据，本批判无法核实。

DeepSeek
