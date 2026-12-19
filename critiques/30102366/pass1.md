# 将疾病与基因型、表型及环境暴露相关联的计算资源（*Briefings in Bioinformatics*，2019）
证据基础：全文（*Briefings in Bioinformatics*，2019；DOI: 10.1093/bib/bby071，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 一篇综述的方法学就是它的检索策略，而这一篇没有

正文开头的自述是"Here, in order to assist the researchers and clinicians, we systematically review the public computational resources of human diseases related to genotypes, phenotypes, environment factors, drugs and chemical exposures"，用了"systematically"这个词，但全文没有任何检索式、检索数据库（PubMed、Web of Science、Scopus 或其他）、检索时间窗、纳入与排除标准、资源初筛数量与最终纳入数量的记录。也没有说明纳入口径是"有同行评审论文支持"、"有公开网址"还是"作者熟悉"。对一个以"帮助读者在数百个数据库和工具中选择"为目标的综述，检索策略的缺失意味着读者无法判断目录的完备性，也无法判断某个未被收录的资源是因为质量不合格、因为已停止维护，还是因为作者没有检索到。文中反复出现的"more than 100 computational resources"与"hundreds of relevant databases"属于量级断言，但没有任何一处交代这个数字是怎么数出来的。

### 把 2013 年的统计称为"current release"

Table 2 为每个数据库给出"Date of statistic"与 p/w 标记（p 来自论文，w 来自官网）。HMDD v2.0 一行写"10 368 associations between 572 miRNAs and 378 diseases / Jun 2013p"，而正文对应句是"The current release of HMDD has integrated 10368 associations between 572 miRNAs and 378 diseases"。也就是说，"当前版本"所指的是一次六年前的发布。同样的问题出现在多处：SIFT 在 Table 3 里写"Last update in Aug 2011"，LRT 写"Last update in Nov 2009"，MITOMAP 的统计日期是"Dec 2015p"，LOVD 2.0 是"Dec 2015p"。综述发表于 2019 年，而相当一部分规模数字来自 2012–2016 年的论文。把不同年份、不同口径的数字并列在"当前状态"的框架下，会让读者误以为这是一份同一时点的横断面清单。

### CTD 在正文与表格里差了一个数量级

正文对 CTD 的描述是"The latest CTD contains over 30.5 million toxicogenomic relationships for the interactions of chemical-gene, chemical-disease and gene-disease"。Table 2 对同一数据库给出的是"1 379 105 chemical-gene associations, 202 085 chemical-disease associations and 33 583 gene-disease associations"（Sep 2016p），三项相加约 161 万。3000 万与 161 万之间差近二十倍，两者不可能同时正确。这不是抄写小事：CTD 在正文里被明确推荐（"CTD is highly recommended for coding genes associated with environmental and chemical exposures in this category"），而推荐理由正是它的数据量。另一个同类问题是 MARRVEL：Table 5 写"12.3 million variants; 6.95 million genotype–phenotype relationships"，正文则说"aggregating about 18 million public data records"，三个数字互不衔接，读者无法知道"1800 万"是如何由前两项得来的。

### 两张表的成员并不一致，却都被称为"七个组"

正文说"According to scopes and data associations, the databases can be categorized into seven groups (Table 1)"，并说"Table 1 summarizes the groups according to their scopes and associations. Table 2 states the current status of the databases"。但两张表的成员不同：Table 2 收录了 Gene2phenotype、LOVD 2.0、MITOMAP、miRNASNP、MouseNet v2、ExposomeExplorer、CEBS，这七个在 Table 1 的对照矩阵中没有出现；反过来 Table 1 的群体遗传学组里有 FINDbase，Table 2 里没有。读者若以 Table 1 为"全景"、以 Table 2 为"规模"，会得到两份不同的资源清单。正文没有解释这种差异是遗漏、是分类重叠，还是有意取舍。

### 推荐结论没有评分标准

全文的推荐句式高度统一："Researchers are recommended to use OMIM for studies in Mendelian inheritance, Ophanet for rare disorders, DIDA for digenic disorders and DiseaseMeth for disease-related methylation"；"According to the maturity and the annotation quality, HGMD, ClinVar, CIViC and COSMIC are highly recommended in this category"；"ChEMBL and DrugBank are recommended for drug annotation"。这些判断的依据只有"maturity and the data quality"两个词，而全文既没有给这两个维度下定义，也没有给出任何可比较的指标（数据量、更新频率、注释来源、人工审校比例、许可条件）。对一篇自称"systematically review"的文章，推荐本应是方法的输出；在此它更像是作者的经验判断，读者无法复核，也无法在自己关心的维度（例如是否允许商用、是否有 API、是否需要注册）上重新加权。

### 性能比较全部是二手转述，没有基准信息

涉及工具优劣的句子都引自他人："It has been shown that Eigen has better discriminatory ability than CADD using disease-related variants and putatively benign variants"；"MutationTaster2 had the highest accuracy compared to SIFT, PolyPhen-2 and PROVEAN"；"Phen-Gen gains 13∼58% improvement in sensitivity over eXtasy, Phevor, PHIVE and the earlier version of Exomiser"；"Bone et al. suggest that Exomiser is slightly favorable compared to Phen-Gen"。四处都没有交代基准数据集、变异集规模、真假阳性定义与所用版本。工具性能高度依赖基准集的选择，脱离基准的"A 优于 B"式陈述在综述里会被读者当作通用结论引用。运行时间的比较同样缺前提："the online eXtasy takes about 15 min to analyze a whole exome data sample with ∼82 000 variants, while the online PhenIX takes about 100 s"，没有说明网络条件、服务器负载与输入文件大小，这类数字只在同一台机器、同一份输入下才有意义。

### 表 4 与表 5 的比较维度撑不起选型

Table 4 的列是"Year / Availability / Operation System / Requirements / Algorithms implemented / Input data and parameter / Application scopes"，看起来是为选型设计的，实际填法却不齐：PhenIX 一行在 Availability 与 Operation System 两列都是"-"，Algorithms implemented 一列填的是"Semantic similarity score; Variant-frequency score; Variant-predicted pathogenicity score"，即打分项而非算法；Requirements 一列只有 Exomiser 给了内存与 Java 版本，其余为空。Table 5 的"Sources"列统计的是整合了多少个上游资源（DisGeNET 22 个、Monarch 53 个、Open Targets 21 个、MalaCards 68 个、MARRVEL 17 个），但正文紧接着说 MARRVEL"aggregating about 18 million public data records"——"资源个数"与"记录条数"是两个不可通约的维度，读者无法据此判断哪个平台覆盖更广。表格设计上的这些空缺与混用，是正文推荐无法落地的技术原因。

### 无法核实（需补充材料）

检索式与检索日期；资源的初筛与纳入数量；Table 1 与 Table 2 成员不一致的原因；CTD 与 MARRVEL 规模数字的准确口径；各数据库统计数字对应的版本号；工具性能比较所依据的基准数据；"more than 100"这一计数的构成。以上信息在正文与可见补充材料中均未提供，本批判无法核实。

DeepSeek
