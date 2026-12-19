# 社论：复杂人类疾病的整合遗传学与多组学（*Frontiers in Genetics*，2025）
证据基础：全文（*Frontiers in Genetics*，2025；DOI: 10.3389/fgene.2025.1574431，PMC 正文 HTML）

## 第一遍：文本性质与论证结构

### 这是一篇五段式的推荐语，不是研究论文

全文约两千词，结构是：一段领域背景、一段"本期收录了什么"、四段分别介绍四篇疾病研究、一段介绍一个方法学工具、一段展望。没有一张图、没有一张表、没有一处原始数据、没有方法一节、没有结果一节。作为 Research Topic 的社论，这个体裁本身没有问题；问题在于它同时承担了两个互相冲突的功能：既要"介绍"这五篇论文，又要"评价"这个领域的现状。介绍部分复述了每篇的数据库编号与结论，评价部分却只出现在最后一段的泛泛之谈里（"its implementation into clinical settings remains challenging and requires standardized data generation and ... robust methods to process and analyze the data"）。读者读完能知道这五篇做了什么，却不知道编者认为它们哪里做得好、哪里做得不够、彼此之间是什么关系。

### 对五篇论文没有一句批评，等于放弃了社论最该做的事

社论的价值在于编者视角：为什么选这五篇而不是别的、它们各自解决了什么、还留下什么。本文对这五篇的处理方式是逐一转述结论，语气一律是肯定的。举一个具体的例子：介绍 He et al. 时写"They observed five NETs-related diagnostic genes (ITIH3, FGF1, NRCAM, AGER, and CACNA1C) that have high diagnostic power for T2DM with the area under the curve (AUC) values of >0.7 for all genes. However, only two genes (FGF1 and AGER) were validated in the blood of T2DM and control groups by qRT-PCR."。前一句把五个基因称为"high diagnostic power"，后一句交代其中三个没有做任何实验验证，两句之间没有任何评价性连接——既没有说"因此这三个基因的结论应当谨慎看待"，也没有说 AUC 0.7 对诊断意味着什么。社论的作者显然读出了这个缺口（否则不会写 However），却没有把它写成判断。

### 五个候选基因里有三个是神经功能基因，这一层没有被追问

He et al. 报道的五个基因中，NRCAM 是神经细胞黏附分子，CACNA1C 是 L 型钙通道的 α1C 亚基（Timothy 综合征的致病基因），两者在脑组织中的表达远高于外周血白细胞。从全血芯片里筛出的"2 型糖尿病诊断基因"若以神经基因为主，最可能的解释是白细胞组成的差异或批次效应，而不是糖代谢本身。社论在转述时没有提出这个问题，也没有提示读者去看原文是否做了细胞类型去卷积。这不是要求社论做同行评审，而是一篇以"整合多组学"为主题的社论，恰恰应当对"跨组织、跨平台的信号是否可信"这类问题保持敏感——这是它自己的主题。

### "最可信的因果基因"里有一个位于节段重复区

介绍 Wang et al. 时写"they identified 11 pleiotropic risk loci of AD and cognition-related phenotypes and determined TSPAN14, FAM180B, and GOLGA6L9 as the most credible causal genes of AD and cognition-related phenotypes"。GOLGA6L9 属于 golgin 家族，位于 15 号染色体近着丝粒的节段重复区域，这类区域的短读长比对、基因型填充与精细定位都极不可靠，"最可信"这个判断需要额外的证据（如长读长组装、独立队列的靶向基因分型、或功能实验）。社论直接采用了原文的措辞（most credible causal genes），没有加一句限定。同一段的"11 pleiotropic risk loci"也没有说这个数字是在什么显著性阈值、什么 LD 窗口下得到的，而不同设置会让这个数字相差数倍。

### 中介分析被写成结论，却没有交代是否做了多变量孟德尔随机化

介绍 Zou et al. 时写"They performed bidirectional Mendelian randomization and eQTL analyses and observed that MDD is likely to play a mediator role in the effect of GERD on COPD."。中介效应在孟德尔随机化框架里需要多变量 MR（同时纳入 GERD 与 MDD 的工具变量）或两步法 MR，才能把"MDD 是中介"与"MDD 只是与 GERD 共享遗传工具"区分开。社论只写了"bidirectional Mendelian randomization and eQTL analyses"，没有说是否做了多变量模型；若没有，"mediator role"这个结论就只是相关性的一种叙述。同一段接着写"Further functional mapping and annotation (FUMA) analysis revealed 15 genes associated with the progression of GERD-MDD-COPD"，FUMA 是基于位置与染色质互作的注释工具，它给出的是"候选基因"，不是"与进展相关的基因"，措辞上又滑了一步。

### 方法学工具的 95% 没有交代比较条件

介绍 3Mint 时写"They also showed that 3Mint was able to classify breast cancer molecular subtypes with a smaller set of genes in comparison to the miRcorrNet tool while achieving similar performance metrics (95% accuracy)."。这句话里有三个未定义项：95% 是在什么样本量、什么划分方式（是否嵌套交叉验证）、什么亚型体系（PAM50 五分类还是更粗的二分类）下得到的；"smaller set of genes"小多少；"similar performance"是与 miRcorrNet 的哪一个指标相比。分类任务的准确率对类别不平衡极其敏感，若某一个亚型占多数，95% 可能只是"多数类猜对"的结果。社论把这三个数字原样转述，没有一句提示读者这些条件决定了 95% 的含义。

### 收稿规模、审稿人数与取舍理由全部缺席

一段社论最基本的信息是：这个专题收到了多少投稿、接收了几篇、拒稿的标准是什么、每篇经过了几位审稿人。本文一句都没有。正文只有"we selected multi-omics studies in type 2 diabetes mellitus (T2DM) (He et al.), psoriasis (Deng et al.), Alzheimer's disease (AD) (Wang et al.), and chronic obstructive pulmonary disease (COPD) (Zou et al.). We also included a novel method for integrating multi-omics data called 3Mint"。四篇疾病研究加一篇方法学，选择的逻辑（为什么是这四种病、为什么只有一篇方法学）没有交代。对读者而言，这决定了他该把这五篇当作"该方向的代表性工作"还是"投稿池里恰好被接收的五篇"——这两种解读对引用行为的影响完全不同。

DeepSeek
