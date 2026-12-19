# RFC4/Notch1 信号反馈环促进 NSCLC 转移与干性（*Nature Communications*，2021）
证据基础：**非全文批判（仅摘要+元数据）**（DOI: 10.1038/s41467-021-22971-x）

## 第三遍：写作、报告规范与可复现性

### NSCLC 在摘要里从头到尾没有展开

"To understand how Notch signaling is overactivated to couple tumor metastasis and self-renewal in NSCLC cells" 是摘要的第二句，此后 NSCLC 出现了五次，没有一次给出全称。对非小细胞肺癌领域的读者这不构成障碍，但 PubMed 摘要会被大量二次数据库、指南与综述直接摘录，一个未定义的缩写会在脱离上下文的引用中变成噪音。同一段里 "NICD1" 是给了全称的（"Notch1 intracellular domain (NICD1)"），"DAPT" 则既未展开也未说明其药物类别，两个缩写的处理方式在同句中不一致。

### 把 DAPT 说成阻断 "NICD1 synthesis" 是药理学上的错位

原文写 "confers NSCLC cell resistance to treatment with the clinically tested drug DAPT against NICD1 synthesis"。DAPT 是 γ-分泌酶抑制剂，作用点是 Notch 受体跨膜段的切割，也就是 NICD1 的生成/释放环节；"synthesis" 在分子生物学语境里指转录与翻译，而 NICD1 并非由独立基因转录而来。这一处用词不是无关的细节：本文的机制正是 RFC4 阻断 NICD1 的降解，若把 DAPT 的作用点写成"合成"，读者会以为本文比较的是"生成"与"降解"两个对称环节，实际上 DAPT 阻断的是蛋白酶切割，与 RFC4 的作用层次并不对称。准确写法应是 "γ-secretase inhibitor DAPT, which blocks Notch cleavage and NICD1 generation"。

### "a DNA replication factor" 把一个复合物亚基写成了独立因子

"RFC4, a DNA replication factor amplified in more than 40% of NSCLC tissues"。RFC4 是复制因子 C（replication factor C）复合物的四个小亚基之一，该复合物作为 clamp loader 把 PCNA 装载到 DNA 上。把 RFC4 称作 "a DNA replication factor" 会让读者以为它是一个独立的复制因子，而不是一个多亚基机器的组件；对于讨论"复制蛋白如何影响转录因子稳定性"这一非经典功能，复合物与亚基的区分恰恰是理解机制的前提。

### 两处长句把因果关系压进了修饰语

第一处是 "forming a positive feedback loop between high RFC4 and NICD1 levels and sustained overactivation of Notch signaling, which not only leads to NSCLC tumorigenicity and metastasis but also confers NSCLC cell resistance to treatment with the clinically tested drug DAPT against NICD1 synthesis"。主句与 which 从句之间隔了二十余词，从句里又并列了两个不同层级的后果（肿瘤形成与耐药），末尾的 "against NICD1 synthesis" 既可以修饰 DAPT 也可以修饰 resistance，读者需要试读两次。第二处是 "Furthermore, together with our study, analysis of two public datasets involving more than 1500 NSCLC patients showed that..."——"together with our study" 放在句首，读者无法判断公共数据分析是与本文实验并列的证据，还是本文实验的补充验证。

### 摘要之外，元数据能核实的只有标题与 DOI

所据文本含标题、第一作者与单位（中山大学中山医学院免疫学教研室）、DOI 10.1038/s41467-021-22971-x、年份 2021、摘要与出版类型 "Journal Article; Research Support, Non-U.S. Gov't"。缺卷期页码、收稿与接受日期、基金编号、作者贡献、利益冲突、数据可得性、图表指引。这意味着连"本文有几张图、是否附补充材料"都无法从文本判断；对一篇宣称有两套公共数据集分析的论文，"数据可得性"这一项尤其关键——读者需要知道本文自己的测序或免疫组化数据是否上传，以及所用的公共数据集版本号。

### 数据、材料与伦理披露

摘要在这一层没有任何信息：没有数据可得性声明，没有动物实验的伦理批准与品系，没有细胞株的鉴定方式（STR、支原体），没有抗体与质粒的来源，也没有 DAPT 的厂家、溶剂与给药方案。对以"临床已在试验中的药物 DAPT"为参照的论文，DAPT 的批号、浓度与处理时长属于最低限度的材料披露，缺失使他人无法重复耐药实验。可肯定的是，摘要没有出现任何临床获益或患者治疗的表述，把结论限定在 "therapeutic and diagnostic/prognostic potential" 这一层，没有越界到临床建议。

### 无法核实（需补充材料）

- 卷期页码、收稿与接受日期；
- 基金来源与编号；
- 数据可得性声明与本文自有数据的落点；
- 两个公共数据集的名称与版本号；
- 细胞株鉴定与 DAPT 的批号、浓度；
- 动物伦理批准与品系；
- 图表数量与图注；
- 是否存在预印本版本。

## 版本与同行评审状态

本文在 PubMed/MEDLINE 中有收录记录（PMID 33976158），出版类型为 "Journal Article; Research Support, Non-U.S. Gov't"，但本库元数据没有 peer_reviewed 字段，本批判不把"已通过同行评审"当作来自元数据的事实。所据文本只有摘要与元数据，没有卷期页码、收稿与接受日期，也没有评审人信息或评审报告线索，因此评审类型、修回幅度与是否存在预印本或后续勘误均无法确认。写作与报告层面的判断只能按"已发表版本的摘要"对待。

DeepSeek
