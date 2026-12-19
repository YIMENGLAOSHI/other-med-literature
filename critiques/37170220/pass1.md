# 氧化应激基因表达、DNA 甲基化与肠道菌群互作触发克罗恩病：多组学孟德尔随机化研究（*BMC Medicine*，2023）
证据基础：全文（*BMC Medicine*，2023；DOI: 10.1186/s12916-023-02878-8）

## 第一遍：研究方法与统计

### 六套异构表达谱被压进一个固定效应模型，异质性数字始终没有进正文

差异表达这一层是整个链条的入口：三套芯片加三套 RNA-seq，合计 CD 704 例、HC 212 例，"a fixed-effects meta-analysis using the R package metafor"。固定效应模型的前提是各数据集估计的是同一个真值，而这里的数据源在平台（芯片与测序）、取材部位（回肠与结肠被合并，仅"added tissue location as a covariate"）、病例对照配比（704 对 212，约 3.3:1，各套数据集的比值不可能一致）三方面都不齐。Methods 没有报告任何异质性统计量——没有 τ²、没有 I²、没有 Cochran's Q 的 χ² 与 P。在六套数据上，若改用随机效应，438 这个数字通常会缩水；作者在讨论里承认"could impose heterogeneity"，却在正文里没有给出让读者自己判断的数值。

### 438/817 更像是"炎症浸润转录本"的清单，氧化应激是按关键词外加的标签

基因池的构造方式是"GeneCards 关键词 oxidative stress，relevance score ≥ 7"，得 817 个；708 个在六套数据中都可评估；FDR<0.05 后 438 个，占 53.61%。按效应量排前五的是 DUOX2、MMP3、S100A8、MMP1、IL1B——这五个都是中性粒细胞与上皮炎症的经典标志，正文自己也写"all reported to be associated with intestinal inflammation in IBD"。换句话说，这份清单首先证明的是"CD 黏膜有炎症"，而"炎症"与"氧化应激"在转录组层面几乎无法分离。细胞类型富集分析给出肠上皮细胞 FDR=0.002，但这一结果与"炎症细胞浸润"并不互斥，作者没有做去卷积或校正浸润比例后再检验。

### 三步 SMR 的入选门槛停在 P<1×10⁻⁵，而正文一个异质性数值也没给

候选信号的三个条件写得很清楚：(1) 三步 SMR 均 FDR<0.05；(2) 在 eQTL、mQTL、GWAS 中均"suggestively significant genome-wide (P<1×10⁻⁵)"；(3) HEIDI 检验 P>0.05。1×10⁻⁵ 是全基因组显著阈值的两个数量级以上放宽容忍度。规模上，438 个 DEG 的 94,037 对 SNP–基因与 52,761 对 SNP–CpG 进入分析，eQTL 侧留下 16 个基因，mQTL 侧留下 665 个探针（近 127 个基因），三步交集只剩 8 个探针、5 个基因。整段结果只写"passed all three-step SMR FDR<0.05, HEIDI P>0.05, Cochran's Q P>0.05"，没有一个具体的 HEIDI P 或 Q 的 P 值出现在正文，读者无法判断这些筛选是勉强通过还是宽裕通过。

### 共定位阈值取 0.5，性状还是"由菌群推算出来的通路"

基因—菌群这一环用 coloc，"PPH4 > 0.5 as the threshold"，共六对。正文给出的 PPH4 是 0.94、0.83、0.74、0.72、0.60、0.52——后两对落在领域内常用的 0.75–0.8 之下。更关键的是被共定位的性状不是菌种丰度而是 MetaCyc 通路丰度，而通路丰度本身由菌群相对丰度推算（CRNFORCAT.PWY 主要由 Methylobacterium 与 Cupriavidus 预测，P164.PWY 与 PYRIDNUCSYN.PWY 主要由 E. coli 预测）。于是"基因表达与菌群共享遗传效应"实际是"基因表达与一个二级推算变量共享遗传效应"，中间多了一层映射误差；作者也承认"no individual taxa were significantly colocalized with the intestinal gene expression"。

### 验证队列的相关只在健康对照里成立，效应量小到接近零

FAH-SYS 队列为 CD 46 例、HC 44 例，初治未用药，线性模型仅校正年龄、性别、BMI，阈值"a P value < 0.05 was considered as the significant threshold considering the small sample size"。落到数字上：MUC1 与 Bacillus aciditolerans 在 HC 中 beta = −0.093、P = 0.05；PRKAB1 与 E. coli 在 HC 中 beta = −0.012、P = 0.039；S. cerevisiae 与 CD40 的关联 beta = 0.38、P = 0.11，不显著。五个基因—菌群对、两个分组（CD 与 HC），未做多重比较校正，而唯一被当作"一致"的两对都出现在对照组、都贴着 0.05。

### 88.79% 复现的是方向，达到名义显著的只有 73.23%

外部验证的表述需要拆开看：437 个 DEG 进入检验，388 个（88.79%）"consistently upregulated or downregulated"，Spearman rs = 0.84、P = 2.2×10⁻²³（对 Z 分数算的）；达到 P<0.05 的是 320 个，即 73.23%。DEG 本身是在发现集里按 FDR<0.05 选出的，方向一致在很大程度上是选择的必然结果，真正有信息量的是那 73.23%。摘要却写"88.79% of DEGs were replicated in the FAH-SYS cohort"，把方向一致当成了复现。

### 血液与肠道给出相反的 MUC1 方向，正文没有交代数值

讨论中有一句"the association between MUC1 expression and CD differed in the blood compared to that in the intestine, suggesting tissue-specific effects during the onset of CD"。肠道侧给出的 betaSMR = 0.57（升高表达增加风险），血液侧 MUC1 的 betaSMR 在正文里始终没有印出来，只存在于附表。每套组织各五个基因，样本量小到无法做跨组织一致性检验，作者也没有报告两套结果符号一致的基因数。"组织特异性"在这里是一个解释，不是一个被检验过的结论。

### 无法核实（需补充材料）

六套数据集的样本构成、平台与病例对照配比（Table S1 未随正文提供）；固定效应 meta 的 I²、τ² 与 Q 统计量；16 个血液基因与 5 个肠道基因各自的 HEIDI P 与 Cochran's Q P 数值；MetaCyc 通路丰度由菌群丰度推算的具体算法与阈值；DMP 的 mbQTL 对零膨胀数据的处理；FAH-SYS 队列的年龄、性别、疾病部位构成与匹配方式；44 例对照的纳入标准；五个基因—菌群对相关分析的多重校正；肠道 RNA-seq 原始数据的可获取性——以上正文与所列补充材料均未给出，本批判无法核实。

DeepSeek
