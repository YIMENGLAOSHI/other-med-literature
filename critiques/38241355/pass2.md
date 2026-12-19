# 全基因组分析揭示体细胞变异对多癌种免疫格局的贡献（*PLoS Genetics*，2024）
证据基础：全文（*PLoS Genetics*，2024；DOI: 10.1371/journal.pgen.1011134）

## 第二遍：证据强度与结论边界

### "激活"是一个未做的实验

摘要与作者摘要反复使用 "KEAP1 mutations activate the NRF2 pathway and promote a suppressive TME"。文中实际做的是：用三篇文献的 NRF2 靶基因取交集构建评分（基因需被至少两项研究支持），在 TCGA 与 Maynard 数据里比较 KEAP1 突变与野生型的评分分布。这是"突变与评分共变"，不是"突变导致通路激活"；没有任何 KEAP1 敲除/回补、NRF2 核转位或抗氧化基因诱导的实验。作者在讨论里承认 "all conclusions have been drawn from bioinformatic analyses"，但摘要没有这句限定。审稿人 #2 恰好问过 driver 与 passenger 的处理与因果推断，作者的回应是敏感性分析（driver 加权），并未提供功能证据。

### 性状与暴露来自同一份 bulk 数据

74 个性状绝大多数由同一批 TCGA bulk RNA-seq 经 ssGSEA 或 CIBERSORT 反卷积得到，突变与 CNA 也来自同一批样本。于是"突变—免疫性状"的关联里，至少有一部分是测序深度、肿瘤纯度、批次与反卷积算法误差的共享结果。若用流式或 IHC 的独立测量重复其中几个关键性状（如 CD8 浸润、MHC II），结论会硬很多；文中没有这样的正交验证，只有 scRNA 层面的部分重叠。

### "优于 CD274"缺一次正式比较

Fig. 7C 与 7D 显示：NRF2 评分在 durable 与 non-durable 组间 P = 0.018，CD274 表达 P = 0.51。一个显著、一个不显著，不等于两者有统计学差异。要支撑 "predicts anti-PD1 therapy response better than CD274 gene alone"，至少需要同一批样本上的 ROC/AUC 对比与 DeLong 检验，或嵌套模型的对数似然比、NRI/IDI；文中一个都没有，也没有给出两组的例数与效应量。此外 CD274 的"失败"可能只是分组方式（durable vs non-durable）不适合 PD-L1 这种连续标志物，而非标志物本身无效。

### 一个失败的 III 期试验被用来支持不可检验的分层主张

讨论引 SKYSCRAPER-01（NCT04294810）未达 PFS 共同主要终点，随即提出 "NRF2 signature can be used to identify patients that may benefit from tiragolumab and atezolizumab combination therapy more precisely than CD274 gene only"。试验失败与"分层不够精细"之间没有数据连接：既没有该试验的分层分析，也没有 NRF2 高表达亚组的疗效估计。这类"失败可用更细的分层挽回"的叙述无法被本文数据否证，属于讨论层面的推测，不应与结果段的关联混为一谈。

### ChIP 在黑色素细胞，结论落在肺腺癌

正文写 "chromatin immunoprecipitation (ChIP) experiment in NRF2 activated human primary melanocytes confirmed direct binding of NRF2 to CD274 promoter"。黑色素细胞是皮肤来源、NRF2 激活方式与肺腺癌细胞不同，把它作为"NRF2 直接转录激活 CD274"的证据，跨了细胞类型与组织背景。若在 LUAD 细胞系（如 A549、HCC827）中重复 ChIP 或做 CD274 启动子报告基因，这条机制才算落地。

### 边缘 P 值被读了两次方向

Treg 比较 P = 0.06，正文写 "it is positively correlated with Treg cell population, which suggests that NRF2 activation in cancer cells may promote Treg differentiation and maturation"，并自注 "The p-value 0.06 is quite marginal possibly due to small sample size (n = 44)"。既然承认边缘，就不宜在讨论中把它当作链条的一环（Treg → 耗竭）。FAM3C 的生存关联 P = 0.16，正文写 "shows trend of association with worse survival in LUAD patients after 50 months"，审稿人 #2 也指出该图无统计学差异；这条在终稿仍以"趋势"保留，并进入"可用于靶点发现"的推论。

### 一致与冲突都没被系统对待

文中对每个基因都给了文献支持（TP53 在 BRCA 促免疫原性、在 HNSC 抑制性；PBRM1 与中性粒细胞；IDH1 与淋巴管），这些"一致"多是选择性引用，没有系统比较效应方向与量级。冲突的例子反而更有信息：CDH1 缺失与更高 NK 评分相关，作者顺势提出 KLRG1 + PD-1 联合，但 CDH1 缺失在 LumA 中占优，而 LumA 的免疫浸润整体偏低，这一混杂没有被讨论。

### 外推的两个断点

其一是样本：TCGA LUAD 以早期可切除标本为主，anti-PD1 队列是晚期治疗前活检，两者的 TME 与测序平台（TCGA 的 RSEM/FPKM 与 GSE136961 的 TPM）不同，未做跨数据集标准化。其二是物种与模型：从反卷积比例推到"抑制性 TME 亚型"，再到"联合抗 TIGIT 更有效"，中间每一步都需要独立的影像、流式或临床试验数据，文中都缺。

DeepSeek
