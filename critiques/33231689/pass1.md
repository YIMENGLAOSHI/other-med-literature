# PINA 3.0：癌症相互作用组的挖掘平台（*Nucleic Acids Research*，2021）
证据基础：全文（*Nucleic Acids Research*，2021；DOI: 10.1093/nar/gkaa1075）

## 第一遍：研究方法与统计

### 五个源库的快照时间不同步，只有两个给了日期

PPI 数据来自五个手工整理库：IntAct 版本 4.2.15、MINT（下载于 2020 年 5 月 21 日）、BioGRID 版本 3.5.185、DIP 版本 20170205、HPRD release 9。五者之中只有 MINT 与 DIP 标了可换算到日历的标识，IntAct、BioGRID、HPRD 只给版本号而未给快照日期。DIP 的 20170205 与 MINT 的 2020-05-21 之间隔了三年多，这段间隔意味着同一蛋白对在两个库里可能处于不同收录阶段：一个已被 DIP 收录，另一个尚未进入，或反之。对一份声称"非冗余"的合并集，源库时间不同步会直接改变边的存在与否，而本文没有做任何按时间窗对齐的处理，也没有报告各库在合并前后的边数。

### 合并与去重规则被折叠进两句旧文引用

Methods 关于统一的全部表述是下载五个库、"and unified as described in the previous versions (24,25)"。由此缺失的关键参数至少有五项：去重键用基因符号、UniProt 登录号还是 Entrez ID；跨库物种映射如何处理同源基因；自相互作用与同源二聚体是否保留；复合物成员是否被展开为两两边；A-B 与 B-A 是否合并。这五项决定了最终网络的大小与结构，且不同选择会产生显著不同的网络。本文既未复述规则，也未给出合并前各库边数、去重删除数、最终边数与节点数——唯一能查到规模的地方是一句"statistics of the current PINA release is available at https://omics.bjcancer.org/pina/stats.action"，把论文最核心的一个数字放到了站外动态页面上。数据库论文的正文若不含节点数与边数，读者连"这个网络有多大"都无法判断。

### 从未做置信度分层：非冗余不等于高可信

五个源库的证据类型并不齐平：有的以酵母双杂交为主，有的以亲和纯化加质谱为主，有的收录共结晶结构，收录口径与假阳性水平各不相同。本文只写 "non-redundant"，全文没有出现 "high-confidence" 之类的筛选口径，也没有按实验方法分层。这个缺位有直接对照：Introduction 引用的 Li 等在肺癌中鉴定的 397 个 PPI 被明确称为 "high-confidence"，说明作者清楚这一区分的重要性。当网络本身不筛证据等级，后续叠加在边上的共表达相关系数与生存显著性都会被同一批假阳性边继承；而界面把显著相关的边标成蓝或红、按相关系数调粗细，视觉上强化了"这条互作是真的"这一印象。

### 生存注释的错误控制与共表达注释不一致

共表达部分写得很清楚：Pearson 与 Spearman 相关，双尾 t 检验，P 值用 Benjamini–Hochberg 校正，"takes all PPIs in the analyzed network into account"，FDR < 0.05 才着色。但同一页的生存注释只写 "a gene with P-value less than 0.05 was considered as a candidate prognosis marker"，没有任何多重校正，也不提校正的是网络内基因数还是全基因组数。更麻烦的是切点：用户可在 90/10、80/20、70/30、75/25、60/40、50/50 六组中任选，选定后即算显著性，而不同切点下的 log-rank P 差异可以很大。允许自由选切点又不对此校正，等于把研究者自由度内置进工具；同一批数据可以被调出显著，也可以被调出不显著。同一工具内两套错误控制标准并存，是本文统计设计上最刺眼的一处。

### 蛋白模态的阈值 0.5 是按结果反推的

mRNA 的特异性分数沿用 Sonawane 等的方法，阈值取 2，"as suggested in previous studies"；蛋白模态因为用 iTRAQ 或 TMT 标记、丰度相对于混合样本或配对正常组织定量，"resulted in a distribution different from mRNA levels"，于是 "we set the cutoff as 0.5 by default ... to have reasonable numbers of proteins with tumor type-expression specificity in each dataset"。这句话把阈值的选择理由直接写成"为了让每个数据集里有数量合理的蛋白"。以目标产出量反推判定阈值，是一种典型的循环：阈值不再是分布的函数，而是作者期望的函数。且 2 与 0.5 两个数分处不同量纲，界面却用同一套颜色规则同时标注 mRNA 与蛋白的特异性节点，读者会误以为两者可直接比较。

### 同一条边的显著性取决于用户提交了多大的网络

共表达部分有一句限定值得单独拎出：BH 校正 "takes all PPIs in the analyzed network into account"。这句话的言下之意是，同一条边是否被标成显著，取决于用户这次查询的网络上共包含多少条边——网络越大，校正越严，边越容易被判为不显著；网络越小，同一批数据越容易变红或变蓝。这意味着工具输出的显著性是查询依赖的，而不是数据固有的。对一次性演示这无关紧要，对想把结果写进论文的用户，这就成了一个隐性变量：改变输入基因列表即可改变显著性，而这种改变在方法学上没有任何记录。数据库工具若把统计推断建立在"当次请求"上，就应当在文档中明确要求用户报告输入网络规模，本文没有提出这一要求。

### 无法核实（需补充材料）

五个源库合并前后的节点数与边数；去重键与物种映射规则；是否按实验方法或证据代码筛选；9870 个肿瘤样本在 33 个癌种中的逐癌种样本数；CPTAC 936 个样本对应哪 8 个癌种、来自哪些 study；TCGA 的 "batch-corrected" 按什么批次；iTRAQ/TMT 数据的批次与桥样本设计；生存分析是否对基因数做过多重校正——均未在正文给出，本批判无法核实。

DeepSeek
