# 负性记忆的泛化驱动心理困扰相关行为的发生（*Innovation*，2026）
证据基础：全文（*Innovation*，2026；DOI: 10.1016/j.xinn.2026.101306，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 方法整篇放进附件，正文里没有一个动物数量与伦理批件

「Materials and methods」一节的全部内容是：「The detailed methods for mice, behavioral training and testing, stereotaxic surgery, circuit manipulations, immunofluorescence staining and image analysis, single-cell calcium imaging, Retro-TRAP (translating ribosome affinity purification), RNA sequencing, and statistical analyses can be found in method S1.」

这意味着一篇正文十余页的研究论文，在正文层面不告诉读者：用了多少只小鼠、什么品系、来自哪里、如何随机分组、是否盲法判读、伦理批件号是什么、统计检验的具体参数如何。这些不是可以外置的细节——它们是判断内部效度的基础。尤其对一项包含十余个行为队列、每个队列 n 从 4 到 13 不等的研究，读者需要知道每批动物的来源与批次，才能判断组间差异是否被批次效应污染。

同类期刊对动物研究的通行要求是把伦理批件、动物数量、随机化与盲法写在正文方法节或至少给出摘要式陈述。本文把它们整体外置，虽然形式上不算缺失（附件里应当有），但正文的可评估性被显著削弱。

### 图注里的统计与术语错误集中在最关键的几张图上

Fig. 1 的图注写「analyzed by one-way ANOVA followed by Turkey's post hoc test or two-way ANOVA followed the Sidak's post hoc test」——Tukey 被写成 Turkey（火鸡），「followed the」缺介词。这类错误本身不影响结论，但它出现在全文第一张图、也就是「双重分离」这一核心主张的证据图上。

同一张图的图注还有一处概念混用：「(H and M) Quantification of sucrose preference (DI)」。DI 在前文被严格定义为社交互动中的辨别指数（「time exploring the stranger mouse subtracted by time exploring the toy mouse as a fraction of total exploration time」），而蔗糖偏好是另一套计算。给两个不同的量共用同一个缩写，读者无法判断 H 与 M 两个面板的纵轴到底画的是什么。

显著性标注也不统一。Fig. 1 与 Fig. 2 的图注是「∗p < 0.05, ∗∗p < 0.01, ∗∗∗p < 0.001, ∗∗∗∗p < 0.0001」，而 Fig. 6 的图注写成「∗p < 0.05, ∗∗p < 0.01, ∗∗∗p < 0.001, ∗∗∗∗p < 0.001」——四颗星被定义为 0.001，与三颗星相同。这不是排版小事：读者看到四颗星会以为 p 值比三颗星更小，而按图注的定义两者等价。全篇没有一处给出具体 p 值或检验统计量。

### 摘要的四层证据被写成并列，实际强度差别很大

摘要的骨架是「behavioral → circuit → ensemble → molecular」四层，每一层都用同样肯定的语气：「found」「identified」「revealed」「demonstrated」。实际证据强度是：行为层是多个 n = 4 到 13 的组间比较；环路层是化学遗传与光遗传的双向操纵（较强）；集群层是相关性统计与分类器（较弱）；分子层是 RNA 测序加单基因敲低（中等）。

把四层写成并列会产生一种「多层面互相印证」的印象，而实际上四层之间存在依赖关系：环路操纵的行为读出就是那五个行为测验，分子操纵的行为读出也是那五个测验，集群层的「重叠」又建立在同一批行为标签上。所有层面共用同一套结局，因此它们不是四条独立证据，而是同一条证据链在四个高度上的切片。一旦行为测验的效度存疑，四层会同时松动。摘要没有提示这种共线性。

### 公共摘要与正文的措辞不一致，且公共摘要里有一处术语错误

公共摘要第三条写「Actin remodeling in medial prefrontal cortex to bed nucleus of the stria terminals links memory to distress」——「stria terminals」应为「stria terminalis」，这是解剖学名词的拼写错误，出现在面向公众的摘要里，位置相当显眼。

第四条写「Post-encoding modulation of memory generalization altered stress-related phenotypes, minus stress intensity」。「minus stress intensity」这个短语在英文里读起来像是「减去应激强度」这一操作，而正文想表达的是「应激强度未被改变」。两者在公共传播语境下的差别很大：前者暗示存在一个把应激强度扣除的实验设计，后者只是一句基于时序的推断。公共摘要的读者不会去核对正文，这类措辞应当更保守。

### 数据与代码的可得性只覆盖了一半

「Data and code availability」写：「The RNA sequencing data generated for this study have been deposited to the GEO repository under accession number GSE248449. All other data are included in the main text and supplemental materials of this article. Further information of this study and the custom code are available upon reasonable request from the corresponding authors.」

测序数据入库是规范的做法，值得肯定。但本文技术含量最高、也最需要公开的部分恰恰没有公开：钙成像的细胞分割、事件提取、细胞对相关、聚类与分类器的完整流程，以及 c-FOS 网络构建与节点剔除的计算脚本。这些步骤里有大量主观参数（细胞的纳入排除标准、事件检测阈值、聚类数、分类器的二分方式），换个参数结论可能就变。写成「upon reasonable request」等于把可复现性交给了作者的意愿，而这与期刊当前对代码共享的期待不符。

同一节还没有说明行为学原始数据（每只动物每个测验的逐次记录）是否可得。本文的 n 很小，个别动物的数据点对结论影响很大，原始数据的公开比测序数据更能帮助读者判断稳健性。

### 资助信息在文本中只剩空括号，作者贡献与署名之间的对应也不清楚

「Funding and acknowledgments」一节写的是：「This work is supported by grants from the (no. to X.Y. and Yanni Zeng), (no. and to X.Y., to W.J.-L., and to Yanni Zheng), (no. to X.Y. and to W.J.L.), the (no. and to W.J.L. and to X.Y. and W.J.L.), (no. to X.C.) and (no. to X.Y.).」

所有的资助机构名称与项目编号都缺失，只剩下括号与「no.」。这可能是 HTML 转换时把上标或特殊字符吞掉了，也可能是原稿在出版流程中丢失。无论哪种，读者无法核对资助来源与是否存在利益关联，而这在期刊的披露要求里属于必填项。

署名同样有一处需要核对的地方：作者贡献里出现了「Yanni Zeng」与「Yanni Zheng」两个拼写，正文中又统一简写为「Y. Z.」。同一份文稿内作者姓名出现两种拼法，会让贡献声明无法与作者列表一一对应；读者也无法判断这是同一位作者的两种写法，还是两位不同的人。

### 无法核实（需补充材料）

method S1 中的动物数量、品系、来源、随机化、盲法与伦理批件号；每批动物的实验批次与时间跨度；行为学原始逐次记录；钙成像分析的细胞纳入标准、事件阈值与代码；c-FOS 网络的脑区总数、边数与多重比较处理；网络中枢排名的重采样稳定性；随机森林的二分标准与交叉验证方式；K-means 的 k 值选择；G index 的分布与是否取对数；资助机构名称与项目编号；作者姓名拼写与贡献声明的对应关系。以上信息在正文与可见补充材料中均未给出，本批判无法核实。

## 版本与同行评审状态

本文所据为 *Innovation* 2026 年发表版本（DOI: 10.1016/j.xinn.2026.101306），文本包含 Graphical abstract、Public summary、Results、Discussion、Resource availability、Funding、Author contributions 与 Declaration of interests，但未标注收稿、接收或修回日期。期刊实行匿名评审，本文件未见审稿报告或作者回复链接，故无法判断上述统计单位（细胞与动物）与多重比较问题是否在评审中被提出。全文未提及预印本、勘误或版本更新。文本中保留了「Turkey's post hoc test」「stria terminals」「interwined」「out results」等多处错误，说明这份 HTML 未经过逐句校对，出版版本是否已修正无法核实。因此本批判的结论仅针对这一份文本。
DeepSeek
