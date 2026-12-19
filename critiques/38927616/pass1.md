# 全基因组测序在中国家族性肌萎缩侧索硬化患者中鉴定出 KIF5A N 端结构域新突变（*Genes*，2024）
证据基础：全文（*Genes*，2024；DOI: 10.3390/genes15060680）

## 第一遍：研究方法与统计

### 分母被悄悄放大了三倍多

摘要与结果的开头都是同一句式："we conducted whole-genome sequencing to screen genes in 34 Chinese familial ALS (FALS) probands"，随后 Results 3.1 写"Among the cohort of 127 FALS probands, only a single rare heterozygous missense mutation (p.K29R) was identified"。127 例中只有 34 例做了 WGS，其余 93 例按 Methods 2.2 只对 SOD1、FUS、TARDBP、C9orf72 四个最常见基因做了片段长度与重复引物 PCR 加 Sanger 测序。也就是说，"127 例中只发现 1 例 KIF5A 变异"这句话的分母应是 34，不是 127。这个差别直接影响读者对"KIF5A 在中国 FALS 中很罕见"这一结论的量化理解：1/34 与 1/127 相差近四倍。

### 全文没有统计方法一节

这是一篇以基因为单位的观察性研究，通篇没有"Statistical analysis"小节，没有给出任何检验、置信区间或效能计算。Methods 2.4 用 114 个 ALS 相关基因、按 ACMG 分级加多种预测软件筛选变异，但"多少个变异被保留、每个样本平均剩下几个候选、这些候选如何排序"没有任何汇总数字——Supplementary Table S2 只列了 114 个基因的清单，没有列每个先证者的候选变异表。对一项宣称"筛遍全基因组"的工作，这条信息是复现的核心。

### 频率论证缺一个对照

正文给出 gnomAD v4.0.0 中该变异见于 2 名东亚人、频率 0.00005038。按这个频率，34 例先证者中期望携带者约为 34 × 2 × 5.04×10⁻⁵ ≈ 0.003 人；发现 1 例本身并不构成"富集"的统计证据，尤其在样本仅 34 例、又没有东亚对照队列的情况下。要说明"该变异在 FALS 中富集"，需要病例对照（如 500 例以上东亚对照）或负担检验（burden test），本文两者皆无。作者在讨论中也承认样本量限制，但摘要与结论没有带上这条限制。

### 预测工具的结果被挑着引用

Table 3 列了 PolyPhen、MutationTaster、FATHMM、M-CAP、REVEL、CADD、PhyloP100way、phastCons100way 八项。正文只写"Both CADD and M-CAP models indicated that this mutation is likely to be pathogenic"，并引 PhyloP 5.85 说明保守性高。同一张表里，PolyPhen 的得分是 0.012（判为 Benign）、FATHMM 为 T（Tolerated）、REVEL 为 0.243（偏低）、MutationTaster 为 NA。八个工具里至少三个明确不支持致病，正文一个都没有提。这种"只报支持性证据"的引用方式，是本文最容易被忽视、也最影响结论的一处。

### 分离分析实际上无法提供连锁信息

家系中只有先证者与其子（35 岁、无症状）两人做了验证，先证者患病兄弟的血样未取到。两名携带者中只有一人患病，且先证者 60 岁起病——这意味着在该家系里，携带与患病之间只观察到一次减数分裂事件，LOD 值接近 0。作者在讨论中承认"segregation analysis … lacks comprehensiveness"，这是诚实的；但结果段仍把它写成支持性证据（"The same mutation was found in the patient's son"），读者容易把它读成共分离。

### WGS 的技术参数不全在正文

Methods 给了平台（BGISEQ-500）、读长（100 bp）、每样本平均 1354 M reads、比对（BWA 0.7.15）、变异检测（GATK 3.6）与 CNV 检测（CNVnator 0.4，bin 100 bp）。缺的是每样本的平均深度与覆盖率（称在 Supplementary Table S1）、变异位点的实际覆盖深度、以及 Sanger 验证的引物与产物信息。以 100 bp 的 bin 做 CNV 检测，在 30× 左右的 WGS 上噪声很大，本文没有报告 CNV 的验证方法（qPCR 或 MLPA），而 Table 1 的表头偏偏写着"Patient Carrying KIF5A p.K29R Variant and CNV"。

### 一个从未被描述的 CNV

Table 1 的表头把先证者列为"KIF5A p.K29R Variant and CNV"，脚注也专门定义了"CNV, copy number variation"，但 Results 与 Discussion 中没有任何一段描述这名患者携带的拷贝数变异：它在哪个染色体区段、多大、包含哪些基因、是否被判为致病、是否与 ALS 相关。与此同时，正文写"No pathogenic variants in other candidate genes were found in the proband"。一处说"没有其他致病变异"，一处用表头标注"and CNV"，两者需要一句解释才能并存。如果该 CNV 是良性的，应当写明；如果它涉及 ALS 基因，那么把表型全部归给 KIF5A p.K29R 就不成立。

### 表型比较没有对照设计

先证者的起病年龄 60 岁、生存 68 个月，被与本研究队列的均值（起病 41.86 ± 13.25 岁、生存中位 54 个月）以及文献报告的中国 ALS 患者中位生存 33 个月相比，得出"delayed onset, prolonged survival"。这是单个病例与两个不同参照系的比较，没有匹配、没有区间、没有检验；而作者在同一段里又写 60 岁"is consistent with a prior study that found the median age at onset for Chinese ALS patients to be 52 ± 12 years"。同一段文字既说"与既往一致"，又说"延迟起病"，两个结论相互削弱。

DeepSeek
