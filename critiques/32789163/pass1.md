# 全表观基因组分析识别出痴呆风险的 DNA 甲基化特征（*Alzheimer's & dementia*，2020）
证据基础：全文（*Alzheimer's & dementia*，2020；DOI: 10.1002/dad2.12078，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 发现集与复现集用了两套不同的模型，同一批效应在两边含义不同

`Epigenome-wide association studies` 一节把两个样本的模型并列写出。发现集是"CpG site (M-values pre-corrected for relatedness, estimated cell count proportions, and processing batch) ∼ dementia risk measure + age + sex + smoking status + pack years + 20 methylation principal components"。复现集是"CpG site (M-values) ∼ dementia risk measure + age + sex + smoking status + pack years + estimated cell count proportions (granulocytes, natural killer cells, B lymphocytes, CD4+ T lymphocytes, and CD8+ T lymphocytes) + processing batch + 20 methylation principal components"。

区别在于：发现集把亲缘、细胞比例与批次当作"预校正"从结局里扣掉，复现集把细胞比例与批次当作协变量放进模型。两种做法在无交互、线性、无测量误差的理想情形下近似等价，但在这里有两处不等价。

其一，"预校正"通常是拿残差（或把协变量回归掉后的值）当结局再做回归，这会改变结局的尺度与残差方差，而 limma 的经验贝叶斯收缩依赖残差方差结构；两批数据的方差结构不同，同一阈值的含义就不同。其二，发现集的细胞比例校正只有一句"estimated cell count proportions"，没有列出估计的细胞类型；复现集却逐一列出了五种（granulocytes、NK、B、CD4+、CD8+）。若两批用了不同的参考面板或不同的细胞类型集合，"校正后的甲基化"就不是同一个量。

这直接影响复现率的解读。AD GRS 的 32 个发现集 DMP 里有 31 个"replicated"，复现阈值是"a Bonferroni-adjusted threshold of 0.05/no. sites assessed"。用两套不完全同构的模型得到一个 97% 的复现率，这个数字的说服力取决于两个模型是否测量同一个东西，而正文没有做这一层比较。

### 五个风险表型各自扫了一遍，没有统一的族错误率

本研究一共做了五组 EWAS：AD 遗传风险评分（GRS）、CAIDE1、CAIDE2、痴呆家族史（FH）、Li 与 Reitz 两个晚发风险评分——实际上是六组。每一组都独立地走完"发现集 → 复现集 → meta 分析 → DMR → 富集"这条流水线，每一段都有自己的阈值：EWAS 用 P ≤ 3.6×10⁻⁸，meta 分析同一阈值，DMR 用 Bonferroni 0.05，meQTL 用"P ≤ 5 × 10−8/49"，GWAS catalog 富集用"P ≤ 1.26 × 10−5 (0.05/3980 traits assessed)"，EWAS catalog 用"P ≤ 3.31 × 10−4 (0.05/151 traits assessed)"，GO 用"P ≤ 2.20 × 10−6"（22,750 个术语），KEGG 用"P ≤ 1.48 × 10−4"（337 条通路）。

每一处内部都做了校正，但六组表型之间没有。在六次全基因组扫描里，至少一次出现某种信号的概率远高于单次；而本文的叙事正是"有的表型有信号（GRS、CAIDE1/2）、有的没有（FH、Li、Reitz）"。把这六组结果并列陈述时，没有说明是否对"六组表型"这一层做过多重比较控制，也没有说明阴性结果是否被用来定义"有信号"的门槛。

CAIDE1 与 CAIDE2 的关系还带来一层冗余：CAIDE2 的 59 个 meta-DMP 里有 54 个同时被 CAIDE1 找到（"Fifty-four of the CAIDE2 meta-DMPs were also identified by the CAIDE1 meta-analysis; given this overlap, subsequent analyses focus on CAIDE1"）。两个评分高度共线，把它们当成两次独立的发现会夸大证据量。

### 68 个 GRS 相关位点里 67 个落在构成 GRS 的 26 个位点附近

这是全文最需要摊开算的一笔账。AD GRS 由 26 个全基因组显著位点的 lead SNP 加权求和而成（"The AD GRS was calculated using the lead single nucleotide polymorphism (SNP) from each of the 26 genome-wide significant loci"）。结果段写"Sixty‐one of the 68 meta‐DMPs were located within 18 of the 26 genome-wide association study (GWAS) loci used to produce the GRS, with six of the remaining seven being located within 30 kb of one"，讨论开头又说"All but one of the loci associated with the AD genetic risk score (GRS) were located within 30 kb of the ... GWAS loci"。

也就是说，68 个位点里只有 1 个不在 GRS 位点附近。一个由 26 个 SNP 的剂量相加构成的评分，与它自己那些 SNP 附近的甲基化位点相关，这在机制上最简约的解释是：这些 SNP 本身就是 mQTL，评分只是把这些 mQTL 的等位剂量重新加权了一次。用 GRS 做暴露，等于用一个多位点 mQTL 指数去回归甲基化，得到的自然是 mQTL 图谱，而不是"痴呆风险的甲基化签名"。

作者显然意识到了这一点，并做了三步应对：meQTL 分析（49/68 个位点可做，"of these, 48 were associated in cis but not trans"）、CpG 位点上自带 SNP 的四个位点的密度图（三个显示"potential SNP effect"）、以及与 GRS 内最近 SNP 的连锁不平衡检验（"D' = 1 for cg02887598 and cg16618979, and D' = 0.64 for cg12568536"）。

这三步的结果指向的方向对本文不利：48 个位点的关联可以由 cis 遗传变异解释，三个自带 SNP 的位点与 GRS 中的 SNP 完全连锁。真正剩下的只有 cg14354618（AP001979.1）这一个 trans 信号，而它落在 19 号染色体的一个与帕金森病相关的区域，与 AD 的关系是推测。换句话说，本文关于"AD 遗传风险与甲基化相关"的证据，在扣掉遗传变异对甲基化的直接作用之后，只剩一个位点。

### CAIDE1 的 227 个位点在调整 BMI 后只剩 11 个

`Sensitivity analyses` 一节写"Co‐varying for BMI resulted in only 11 of the original 227 meta‐DMPs remaining significant (Table S11)"，而调整收缩压、总胆固醇、教育年限后分别还剩 94、190、221 个。

这组数字把 CAIDE1 结果的归因说清楚了：227 个位点的信号几乎全部由 BMI 承载。Table 3 的前列位点也印证这一点——cg06690548（SLC7A11）、cg11024682（SREBF1）、cg00574958 与 cg05325763（CPT1A）、cg06500161 与 cg16740586（ABCG1）、cg19693031（TXNIP）、cg14476101 与 cg16246545（PHGDH），都是既往大规模 EWAS 里反复出现的 BMI、血脂与代谢标志物。

作者对这一点的处理是诚实的：讨论写"Our analyses revealed BMI to be the primary driver of the CAIDE1‐associated methylation differences"，摘要也有"Loci associated with dementia risk scores were enriched for those previously associated with body mass index"。但正文的表述仍在两个层面之间滑动：`RESULTS` 的小节标题是"Mid-life dementia risk scores"，结论是这些位点与"CAIDE1"相关；读者若只看标题与摘要的前半句，会以为发现了痴呆风险的甲基化特征。

从统计上说，这里还有一个更基础的问题：CAIDE1 得分本身包含 BMI、收缩压、总胆固醇、教育年限、年龄与性别。年龄与性别已被放进协变量，因此剩下的变异确实来自其余四项（作者明确写了这一点）。而把一个由四项组成的复合评分当暴露，再把其中一项（BMI）单独放进模型，等于检验"去掉 BMI 后的评分"是否还有效应——这一步做出来是 11/227，说明复合评分几乎没有独立于 BMI 的信息。既然如此，把结果称为"痴呆风险评分的甲基化签名"就不如称为"BMI 相关甲基化的又一次重现"准确。

### 亲缘校正、批次与两个采样时点都没有在个体层面交代

`DNA methylation profiling` 写甲基化"in two sets of GS:SFHS participants at two separate times, leading to a natural discovery (n = 5190) and replication (n = 4583) design"，随后是"Participants in the replication sample were unrelated (SNP‐based relatedness <0.05) to each other and/or those in the discovery sample. A correction for relatedness was applied to the discovery sample"。

这段话留下两个未答的问题。第一，发现集里的亲缘是如何校正的（混合模型、GRM 残差化、还是剔除亲属），校正后还剩多少有效样本？"a correction for relatedness was applied"没有给出方法名或有效自由度。第二，GS:SFHS 是一个家庭队列，发现集与复现集若来自不同批次，两批的家庭结构不同；而文中只说明复现集与发现集无亲缘，没有说明发现集内部的亲缘程度，也没有给出两批的家系数量。

样本量的算术也值得核一遍：5190 与 4583 是甲基化数据的初始人数，剔除后是 5087 与 4450（"The final discovery data set comprised 777,193 loci in 5087 participants; the replication data set comprised 773,860 loci in 4450 participants"）。两批的位点数不同（777,193 与 773,860），而 meta 分析用的是 772,453 个位点（Fig. 2 图注"one of the 772,453 loci included in the EWAS meta‐analysis"）。三个位点数并存，剔除规则只在"Supplementary Methods"里。对一篇以位点数为核心计量单位的研究，正文应当说明交集是如何取的。

### 无法核实（需补充材料）

发现集的亲缘校正方法与其有效样本量；两批样本各自的细胞类型集合与参考面板；发现集"estimated cell count proportions"具体包含哪些细胞；两批的批次变量定义；777,193、773,860 与 772,453 三个位点数的交集规则；六组表型之间是否做过族错误率控制；Table S3 的人口学特征；CAIDE1 与 CAIDE2 的相关系数；cg14354618 的 trans meQTL 是否在独立样本中复现；Li 与 Reitz 评分的实际样本量（正文只说"relatively small"）；"unpublished data, Clarke et al."所指的酒精 EWAS 的方法与结果。以上几项分别决定复现率、位点数、表型间比较与 BMI 归因这四条结论的可靠性，正文均未提供，Supplementary 不可得。

DeepSeek
