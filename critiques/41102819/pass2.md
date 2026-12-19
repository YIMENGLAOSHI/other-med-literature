# SPAmix：混合人群大规模遗传关联研究的可扩展分析框架（Genome Biology，2025）
证据基础：全文（Genome Biology，2025；DOI: 10.1186/s13059-025-03827-9）

## 结论里的比较对象被换掉了

作者说 SPAmix "more accurate than Tractor"，用来支撑的全部是两族裔混合模拟（n = 10,000）；真实数据从未跑过 Tractor。真实数据只与 SPACox、trajGWAS 对话。于是"优于 Tractor"停留在模拟层，而这句话出现在摘要与 Conclusions 的并列位置，读者容易把它当成已在真实数据中成立。

## 377 个 locus 属于发现，不属于复现

三个例子 rs71317817（UBE2E2）、rs4833095（TLR1）、rs10262524（CAV1-CAV2）都是被重新检出的已知信号，作者用 cis-eQTL（如 TLR1 在血液 p = 2.63×10^-284）、CAUSALdb 后验概率、既往 GWAS 作旁证。这些是生物学合理性，不是独立样本复现。真正的复现需要另一套混合人群队列，文中没有；All of Us 只做高血压一个性状，且是"同一批作者换数据再跑一次"，属于内部一致性而非外部验证。

## 增幅的算术基础很薄

All of Us 多族裔 18 个显著 SNP、欧洲亚组 13 个，"38% increase" 落在 5 个 SNP 的差上。两组样本量 188,941 与 112,080 不同规模，事件率 40.4% 与 41.6% 也不同。这个对比既没有置信区间，也没有同规模重抽样的零分布，只能算描述性计数。

## 稳健性主张缺一个实验臂

Discussion 写 "as a retrospective approach, SPAmix is not sensitive to model misspecification"，但全文没有一组"故意错设"的模拟：漏掉强混杂、把基线风险设错、把 PC 数设错。要证明不敏感，需要让模型重复犯错并观察 λ 与 QQ 尾部。作者随后自己补了一句 "could be less powerful"，说明代价存在，只是没量化，摘要与结论也未带这层限定。

## 关键假设靠目视背书

SPAmix 的校准依赖基因型服从 Binom(2, p_ij)。面对质疑，作者的答复是：UKB 用了插补 dosage、未按 HWE 过滤、图上 "it seems no inflation/deflation were observed"。QQ 图中段对尾部偏离不敏感，也没有 genomic control λ、LD score 回归或分层 λ 的数字。用一个"看不出问题"的图形去松动一条分布假设，证据强度与其承担的推论不匹配。

## universal 一词的外延

UKB 以白人为主，作者自己在讨论末尾承认 "UK Biobank may not be the best scenario"。在这个前提下，"universal" 只能读作"同一框架可接二值、定量、生存、有序、纵向五类性状"，不能读作"已在多种族人群中验证"。摘要把 universal 与 "369,314 ... from multiple ancestries" 并排，两个意思容易被合并成一个。

## 缺哪些对照才站得住

一是 SPAmix 限定白人子集对 SPACoxWB，剥离样本量；二是真实混合队列上 SPAmix 对 Tractor 的并跑；三是错设模拟下的 λ 与功效代价；四是不依赖 UKB 的第二套混合人群复现，且需预注册显著性阈值。

DeepSeek
