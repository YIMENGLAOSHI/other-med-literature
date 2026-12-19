# 异烟酰化是一种由抗结核一线药物异烟肼诱导的组蛋白修饰（*Nature Communications*，2021）
证据基础：全文（*Nature Communications*，2021;12:5548；DOI: 10.1038/s41467-021-25867-y）

## 第三遍：写作、报告规范与可复现性

### 摘要把一个修饰叫成两个名字

摘要在定义时写 "lysine isonicotinylation (Kinic), also called 4-picolinylation"，把 4-picolinylation 当作同义名。但 Fig. 1a 明确把 picolinyllysine 与 isonicotinyllysine 画成两种并列结构，正文也把 Kpic 列为与 Kinic 竞争的异构体之一，Fig. 1b 的 dot blot 更把 Kpic 单独列为需要排除的对象。同一个词在摘要里是别名、在正文里是对手，读者会以为二者等同。若作者想强调"吡啶环在 4 位"，规范写法应是 4-pyridinecarbonyl，而不是复用一个已被定义为异构体的名称。这类命名冲突在酰化修饰领域尤其有害，因为它直接影响后续文献如何检索与命名这个修饰。

### 正文与图注列出的细胞系不是同一份清单

正文写样品种类时列出 "insect cells Sf-9 ... human HepG2, HeLa, HEK293T, HCT-116, HT-29, NCI-H157, NCI-H1299, mouse embryonic ﬁbroblasts MEF cells, human HK-2, MCF-7, SUM159, SW1116, HEK293A, and MCF-10A cells"，共 15 种；Fig. 1e 的图注只列 "Sf-9, HepG2, HeLa, HEK293T, HCT-116, HT-29, NCI-H157, NCI-H1299"，8 种，并把其余归入 Supplementary Fig. 2c。方法节的 "Cell culture" 又把这 15 种细胞一并写出。三条清单并不相互矛盾，但读者从正文读到的"Kinic 在真核细胞中广泛存在"这一结论，其证据分布（哪几种在主图、哪几种在补充图、每种几次重复）只能靠逐图拼接，无法从一处获得。对于一条"广泛存在"的普遍性主张，证据的分层应当在正文交代清楚。

### 方法与图注的细胞系、酶名与统计术语有四处错位

第一处，Methods 的 "In vitro isonicotinylase reaction experiment" 写 "Transfected the HA-CBP and HA-P300 plasmids into HEK293A cells"，Fig. 4c 图注写 "HA-CBP and HA-P300 plasmids were transfected into HEK293T cells"——同一实验两种宿主细胞。第二处，Fig. 4 的标题写作 "CBP/P300 function as isonicotinyltransferases and HADC3 as deisonicotinylase"，HDAC3 拼成 HADC3。第三处，方法节写 "one-way ANOVA followed by Bonferrroni's multiple comparisons test"，Bonferroni 拼错。第四处，Fig. 1f 图注的 "quantiﬁcations" 与正文 "certiﬁcation"（"we describe the identiﬁcation and certiﬁcation of Kinic"）两处用词都不是常规表达，后者的 "certification" 疑为 "characterization"。这些错误单独看是校对问题，合起来说明图注与方法节没有经过与正文同等的核对，而这恰恰是读者复现实验时最先依赖的两部分。

### 患者样本段落有一句重复，且来源信息不全

Methods 的 "Patient tumour samples" 段落里，"All samples were obtained with informed consent at the Peking University People's Hospital." 连续出现两次，是典型的复制粘贴残留；同一段先说 "A total of ten liver cancer patients were recruited among the hospitalized patients"，再说 "Ten paired liver cancer samples were obtained from Peking University People's Hospital from September 2018 to June 2020"，同一信息写了两遍而"从多少例中随机选 10 例"这一关键问题始终没有回答。伦理信息是齐的（IRB00001052-12088，声明符合赫尔辛基宣言），但 Fig. 1f 的正常组织与 Fig. 6a、6b 的十种肿瘤组织来自何处、是否同一批伦理批件覆盖，全文没有交代。人源材料的来源与批件对这类"人体内存在某修饰"的主张是必需项。

### 图表自明性：26 个位点只有一张示意图

摘要把 "Mass spectrometry reveals 26 Kinic sites in histones in HepG2 cells" 作为主要结果之一，Fig. 3 的图注写 "The detected Kinic sites in HepG2 cells treated with 10 mM INH for 24 h using HPLC-MS/MS assay are shown in red"，但正文与图注都没有给出这 26 个位点的清单：残基编号、所属组蛋白、肽段序列、定位概率、以及是否与已知 Kac/Kbz 位点重叠。读者无法核对"26"这个数字，也无法判断这些位点是否集中在某一类染色质区域。作者在讨论里对 Kbz 与 Kinic 作了五点比较（"First... Second... Third... Fourth... Finally..."），其中"位点分布从 N 端到 C 端更广"这一条完全依赖那份未列出的位点表。以图代表的做法在这里削弱了文章最想强调的结构性差异。

### 数据可得性的两套口径

Data availability 段落先写 "The data that support this study are available from the corresponding author upon reasonable request"，紧接着给出 ProteomeXchange 的 PXD025490 与 GEO 的 GSE168473，并声明 "Source data are provided with this paper"。三种口径并存：可公开获取的组学数据、随文提供的源数据、以及"合理请求"才给的部分。第三类没有界定范围，读者不知道哪些数据属于"合理请求"才能拿到。加分项也要如实记：质谱与转录组都有公共库登录号，引物在 Supplementary Table 1，抗体货号与稀释比逐条列出（如 pan-Kinic "WB,1:1000; IF,1:200"），MNase 与 CoA 提取的缓冲液配方完整，这几项在同类文献中属做得好的。

### 无法核实（需补充材料）

Fig. 3 的 26 个位点清单与定位概率；Fig. 1f 正常组织的来源与例数；Fig. 6a、6b 十种肿瘤组织的来源机构与批件覆盖范围；正文 15 种细胞与 Fig. 1e 8 种细胞之间的对应关系与重复次数；"certification" 是否应为 "characterization"；体外反应究竟用 HEK293A 还是 HEK293T；"合理请求"可获取的数据范围——正文与可见图注均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 peer_reviewed 记录。所据文本是出版方 PDF：页脚为 "NATURE COMMUNICATIONS | (2021)12:5548 | https://doi.org/10.1038/s41467-021-25867-y | www.nature.com/naturecommunications"，首页有 "ARTICLE" 与 "OPEN" 标识及 CC BY 4.0 许可，文末给出 "Received: 13 April 2021; Accepted: 2 September 2021"，可确认为出版版本（version of record），不是接收稿。文中有 "Reporting summary. Further information on research design is available in the Nature Research Reporting Summary linked to this article"，说明按期刊要求提交了报告摘要，但该摘要未随 PDF 提供，内容无法核实。期刊的同行评审类型（是否公开审稿文件与作者回复）在正文中没有交代；全文未见预印本编号、勘误或版本更新说明。修回与接收相隔约四个半月，是否经历多轮修改无法从文本判断。

DeepSeek
