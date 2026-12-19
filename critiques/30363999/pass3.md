# ABCC4 变异修饰中国南方人群川崎病易感性（*Disease Markers*，2018）
证据基础：全文（*Disease Markers*，2018；DOI: 10.1155/2018/8638096，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 基因分型只写到"用了什么仪器"，没有一个质量指标

「2.2. SNP Selection and Genotyping」对方法的全部描述是：「We performed multiplex PCR to genotype these SNPs. Then, high-quality genomic DNA samples were genotyped by PCR using multiple gene-specific primer pairs. This step enriched the specific SNPs and, when used together with indexing primers, allowed massive parallel sequencing using an Ion Proton system (Life Technologies)」。这段没有给出任何可复现参数：多重 PCR 的引物序列、扩增子长度与重数、每个样本的测序读数、目标区域的平均覆盖深度、变异检出的阈值（最低读数、等位基因比例）、样本判读失败的判定与处理、重复样本的一致性、以及对病例/对照状态设盲的分型流程。以 Ion Proton 做靶向重测序，上述每一项都会影响基因型判定，尤其是低覆盖位点上的杂合子误判。此外，位点筛选段引用的数据库写作「kb SNP (http://www.ncbi.nlm.nih.gov/)」——"kb SNP"不是已知数据库名，给出的链接也只是 NCBI 首页而非具体资源，读者无法据此复现位点筛选。对一篇 1549 人、六个位点的关联研究，基因分型的质量信息缺失，等于把全部结果的可靠性建立在一句无法核查的陈述上。

### Table 2 的 Recessive 行填的是参照组的人数，不是暴露组

以 rs868853 为例，三档计数是 CC 18/18、CT 228/181、TT 529/575。按显性/隐性模型的定义，Recessive 一行应当填写 TT（529 与 575），但表中填的是「246 (31.74) 199 (25.72)」——246 = 18 + 228、199 = 18 + 181，即 CC+CT 的人数。也就是说，这一行把参照组当成了暴露组来呈现，而给出的 OR=0.74 实际对应的是"TT 相对于 CC+CT"。同样的写法也出现在 rs3765534（「774 (99.87) 773 (99.87)」是 CC+CT 的人数，而 TT 各只有 1 例）与 rs1751034（「307 (39.62) 316 (40.82)」对应 CT+CC，而 TT 为 468 与 458）。三处一致地把隐性模型行的两组人数填反，读者若按表头"Recessive"去理解，会把多数基因型误读成少数基因型。表格是这类研究唯一的证据载体，行内标签与数值方向相反，等于让读者在没有提示的情况下把参照与暴露对调。

### 表注、表号与缩写表都不足以让表格独立可读

三张表在正文中只有题注、没有"Table 1/2/3"字样，而正文却在引用"Table 1"「Table 2」「Table 3」。表 1 的题注「Frequency distribution of selected characteristics in Kawasaki disease patients and healthy controls.」之后没有编号；表 2 与表 3 同样。脚注的上标与正文的列头也不对齐：Table 2 列头有「P valuea」「P valueb」，脚注只解释 a（χ²）与 b（adjusted for age and gender），而「OR (95% CI) P value」这一组里的 P 值没有上标，读者无法判断它是粗检验还是回归检验。Table 1 的「Coronary artery outcomes」三行只有病例侧的人数与百分比（103、187、485，分母 775），对照侧空白，但表头写的是「Patients (n = 775) Controls (n = 774)」，形式上要求两侧都有值。文末的「Abbreviations」只列了 NCAL、CAL、CAA、ABCC4、GWAS 五项，而全文使用频率最高的 KD（Kawasaki disease）、SNP、HWE、OR、CI、MAF、UTR、MRP4 都没有列入；一份缩写在正文里被使用了几十次却不在缩写表中，读者在跨节阅读时需要反复回查。

### 数据可得性声明与文章内容不符

「Data Availability」全文为「The data used to support the findings of this study are included within the article」。文章确实包含 Table 1、Table 2、Table 3 三张汇总表，但没有任何个体层面的数据：没有每例患者的基因型、年龄、性别、冠脉分类，也没有分型原始读数。汇总表只能复算表内已有的 OR，无法支持任何再分析（例如按性别重算、校正更多协变量、或与其他研究做合并）。这句话在形式上满足了期刊的板块要求，在实质上关闭了数据共享的可能，而作者本可以在去标识后提供基因型计数矩阵与协变量编码。对一项结论落在"易感性"上的遗传关联研究，可复算性是它唯一的价值来源。

### 作者贡献只有一句，资助声明完全缺失

「Authors' Contributions」的全部内容是「Di Che, Lei Pi, and Zhenzhen Fang contributed equally to this study」。这句话说明三位作者贡献相同，却没有说明任何人做了什么：谁设计研究、谁做基因分型、谁做统计、谁判读超声、谁取得伦理批准。ICMJE 要求的分工陈述在这里完全缺失。「Conflicts of Interest」只有一句「The authors report no conflicts of interest」。「Ethical Approval」与「Consent」两节都在，批号为 2015090113，措辞是「All participants gave written informed consent」——对儿童患者而言，同意的给出者是监护人，这一句在方法节里写的是「from every participant or his/her guardian」，两处不一致。全文没有资助声明：一项从 2010 年 2 月到 2016 年 3 月、1549 人、含靶向测序的研究不可能没有经费来源，而资助方是否参与设计与分析是读者判断结论的常规信息。研究也没有声明遵循 STROBE，没有流程图，入组时间用「mainly between February 2010 and March 2016」描述，"mainly"使时间窗本身变得不确定。

### 无法核实（需补充材料）

多重 PCR 的引物序列、扩增子与重数；Ion Proton 的读数、覆盖深度与变异检出阈值；分型失败的样本数与重复一致性；分型是否对病例/对照状态设盲；表 2 隐性模型行的人数为何填成参照组；三张表的正式表号与脚注上标的对应；"kb SNP"所指的数据库；资助来源与资助方角色；作者的具体分工；去标识的个体数据或基因型计数矩阵；STROBE 清单；入组时间窗的确切起止与连续纳入情况。以上均无法从所据文本核实。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML 抽取的纯文本，保留了「Abbreviations」「Data Availability」「Ethical Approval」「Consent」「Conflicts of Interest」「Authors' Contributions」等板块，说明它对应出版方网页正文，但没有 PDF 的页码与卷期页眉，无法据此判断版式层面的差异；三张表失去表号、参考文献表只剩标题，提示转档或排版环节的信息损减。元数据中没有 peer_reviewed 字段，本文是否经同行评审无法由文本确认。正文没有交代该刊采用的评审类型，也没有出现预印本、勘误、更正或版本更新的说明；考虑到正文存在 Table 2 隐性模型行人数填反、以及 rs7986087 TT 校正置信区间上限小于下限两处硬错误，是否已有勘误需要另行核对。通讯作者姓名与单位在文本中未保留，责任作者无法确认。综上，本批判只就已见文本立论。

DeepSeek
