# Drug-Path：一个药物诱导通路数据库（*Database*，2015）
证据基础：全文（*Database*，2015；DOI: 10.1093/database/bav061）

## 第一遍：研究方法与统计

### 24 万对恰好等于全部组合，这个数字不是筛选结果

Results 首句写 "Drug-Path ... contained 243 272 drug-pathway pairs, including 1294 drugs and 94 KEGG pathways"。把三个数放在一起算：1294 × 94 = 121 636，再乘以上调与下调两个方向，正好 243 272。也就是说，这个被当作库容量报告的数字，等于"每一种药 × 每一条通路 × 两个方向"的笛卡尔积，一条都没有被剔除。若真按后文所说 "With the P-value <0.05 as a threshold" 过滤，保留的比例应在一成上下，总数会落到两万多对。两种可能：要么 24 万是表的行数而非显著对数，要么阈值实际未生效。这是全篇第一个需要作者澄清的算术问题。

### 逐基因层面没有做过任何差异表达检验

Methods 写 "From the 'amplitudeMatrix' file derived from the CMap database, we selected 1294 drugs ... Each gene impacted by a given drug instance with fold-change value >2 or <0.5 was included into either the upregulated gene set or downregulated gene set"。这里只有倍数截断，没有逐基因的统计检验：没有 P 值、没有对芯片噪声与重复间变异的估计、也没有说明 amplitudeMatrix 中每个数值的含义（是差异表达幅度、是否有符号、如何归一化）。对低表达基因，两倍变化完全落在噪声范围内；对高表达基因，1.8 倍变化可能高度可重复。以统一倍数阈值同时处理全转录组，会把噪声基因大量放进"上调集"，再交给下游富集分析放大。

### Fisher 精确检验没有交代基因背景

Methods 写 "using Fisher's exact test we performed enrichment analysis of the upregulated genes and the downregulated genes induced by the drug in KEGG pathways"，但通篇没有说 2×2 表的四个格子分别是什么：背景是芯片上的全部探针基因、是表达检出基因、还是 KEGG 全部注释基因？三者会给出差异极大的 P 值。1294 种药各自的上调/下调基因数从几个到几百个不等，若背景固定为全基因组，小基因集的富集 P 值会被系统性高估。审稿层面，这是富集分析最基础的一项报告要求，缺失后第三方无法复算任何一条 P 值。

### 94 条通路怎么选的、彼此重叠多少，都没有说明

2015 年 KEGG 的人类通路远不止 94 条，文中只写 "We obtained 94 human KEGG pathways from the KEGG database (http://www.kegg.jp/)"，没有版本号、没有下载日期、没有取舍标准。更重要的是，KEGG 通路之间存在大量共享基因（如 MAPK 与 ErbB、 apoptosis 与 p53），Fisher 检验假设各检验独立，而这里既未做通路间的冗余合并，也未做基于通路大小的校正。结果是"某药影响 40 条通路"这类计数会被通路冗余放大：一条上游通路被扰动，其下游十余条通路往往同时"显著"。

### 多批次 instance 的合并规则缺失

Methods 只写 "As each drug often has more than one instance, we combined all the results to generate the upregulated genes and downregulated genes for each drug"。合并是取并集、交集还是投票，未写。若是并集（从后续"某药影响 40 条通路"看最可能是并集），那么只要某个 instance 在某个剂量下把某基因推过两倍，该基因就永久进入该药的基因集，剂量依赖与时间依赖被完全抹平。CMap 的 instance 在设计上正是为了比较不同剂量与时长，抹平之后，"药物诱导通路"退化为"该药在任一条件下曾改变过的基因集合"，这一定义与药理学上的剂量—效应关系不再对应。

### P 值与 FDR 的口径在两处互相冲突

Methods 说 "The P value was corrected by FDR as well"；Results 说 "With the P-value <0.05 as a threshold, we identified the potential induced pathways for each given drug"。前者意味着以 FDR 控制错误发现率，后者意味着以名义 P 值 0.05 筛选。网页检索结果表里同时列出 "P value and the corrected FDR value" 两列，说明两个量都存了，但文中从未说明库的官方筛选口径是哪一个、FDR 阈值取多少（0.05？0.25？）。在 1294 × 94 × 2 ≈ 24 万次检验的规模下，名义 0.05 会产生约一万两千个假阳性对，这与"24 万对全部保留"的观察互相印证。

### 只有 MCF7 一个细胞系，结果却按"药物"归类

数据来源写 "we selected 1294 drugs which were used to perform transcriptional microarray experiments on MCF7 cell lines"。乳腺癌细胞系一条，平台一个，物种一个人。药物诱导的转录反应高度依赖细胞背景：同一药物在肝细胞与乳腺上皮细胞中激活的通路可以完全不同。数据库以药物名为检索入口，页面却不提示"结论仅基于 MCF7"，使用者很容易把某药的通路条目当成该药的一般属性。文中把这一点列为 limitation 时只说"药物数量少"，没有提细胞系单一这一更根本的限制。

### 没有任何阳性或阴性对照来标定方法

一个声称能刻画"药物诱导通路"的方法，最低限度的自检是：拿已知机制的药物看结果是否命中（如 rapamycin 是否落到 mTOR、doxorubicin 是否落到 p53 与 DNA 损伤修复），再拿 DMSO 或空白对照看是否产生大量"显著通路"。本文两项都没做。没有阳性对照，无法判断方法是否捕捉到了真实信号；没有阴性对照，无法判断假阳性率。作者用来展示价值的例子是 oligomycin 与 daunorubicin，两者都不是机制清晰的教科书药物，这使示例本身也失去了标定作用。

### 无法核实（需补充材料）

94 条 KEGG 通路的版本与选取标准；Fisher 检验所用背景基因集；多 instance 合并的具体规则；入库筛选用的是名义 P 还是 FDR、阈值多少；243 272 是行数还是显著对数；CMap 的 build 编号与下载日期；阳性/阴性对照实验；MCF7 之外的验证数据——正文与所据文本均未提供，本批判无法核实。

DeepSeek
