# 转座元件驱动人类发育中的物种特异与组织特异转录组（*Genome Biology*，2025）

证据基础：全文（*Genome Biology*，2025；DOI: 10.1186/s13059-025-03855-5）

## 第三遍：数字自洽、元信息报告与材料可得性

### 同一批数据在三处给了两个数

Results 写 "we obtained 133 long-read RNA-seq datasets, 9,161 short-read RNA-seq datasets, 69 CAGE datasets and 72 RAMPAGE datasets"；Methods 的 Data download 与文末 Data availability 两处都写 "9,175 short-read RNA-seq samples"。9,161 与 9,175 相差 14 个样本，文中没有说明差额来自质控剔除还是笔误。对一篇以"整合了多少套公共数据"为核心产能指标的图谱论文，这个数字必须唯一且可追溯。

### 比例与计数彼此不符

摘要与 Results 反复说 "approximately 80%" 的 TE-initiated transcripts 是组织特异，而同一节给的原始计数是 12,253/14,164。这个比值是 86.5%，不是 80%。向下取整到 80% 会让结论显得保守，但它与正文数字对不上，读者无法判断该信哪一个。同类问题还有 "approximately half of TE-derived TSSs are primate-specific" 与后文 46.8% 的对应关系——这一处尚算自洽，但摘要用词（primates-specific）与正文（primate-specific）不统一，Results 与 Conclusions 各出现一次拼写变体。

### 参考注释版本前后不一致

TSS 搜索窗的上界 2,588 bp 被解释为 "the 99th percentile of all GENCODE v44 transcript first exons"，而 Methods 的 Data download 明确写 "GENCODE Version 46 was download… and used as the transcript reference"。v44 与 v46 的首外显子分布不同，用旧版的百分位去约束新版的注释，属可修正的不一致；至少应说明为何混用。

### 图注的统计报告停在"检验名 + P<0.05"

Fig. 2a、Fig. 3a 的图注是 "The difference in Tau index was statistically significant (P < 0.05, Wilcoxon rank-sum test)"，没有精确 P、没有参与比较的转录本条数、没有中位数与四分位距。Fig. 5a 同样只写 "The difference… was significant (P…)"。相比之下，Fig. 4d、4e 的 ChIP-qPCR 与荧光素酶给出了精确 P（0.0085、0.018、0.033、0.081、0.052、0.0069、0.002、0.079），却唯独没有给这几项实验的重复次数——qPCR 是几次生物学重复、几次技术重复，图注与正文都没有交代。同一篇里"能给的给足、该给的缺失"，说明统计报告不是能力问题而是规范缺失。

### 元信息完整，但缺供者层面与质控层面

Additional file 2 的 Table S2 声称系统收集了 biosample 特征与测序类型，这是好做法。缺的是两样：其一，供者层面结构——GTEx 的 9 千余样本来自数百名供者，同一供者的多个组织在"每部位 ≥50% 样本"这类规则下被当作独立观测，文中没有说明是否按供者去重或加随机效应；其二，逐样本质控指标（比对率、重复率、rRNA 比例、链特异性），Methods 只给了比对参数（STAR v2.7.10b，--outFilterMultimapNmax 10），没有给质控门槛与剔除清单。允许一条读长最多比中 10 个位置，在 TE 富集区意味着相当比例的多重比对读长被保留，作者靠长读与 CAGE 定 TSS 缓解了定位问题，但定量环节（StringTie、IsoQuant）如何分配多重比对读长，未作说明。

### 材料与代码的公开程度是本文最好的一环

GitHub 仓库（TEIRI）与 Zenodo 归档（DOI 10.5281/zenodo.17010780）、GPL v3 许可、GSE192955 的长读数据、dbGaP phs000424.v8.p2 的 GTEx 受控访问号、FANTOM5 与 UCSC 的直接链接，都给了。软件版本与主要参数（STAR、StringTie、FLAIR v1.4、minimap2、IsoQuant、Dfam 3.8、GENCODE 46、BEDTools、deepTools、MAFFT、CPC2、BLAST 2.14.1）也基本齐全，这在同类图谱论文中属较好水平。仍有缺口：随机背景区抽取的次数与种子未给；Additional file 1 的 Fig. S1–S13 与 Additional file 2 的 Table S1–S20 没有一份对照清单说明每张图表对应哪个分析；逐图源数据未单独提供。

### 声明部分齐备，伦理表述与数据类型匹配

Declarations 下 Ethics approval 与 Consent for publication 均写 "Not applicable."，对一篇只使用公开与受控访问人类转录组数据的论文，这是恰当的。可以补而未补的是 dbGaP 受控数据的授权说明（数据使用协议、是否允许二次分析）。资助列了科技部 2021ZD0203203 与国家自然科学基金青年项目 32400534，作者贡献按 E.Y. 设计、Y.Z. 与 J.M.Z.、S.Y.H. 实验、多人分析分工写明，利益冲突声明为无。Yun Zhang 与 Jianqi She 并列第一作者，文中有对应说明。

### 写作层面的体裁问题

正文把 H1 胚胎干细胞与 40 个成人身体部位并列为分析对象，摘要却写成 "across 40 human body sites and embryonic stem cells"，读起来像 41 个组织；发育维度实际上只有一株细胞系。术语在 "TE-initiated transcript""TE-TSS""TE-derived TSS" 三个说法之间来回切换，指代同一对象，但对"转录本"与"起始位点"两种实体并未严格区分，Fig. 2b 计的是转录本条数，Fig. 6a 计的是 TSS 数，两处共用 14,164 与 14,305 两个数，容易混淆。

## 版本与同行评审状态

本批判所据为 PMC 全文 HTML 转出的文本，正文前冠以 DOI 与 PID 标识，属对应 *Genome Biology* 在线版本的全文，DOI 10.1186/s13059-025-03855-5，文末保留 Springer Nature 的 Publisher's note 与 "These authors contributed equally" 一类声明。文本内没有收稿、修回、接受或在线发表日期，因此无法确认投稿到发表的时间线；也没有随文附带的评审报告、作者回复或 "Peer review history" 链接，审稿人身份与轮次无法核实。该刊是否有公开评审文件的惯例，本文本无法证实。是否曾以预印本形式发布、发表后有无更正（Correction）或更新版本，同样无法核实。

DeepSeek
