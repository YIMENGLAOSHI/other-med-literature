# 海马组织转录组全关联研究与阿尔茨海默病神经生物学通路分析（*PLoS Genetics*，2021）
证据基础：全文（*PLoS Genetics*，2021；DOI: 10.1371/journal.pgen.1009363）

## 第二遍：证据强度、偏倚与结论边界

### "两个 novel genes"的宣称需要更严格的比较标准

摘要称找到了"two novel genes (PTPN9 and PCDHA4)"，意思是这两个基因是首次被 AD-TWAS 关联到。但"novel"这个词的定义需要明确：是首次出现在 AD 已知基因列表中？还是首次在海马 TWAS 中出现？还是首次被精细定位为 causal？文中只在 Results 末尾写了"A POE...showed PTPN9 and PCDHA4 were not reported in previous AD-GWAS studies"，但没有系统回顾所有已发表的 AD-TWAS 研究来确认它们是真正的 novel——2021 年之前至少有 5 个已发表的 AD-TWAS（Brain xQTL，MAF，MetaXcan，GAMMA-TWAS，IGAP 自己的 tissue-specific TWAS），作者只引用了 4 篇，且没有做系统性排除。更重要的是，APOE 是 AD 最经典的基因之一，本文 TWAS 自然找到了 APOE，但作者没有在标题或摘要中提及 APOE 的重现，而是把重点放在 novel genes 上——这是典型的 cherry-picking，只挑"看起来新"的结果。

### 海马组织特异性的结论被其他亚皮层组织的比较弱化

作者在 Results 的"Specificity for hippocampal tissue"段落中比较了 4 个亚皮层组织（amygdala, caudate, nucleus accumbens, putamen）的 TWAS 结果，声称"这些 genes are functionally related to ..."但正文没有直接给出"24 个海马 TWAS 基因中有多少在其他 4 个组织中同样显著"的交叉列表。图 4 的 Manhattans 只能视觉上看出一些重叠，但缺乏量化统计：如果 24 个基因中有 15 个在 amygdala 中同样显著，那 "hippocampus-mediated" 的特异性就会大幅降低。作者只在 Results 里写了"we also investigated the associations ... in four other subcortical tissues"——这句话既没有说结果，也没有得出"是否海马特异"的结论，只是把分析做了但不报告结果方向。

### 发现 GWAS 的样本量包含 AD-by-proxy 个体

discovery GWAS meta-analysis 写"71,880 AD or AD-by-proxy and 383,378 controls"。"AD-by-proxy"指的是有 AD 家族史但自身未确诊 AD 的个体（UKBB 中常用的 proxy case 定义）。把 AD-by-proxy 与临床确诊 AD 合并做 TWAS，会稀释真正的 AD 遗传信号——AD-by-proxy 的遗传风险是概率性的（家族中有 AD 病例但本人无症状），与确诊 AD 患者的遗传效应量不同。作者没有报告"仅用临床确诊 AD vs 对照"的 TWAS 结果，也没有敏感性分析检验 AD-by-proxy 对发现的影响。

### GWAS summary statistics 来自 meta-analysis，存在项目间异质性

discovery GWAS 汇总数据来自 PGC-ALZ、IGAP、ADSP 和 UKBB 四个项目的合并。四个项目的 AD 定义（临床标准？病理标准？两者都用？）、种族构成、样本年龄范围、基因分型平台、imputation reference 都不同——简单的 fixed-effect 或 random-effect meta-analysis 合并这些不同来源的 summary statistics，会引入 heterogeneity。TWAS 中的 SNP-AD association 是从这个合并的 summary statistics 中计算 z-scores， heterogeneity 未被评估。如果某些 SNP 的效应量在不同项目中方向相反（真实的 heterogeneity），合并后的 z-score 会被错误放大或抵消。

### Mediation analysis 的因果推断边界

作者用 ADNI 数据做 mediation analysis，声称"hippocampal volume mediated the effect of hippocampal gene expression (QPCTL and ERCC2) on AD"。但这是横向数据（ADNI baseline MRI + 基因表达预测 + AD 诊断），不是纵向数据。Mediation analysis 在横向数据中无法真正区分 X→M→Y 与 Y→M→X（AD 导致海马萎缩，海马萎缩导致表达变化）或 M→X→Y（表达变化是海马萎缩的下游结果而非上游原因）。作者虽然用了"mediation"这个在统计学上有明确定义的术语，但横向数据下的 mediation 只能给出"与因果模型 X→M→Y 一致"的结果，不能证明这个方向。正文中没有讨论 mediation 的方向性局限，容易让读者误读为因果链已建立。

### 无法核实（需补充材料）

系统性文献回顾确认 PTPN9 和 PCDHA4 是真正的 novel gene 的方法和结果；24 个海马 TWAS 基因在其他 4 个亚皮层组织中的显著性状态的量化表格；sensitivity analysis 结果（排除 AD-by-proxy 后的 TWAS 结果是否仍显著？）；GWAS meta-analysis 的项目间 heterogeneity 评估（I² 统计量或 fixed vs random effect 的选择依据）；ADNI mediation analysis 使用的具体模型和 bootstrap 检验参数；QPCTL 和 ERCC2 这两个基因的具体功能注释和它们如何可能影响 AD 病理的机制假说——这些决定"24 个 AD 相关基因是否可信"的关键信息，正文均未提供，本批判无法核实。

DeepSeek
