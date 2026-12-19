# 预测疾病因果 miRNA 的计算模型（*Frontiers in Genetics*，2019）
证据基础：全文（*Frontiers in Genetics*，2019；DOI: 10.3389/fgene.2019.00935）

## 第三遍：写作、报告规范与可复现性

### 从 35,547 条到 6,667 条，中间没有逐级计数

策展流程只有定性描述与一张流程图：先用 HMDD v3.1 的证据码初筛，"Records with the evidence code classes 'Target' and 'Genetics' were selected as candidate except those with 'Genetics_GWAS' label"，再按三条标准判为因果，最后由第二位策展人复核。读者拿不到任何一步的例数：Target 类有多少条、Genetics 类有多少条、剔除 GWAS 多少条、因缺功能实验剔除多少条、因"仅增强药效"剔除多少条、两位策展人不一致多少条、最终 6,667 条如何由这些步骤汇合。这类工作最需要的是一张带 n 的漏斗图（类似 PRISMA 的四栏），本文只给了比例饼图，复核者无法重走流程。Fig. 3A 的饼图只写"causal 与 noncausal 的比例"，读者无法从中反推任何一步的剔除量。Fig. 1 的流程图只给判定条件与方法名，没有给任何一步的例数，与漏斗图的差距正在于此。

### 方法细节整体外置，正文连一条公式都没有

Workflow 一段写 "MDCAP performs the label propagation algorithm on miRNA similarity matrix and disease similarity matrix"，随后是 "More details are described in File S1"。正文没有传播的迭代式、没有收敛判据与最大迭代次数、没有相似度矩阵的具体构造（如疾病语义相似用的是 MeSH 树的哪一层、GIP 核的带宽如何取）、没有两路分数合成的方式（相加、加权还是取最大）、没有 hub promoted index 的公式。对一篇以方法为贡献的论文，把这些全部推给补充材料，使正文无法被独立读懂；而补充文件在所据文本中只有 "FILE S1 | Supplementary text for the methods" 一行说明。作者在 Discussion 中承认"预测空间受限"，却没有在正文交代这一限制是如何由矩阵构造决定的，两处的信息层次并不衔接。

### 代码公开了，但没有版本、依赖与环境信息

"Source codes of MDCAP are available at https://github.com/cuppeanuts/MDCAP" 这一条值得肯定，在同类论文中并不普遍。但只给一个仓库地址，缺少四项复现所必需的信息：commit 哈希或 release 版本、运行环境与依赖清单、输入文件的格式说明与示例、许可证。数据侧同样不固定：Data Availability 写 "Publicly available datasets were analyzed in this study. This data can be found here: http://www.cuilab.cn/hmdd"，指向一个持续更新的数据库首页，而不是某一版的静态存档。HMDD 一旦改版，本文的 35,547 与 6,667 都无法重建；预测结果也放在 "the download page of HMDD"，同样没有快照。代码仓库的命名（cuppeanuts/MDCAP）与作者署名可对应，但仓库是否有 README、是否含示例数据，正文没有任何说明，读者只能自行访问确认。对计算类论文，最理想的存档是把"代码版本 + 输入数据快照 + 输出表"打成一次 release 并申请 DOI，本文距离这一步只差一次打包。

### 图注缺 n、缺统计量、缺检验名称

Fig. 3C 的图注写 "Blue line shows the smooth line based on the linear model smoothing, and the shadow indicates 95% confidence interval"，Fig. 4 写 "Lines show the smooth lines based on the linear model, and the shadow indicates 95% confidence interval"。三张图都没有说明每个点代表什么（一个 miRNA 还是若干个）、样本量是多少、相关检验用的是什么、P 值是多少。这与该刊对图注的要求有距离。相对较好的是 Fig. 3A、3B 的饼图把类别与比例写进了图注，Fig. 3D 说明了蓝红两色的含义，读者不必回到正文才能读懂图。相对欠缺的是 Fig. 5 的 ROC 曲线：图注只写 "(A) ROC curve of 10-fold cross-validation. (B) ROC curve of independent testing set."，没有给曲线的具体坐标、没有给对角线参照之外的基线，也没有说明该图对应十次重复中的哪一次。ROC 曲线本身是单调折线，若在图上标出 AUC 数值与对应的置信带，读者就不必回到正文比对数字，这是三张性能图都可以立即改进的地方。

### 六组性能数字并列出现，主结果反而模糊

摘要给 0.928 与 0.925，Results 再给 0.930、0.927、0.932、0.922，共六个数字，分别对应"一次独立测试""一次十折交叉验证""十次重复的均值"与"五次重复的均值"。作者没有指明哪一个是被推荐引用的主结果，也没有说明为何要同时做五折与十折两套。读者若要引用，只能自选一个，这会造成同一篇论文在不同综述里被写成不同数值。规范的写法是先声明主分析（如十次重复的十折交叉验证均值 ± 标准差），其余作为敏感性分析放在补充材料。本文的写法让"哪个数字是结论"取决于读者翻到哪一段，这在摘要与正文之间已经出现了一次不一致。

### 术语、定义与拼写：一处该改，一处该表扬

"Disease sematic similarity" 出现在 Workflow 一段，sematic 应为 semantic，且该相似度的构造方式正文未给。另一方面，"disease spectrum width (dsw)" 是本文自造或沿用的指标，作者在同一句里给了定义——"a metric measuring the total number of associated diseases, no matter whether causal or not, for each miRNA"——这是很好的做法：自造术语当场定义，读者不必猜。相比之下，"miRNA conservation" 被反复使用却从未给出操作定义，只在 File S2 里有数据表，正文读者无法知道它是怎么算出来的。同一段还把"家族成员数"与"前体 SNP 数"并列称为两个"index"，而两者的取值范围与量纲完全不同，直接比较"哪个相关性更高"缺少可比性说明。Fig. 4 的横轴写作 "normalized cdn or dsw"，但归一化方法本身没有交代（是最大最小值缩放还是 z 分数），两种做法给出的曲线形状不同。

### 作为预测模型研究，没有按任何报告规范声明

本文属预测模型的开发与验证，TRIPOD 清单对此有明确条目：需要区分开发集与验证集、报告缺失数据的处理、报告模型的完整公式与系数、报告校准度。全文没有提到 TRIPOD，也没有声明任何其他报告规范；没有校准曲线、没有决策曲线、没有缺失数据说明。数据划分（哪 20% 是测试集）没有随文提供，读者无法复现同一次划分。另一个常被忽略的条目是"预测的呈现方式"：作者只说结果放在 HMDD 的下载页，没有说明每条预测是否附带支撑证据（如相似度来源、支持该对的文献数），也没有说明使用者应如何设定阈值。对 2019 年的 Frontiers in Genetics 而言这些不是硬性要求，但它们使"可复现"停留在"代码地址可访问"这一层。

### 无法核实（需补充材料）

策展流程每一步的例数；File S1 与 File S2 的实际内容；仓库的版本、依赖与许可；HMDD v3.1 的静态快照；HMDD 与 miRBase v22 的下载日期与校验值；数据划分文件；疾病语义相似与 GIP 核的具体参数；hub promoted index 的公式；相关性分析的检验方法与 P 值——所据文本均未提供，本批判无法核实。

## 版本与同行评审状态

元数据没有 peer_reviewed 字段，本文是否经过同行评审不能当作来自元数据的事实。所据文本是 Frontiers 出版方 PDF 的抽取形态，保留了该刊特有的版式信息，其中恰好包含评审信息：首页列出 "Edited by: Xiyin Wang, North China University of Science and Technology, China" 与 "Reviewed by: Qi Zhao, Shenyang Aerospace University, China; Shangwei Ning, Harbin Medical University, China"，并注明稿件属于 "Bioinformatics and Computational Biology" 专栏。据此可以确认该刊对本文采用了具名评审——两位评审人的姓名与单位在正式版本中公开——但 PDF 中没有附评审报告、没有交互评审论坛的记录链接、也没有作者回复。稿件时间线为 "Received: 11 July 2019 / Accepted: 05 September 2019 / Published: 02 October 2019"，从投稿到接受不足两个月。文本中未见预印本平台标识（如 bioRxiv 编号），也未见勘误、更正或撤稿声明；是否存在预印本版本或后续更正，本批判无法确认。另需说明的是，所据文本的参考文献在抽取后顺序错乱（第 545 行处从 "epidemiology and risk factors" 起跳），这是 PDF 双栏抽取的产物，不代表原文缺项。

DeepSeek
