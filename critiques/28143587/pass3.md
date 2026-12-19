# 肠道菌群失调促进高血压的发生（*Microbiome*，2017）
证据基础：全文（*Microbiome*，2017；DOI: 10.1186/s40168-016-0222-x）

## 第三遍：写作、报告规范与可复现性

### 图注与正文把两个 AUC 的对象写反了

正文写 "We could detect HTN individuals accurately based on the gut CAGs + metabolites, as indicated by the area under the receiver operating curve (AUC) of up to 0.91, and 95% confidence interval (CI) of 0.75–1 (Fig. 6a). Similarly, comparing to the other variables, the variable of CAGs + metabolites was more effective to classify pHTN samples from controls, showing an AUC of 0.89, and 95% CI of 0.65–1 (Fig. 6b)"。而 Fig. 6c 的图注写 "AUC = 0.91 for control versus pHTN (n = 12, red curve), AUC = 0.89 for control versus HTN (n = 12, green curve), and AUC = 0.57 for pHTN versus HTN (n = 13, blue curve)"。正文与图注对同一个数字赋予了相反的对象。这不是笔误层面的小问题：读者引用 AUC 时会连带引用对象，两处矛盾意味着至少有一处是错的。这类矛盾的危害有传导性：后续综述若按正文引用，就会把 0.91 记在"高血压 vs 对照"名下，而图注支持的是"前高血压 vs 对照"；两个数字在临床意义上并不等价，前者的样本量分配与后者的患病率背景都不同。若作者能在 Fig. 6 的每个面板上直接标注分组与人数，这一矛盾在排版阶段就会被发现；目前的做法是把人数只写在图注里，正文另起一套叙述，两者缺少交叉核对。

### 降维方法的名称在结果与方法之间不一致

Results 写 "Principal Coordinate Analysis (PCoA) using Jensen-Shannon distance was performed to cluster the 196 samples into two distinct enterotypes (Fig. 1d)"，而 Fig. 1d 的图注写 "A total of 196 samples are clustered into enterotype 1 (blue) and enterotype 2 (red) by PCA of Jensen-Shannon divergence values"。PCoA 与 PCA 在距离保持上并不等价，Jensen-Shannon 距离对应的是前者而非后者。Methods 又写 "The community types of each sample were analyzed by the PAM method using relative abundance of genera"，三处方法名各不相同，读者无法判断实际用的是哪一种，也就无法据此选择同样的聚类方法做复现。肠型分析本身在方法学上也有争议：群落结构更接近连续梯度，"二分"往往是算法强加的结果，稳健的做法是报告多种聚类数下的轮廓系数与稳定性重采样，本文只用了 CH 指数一条依据。肠型的可重复性还有一层风险：PAM 聚类对初始中心敏感，换一种初始化可能得到不同的两个簇，本文没有报告重采样下的簇归属一致性（如 Jaccard 稳定性），而这正是判断"两个肠型是否真实存在"的关键。

### 拼写错误集中在菌属名与结论句

结果中写 "Anaerotruncus, Coprococcus, Ruminococcus, Clostridium, Roseburia, Blautia, and Bifidobasterium were confirmed to be deficient"，Bifidobacterium 被拼成 Bifidobasterium；同段把 Enterobacter 写作 "Enterbacter"（"Klebsiella, Prevotella, and Enterbacter"），另处写 "Oscillbacter"（正确为 Oscillibacter）。摘要前的关键句更是写着 "demonstrated the crucial role of disordered GM in triggering thigh BP by human fecal microbiota transplantation into GF mice"，"thigh BP" 显然是 high BP 之误。菌属名错误会直接影响数据库检索与下游元分析中的名称匹配。更值得注意的是 "thigh BP" 出现在结论性长句里，说明这句在定稿前没有被通读；同一段还有 "intervening" 一类非常规动词选择。对一篇被高频引用的论文（该文被引已逾千次），这类错误会随引用扩散到二手文献。除拼写外，文中还有若干术语不统一：同一菌属在不同段落分别写作 "Faecalibacterium" 与 "Fecalibacterium"（后者出现在引文标题的转述里），"Enterbacter" 与 "Enterobacter" 并存，读者在检索 Supplementary Table 时容易漏项。

### 粪样保存条件低于宏基因组与代谢组的要求

Methods 写 "Stool samples freshly collected from each participant were immediately frozen at −20 °C and transported to the laboratory with ice pack"，DNA 提取在第三方公司完成。对鸟枪法宏基因组而言，−20 °C 短期保存可接受，但若运输与入库间隔较长，革兰阴性菌（如 Prevotella、Klebsiella）与革兰阳性菌的裂解效率差异会改变群落比例；本文最核心的结论恰恰落在 Prevotella 与 Klebsiella 上。文中没有给出采集到提取的间隔时间，也没有保存温度与时间的敏感性分析。若要补，最省事的办法是从同一份粪样分装两管，一管 −20 °C、一管 −80 °C，比较 16S 与宏基因组的属水平相关性；本文已有 16S 数据，做这一步的成本很低。若不补，读者只能假设保存条件对两组是同等影响的——这一假设在两组样本采集时间不同（三组并非同期入组）时未必成立。

### 报告规范未声明，动物实验要素不齐

全文没有提到 STROBE 或任何观察性研究报告规范，也没有提到 ARRIVE。粪菌移植部分写 "Male GF mice aged 8–10 weeks were randomly distributed into two groups and orally inoculated (200 μL for each mouse) twice at a 1-day interval"，但随机化方法、供体到受体的分配方式、血压测量的顺序与操作者是否知情均未交代。供体特征只写在 "Additional file 11: Table S17"，正文没有任何一句描述两位高血压供体与一位对照供体的年龄、BMI 与用药。对一项以因果推断为目标的移植实验，这些是最基本的报告项。报告规范的缺失不只是形式问题：STROBE 会迫使作者逐项交代混杂控制与缺失数据，ARRIVE 会迫使作者交代随机化、盲法与样本量，而这三项恰是本文最薄的地方。补一份清单，读者对证据强度的判断会精确得多。

### 数据可得性只覆盖了宏基因组的一半

"Availability of data and materials" 写 "The data set supporting the results of this article has been deposited in the EMBL European Nucleotide Archive (ENA) under BioProject accession code PRJEB13870"。宏基因组有了去处，但代谢组原始数据、临床变量表、随机森林模型与代码均未说明可获得性，Additional file 2 只是一份汇总表。以今天的标准，至少应给出代谢组数据的存放库与编号、分析脚本的版本库链接；否则"分类器 AUC 0.91"这一结果无法被独立重建，也无法检验特征选择是否泄漏。相对地，宏基因组部分的公开做得很到位：给出 BioProject 编号、测序平台与读长、组装与注释软件版本（SOAPdenovo2、MetaGeneMark、CD-HIT 0.95、DIAMOND、MEGAN），参数也逐项列出。这说明作者并非不重视可复现，而是把功夫集中在了测序侧。

### 无法核实（需补充材料）

Fig. 6 中 AUC 与分组的正确对应；Fig. 1d 实际使用的降维方法；粪样采集到 DNA 提取的间隔；供体的临床特征；随机化与血压测量盲法；代谢组原始数据与聚类参数；随机森林的实现代码与特征选择流程；STROBE/ARRIVE 清单；评审记录——以上均无法核实。

## 版本与同行评审状态

元数据没有 peer_reviewed 字段，本批判不把"已经同行评审"当作来自元数据的事实。所据文本是 BioMed Central 排版 PDF 的抽取形态：每页页眉为 "Li et al. Microbiome (2017) 5:14"，页脚为 "Page X of 19"，首页有 DOI、Open Access 标识、作者与单位列表以及通讯作者邮箱；正文含 Abstract、Background、Results、Discussion、Conclusions、Methods、Additional files、Funding、Availability of data and materials、Authors' contributions、Competing interests、Ethics approval、Author details 与 65 条参考文献，结构完整。图注在抽取后与正文交错，"Fig. 6a/6b/6c" 的对应关系需要靠上下文重建，这也是上文所指矛盾难以一眼看出的原因之一。文本给出 "Received: 25 July 2016 Accepted: 13 December 2016"，可确认经过编辑流程；但没有编辑姓名、评审人致谢或评审报告，评审形式与深度无法确认。是否存在预印本、勘误或更正，文本未提及，无法确认。

DeepSeek
