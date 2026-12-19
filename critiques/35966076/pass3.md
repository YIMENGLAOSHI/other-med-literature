# 血浆游离 DNA 的 5-羟甲基胞嘧啶谱反映糖尿病肾病的分子特征（*Frontiers in Endocrinology*，2022）
证据基础：全文（*Frontiers in Endocrinology*，2022;13:910907；DOI: 10.3389/fendo.2022.910907）

## 第三遍：写作、报告规范与可复现性

### 没有受试者流程图，也没有排除标准

Figure 1 的图注只写 "Overview of study design"，是一张方法示意，不是受试者流程图。全文对 13 例对照、14 例 DM、17 例 DKD 的来源只写 "All samples were collected at the Peking University Third Hospital"，没有写抽样方式（连续、便利还是按年龄性别匹配）、没有写排除标准（感染、肿瘤、其他肾病、近期手术）、没有写拒访或样本不合格的数量。三组 44 例的构成因此无法被检验，读者既不知道这三组是怎么被"选"出来的，也不知道有多少人被排除在外。STROBE 清单未声明，也没有随文提供。

### 表格的单位与拼写错误足以改变数值解释

Table 1 把血清尿素写成 "Serum Urea (mean (SD), µmol/L)"，数值为 DM "5.8 (1.2)"、DKD "7.8 (2.8)"。以 µmol/L 计，5.8 µmol/L 在生理上不可能，正确单位应为 mmol/L；单位错了三个数量级，读者若按表头换算会得到荒谬结论。同一张表把 eGFR 的单位写成 "mL/min1.73m2 mg/L"，把两个不同量纲的字符串拼在了一起；UACR 用 "g/g" 而临床惯用 mg/g；字段名 "Creatnine" 拼写错误；表注 "eGFR estimated 'glomerular ﬁltration rate" 里有一个多余的引号。这些都属于排版与校对层面，但第一处直接关系到肾功能分期的判读。

### 图注的显著性档位与正文数字不自洽

Fig. 2 图注末尾写 "*p<0.05, **p<0.01, ***p<0.001, ****p<0.001"，最后两档数值相同，实际上不存在第四档；Fig. 6 只给 "***p < 0.001" 一个档位，既未写检验方法也未写 n。数字层面还有一处需要对齐：Fig. 3A 图注写 "An upset diagram of 62 intersected genes was found in upregulated genes"，而正文写 "A total of 72 overlapping gene markers were identiﬁed as kidney-related DhMGs"，并说明 72 由 62 个上调交集加 10 个下调交集（Fig. 3B）组成。两组数字可以并存，但图注只标 62、正文与 Fig. 3D/3E 都用 72，读者需要自己完成加法才能对上。

### 数据可得性是一句空话

Data availability 写 "The data presented in the study are deposited in online repositories. The names of the repository/repositories and accession number(s) can be found in the article/Supplementary Material."。但正文、图注与补充材料清单里没有出现任何仓库名或 accession 号：没有 GEO/SRA 编号，没有 5hmC-Seal 原始数据，没有差异基因表的位置（只在正文提到 "Additional ﬁle: Supplementary Table 1"）。一句"可在文中找到"指向的是不存在的内容，这比不写声明更糟，因为读者会以为数据已公开。软件版本这一侧反而做得较好：FastQC 0.11.5、bowtie2 2.2.9、Bedtools 2.19.1、MACS2 2.1.1、Cytoscape 3.7.1、MCODE 1.6.1、cytoHubba 0.1、ClueGO 2.5.8、R 4.1.0 都给了版本号。

### GSE 数据的处理流程整段缺失

Methods 只有一句 "GSE30528 and GSE30529 were used for DEGs screening"，接下来直接进入 5hmC 建库。用哪个包（limma、DESeq2 还是 GEO2R）、什么阈值、是否做批次校正、肾小球与肾小管两个数据集如何各自处理再合并，全部没有写。这一段的缺失使"72 个交集基因"无法复现，而 72 个基因又是后续全部网络分析与 hub 筛选的输入。

### 参考文献编号与内容错配

Methods 在描述 MCODE 时引 "(24)"，而参考文献 24 是 "MultiContrast delayed enhancement (MCODE) improves detection of subendocardial myocardial infarction by late gadolinium enhancement cardiovascular magnetic resonance"，即一种心脏磁共振成像技术，与 Cytoscape 的 MCODE 插件并非同一事物。这一处错配会让读者误以为聚类参数来自该文。同类问题还有 Methods 引用 STRING 时标 "(23)"（对应 Szklarczyk 等，正确），引用 cytoHubba 时标 "(25)"（对应 Chin 等，正确），说明编号体系本身是好的，只是第 24 条引错了对象。

### 摘要与正文的语言错误

摘要 Results 段写 "Correlation analysis indicated that the hydroxymethylation level of 5 hub genes were nagatively correlated with eGFR"，"nagatively" 应为 negatively，主谓也不一致；同段 "was found that protein levels were increased in renal tissue of DKD mice" 缺主语。关键词行写 "cell-free DNDNA"，字母重复；正文有 "desnsely connected modules"、"ulteriorly biological experiments" 等拼写与用词问题。单看都是校对，但它们出现在摘要与关键词位置，会直接影响检索与引用时的可信度。

### 伦理与补充材料编号

Ethics statement 写人样本 "reviewed and approved by Ethics Committee of Peking University Third Hospital"，无批号；动物部分写 "reviewed and approved by Laboratory Animal Center, Peking University School of Medicine"，同样无批号与批准日期。补充材料存在编号冲突："Additional ﬁle: Supplementary Table 1" 用于 5hmC 差异基因清单，而正文小鼠部分又写 "The renal injury index data of DKD mice model are shown in Supplementary Table S1"，两个不同内容共用同一编号。Supplementary Figure S3 提到的 "reduction of TET2 in patients with DKD" 在正文没有对应方法与结果描述。

### 无法核实（需补充材料）

抽样方式与排除标准、受试者流程图；DESeq2 的 padj；GSE30528/30529 的差异分析方法与阈值；5hmC-Seal 原始数据的仓库与 accession；补充材料中 Supplementary Table S1 的实际内容（差异基因清单还是小鼠肾损伤指标）；TET2 检测的方法与数据；伦理批号；Fig. 5 的 r 与 P 值——正文与可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

文本来自出版方 PDF：首页带 "TYPE Original Research"、"PUBLISHED 29 July 2022"、DOI 与 Frontiers 的引用格式块，页脚为 "Frontiers in Endocrinology" 与 "frontiersin.org" 加页码，可确认读到的是期刊排版后的出版版本。首页明确列出 "EDITED BY Zhiguo Xie, Central South University" 与 "REVIEWED BY Yu An, University of Texas Health Science Center at Houston; Jiemei Wang, Wayne State University"，即审稿人身份被具名公开，这是 Frontiers 系刊的惯例；但评审报告本身未随文发布，也未见交互式评审的公开链接。文末给出 "RECEIVED 01 April 2022 / ACCEPTED 06 July 2022 / PUBLISHED 29 July 2022"，元数据中没有 peer_reviewed 记录。全文未提及预印本、勘误、更正或版本更新；是否存在后续更正无法核实。

DeepSeek
