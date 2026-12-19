# 结直肠癌 lncRNA 相关竞争性内源 RNA 网络的构建与综合预后分析（*Frontiers in Genetics*，2020）
证据基础：全文（*Frontiers in Genetics*，2020；DOI: 10.3389/fgene.2020.00583，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要没有任何一个数字

`## Abstract` 通篇为定性叙述："A composite clinicopathologic–genomic nomogram was developed to predict the overall survival"、"which performed well in both the primary and validation sets"、"demonstrate its excellent differentiation and risk stratification"。摘要里没有出现样本量 335、没有出现 C-index 0.838、没有出现任何 AUC 或 HR、没有出现随访时间与死亡数，也没有说明列线图包含哪些变量。对一篇以预测模型为核心产物的论文，摘要不给出模型的判别度与队列规模，读者只能凭"excellent"这个词判断性能。与之形成对照的是，正文对 C-index 的区间（0.785–0.891）写得相当具体，说明作者知道该报告什么，只是没有写进摘要。

### Table 1 的多因素列有大片空白，与正文的"五个变量"无法对应

Table 1 的表头声明了三组列（变量、单因素 HR/95% CI/P、多因素 HR/95% CI/P），但多因素三列只在 Age、N stage、M stage、lncRNA risk、miRNA risk 这五行有数值；Gender、Tumor location、Tumor recurrence、Neoplasm cancer、Residual tumor、Tumor stage、T stage、mRNA risk 的多因素格全部空白，而 mRNA risk 的单因素 HR 1.670（1.239–2.251，P=0.001）明明达到了显著。读者会自然地产生两个相互矛盾的解读：要么这些变量没有进入多因素模型（那么正文说列线图包含 tumor stage 与 mRNA risk 就无处落实），要么它们进入了但结果未列出（那么"独立预后因素"的判断缺少依据）。一张 Cox 结果表允许单元格留空而不加说明，是表格自明性的失败。

### 变量个数在正文、表与图之间三次不同

正文写"Table 1 demonstrates the correlation between eight of 13 evaluated clinical features and OS"，而 Table 1 实际列出十个变量：age、gender、tumor location、tumor recurrence、neoplasm cancer、residual tumor、tumor stage、T stage、N stage、M stage。"八个"与"13 个"都没有对应的统计量，读者无法知道另外 5 个被评估的临床特征是什么、为何未入表。同一节又说多因素模型纳入"five variables (age, tumor stage, lncRNA risk score, miRNA risk score, and mRNA risk score)"，而前一句列举的独立预后因素为"age, N stage, M stage, lncRNA risk score, and miRNA risk score"。三套清单（10 个入表变量、5 个"独立因素"、5 个"模型变量"）在人数相同的队列上互不重合，说明这些段落是分批写成而没有对齐。

### 样本选择把它自己定义要预测的结局排除在外

`## Data Collection` 的纳入标准写"CRC patients with complete information on age, gender, tumor location, tumor recurrence, neoplasm cancer, residual tumor, tumor stage, T stage, N stage, and M stage"，其中"tumor recurrence"与"neoplasm cancer"是随访期才会确定的变量。以"这两个变量信息完整"作为纳入条件，等于要求患者必须活到能够判定复发或肿瘤状态，死亡早、随访短的患者会被系统性地排除。这样筛出的队列生存结局必然优于真实人群，模型的校准曲线在同一队列内看起来"good overall prediction"，一旦用于新患者就会高估生存。这一步的偏倚方向是确定的，而正文没有提及。

### 统计软件版本与随机化过程无法复现

`## Construction of Nomogram` 写"Using the SPSS 21.0 statistical package ... and R project version 3.5.1 for Windows, we performed all the statistical analyses and random allocation."随机分配指三个验证子集的抽取，但全文没有给出随机种子、抽样是否分层（按分期或中心）、是否放回。同一节写"rms in R, version 3.0.3"，这是 rms 包的版本号而非 R 的版本；edgeR、clusterProfiler、survival 的版本号均未给出；X-tile 给出的是"version 3.6.1"，而 X-tile 的常见版本号体系与此不同。在一篇全部结果依赖多步 R 流程的论文里，这些细节缺失使任何第三方都无法从原始数据重跑到同一张图。

### 图注不给 n、不给切点、不给事件数

Figure 5 的图注写"(A) Risk score analysis, receiver operating characteristic (ROC) curve analysis, and risk heatmap of the nine-lncRNA signature expression profiles"，没有说明风险评分按什么切点分成高低两组、每组多少人、ROC 对应的是几年生存。Figure 6 与 Figure 7 的图注分别写"Kaplan–Meier survival curves for the nine lncRNAs, eight miRNAs, and five mRNAs"与"for the nine-lncRNA, eight-miRNA, and five-mRNA signatures"，两张图的标题极为接近，读者很难分辨哪一张是单基因曲线、哪一张是签名曲线。Figure 8 的图注列出了列线图、校准曲线与决策曲线，但没有给出 C-index、校准斜率或净收益的具体数值。Figure 9 的图注只写"Kaplan–Meier analysis according to nomogram total points (NTP)"，未说明二分切点。五张核心图没有一张达到自明。

### 数据可得性只给了 TCGA 首页

`## Data Availability Statement` 全文为"Publicly available datasets were analyzed in this study. These data can be found in the Cancer Genome Atlas (https://tcga-data.nci.nih.gov/)"。本文的分析涉及大量非原始数据：DEG 列表、网络边表、Cox 系数、风险评分公式、列线图的系数与基线生存。这些都不属于 TCGA，也都不在正文中。正文提到的 Supplementary Table S1 至 S5（富集结果、网络、三套单因素 Cox 结果）在 PMC 版本中只有指向出版社网站的外链，随文并未附上。以"数据公开"回应可得性要求，回避了真正需要共享的部分。

### 缺少伦理声明，而资助与致谢写得很详细

全文的小节顺序是 Data Availability Statement、Author Contributions、Conflict of Interest、Acknowledgments（含 Funding）、Supplementary Material，没有 Ethics Statement。使用 TCGA 的去标识化公开数据通常可以豁免伦理审查，但期刊要求作者明确声明这一点；本文连"本研究使用公开去标识化数据、无需伦理批准"这样的句子都没有。与之形成反差的是资助信息极为详尽，列出国家自然科学基金 81572758、河北省自然科学基金 H2017206286、河北省教育厅青年拔尖人才 BJ2018042、河北省国际科技合作项目 YZ201802 与 2019YX006A，以及另外五项省级项目与院级"火花计划"。资助披露的完整与伦理声明的缺失同时存在，属于报告结构上的失衡。

### 语言与术语层面的错误影响了对模型的判读

正文存在多处影响语义的表述：`## Introduction` 写"The third most common type of cancer is colorectal cancer, which is also ranked as the second most frequent cause of cancer-related death"（发病率与死亡率的位次混在一句里），Discussion 开头又写"ranking second in women and third in men"，两处排序不同且都未给出年份与数据来源；"we deduced that integrating genomic signatures with clinicopathological features in a model would yield a predictive accuracy exceeding that of the currently available prognostic system"中的 deduced 应为 hypothesized；"The ceRNA network ... were founded on specific CRC miRNAs"中的 founded 应为 based；`## Establishment and Internal Validation of the Nomogram` 写"patients were stratified into two groups that were based on an NTP's optimal cutoff value identified by the median"——"optimal cutoff"与"identified by the median"是两种不同的切点策略，写在同一句里使分组规则无法确定。对一份预测模型论文，分组规则是重现结果的第一步，这句含混直接阻断了复现。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，故无页码与期刊页眉页脚，无法据版式判断是出版方定稿还是接收稿。正文未交代同行评审类型；*Frontiers in Genetics* 通常随文发布评审报告，但本文文本中没有相应声明或链接，评审方式无法核实。全文未见预印本、勘误、更正或版本更新说明；文中"eight of 13 clinical features"与表中十个变量的不一致、以及 lncRNA 与 mRNA 同为 161 个的巧合，究竟源自原稿还是抽取，仅凭 HTML 无法判定，需比对出版方 PDF。

DeepSeek
