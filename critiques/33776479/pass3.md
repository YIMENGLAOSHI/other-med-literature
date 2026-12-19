# 基线远处转移对埃克替尼一线治疗的 EGFR 突变Ⅳ期非小细胞肺癌患者的预后价值（*Cancer Management and Research*，2021）
证据基础：全文（*Cancer Management and Research*，2021；DOI: 10.2147/CMAR.S298579，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要的两个小标题互换了内容

摘要的结构是 Purpose / Methods / Patients and methods / Conclusion。按常理，"Methods"应写设计与对象，"Patients and methods"应写具体方法。本文恰好相反："Methods"下面写的是"A total of 216 patients with EGFR-mutated stage IV NSCLC who received first-line icotinib treatment were retrospectively enrolled. The associations between the presence of distant metastasis..."（属于设计与对象），而"Patients and methods"下面写的是"The presence of distant metastases was not associated with progression-free survival. Patients with liver metastasis showed a significantly shorter OS..."（全部是结果）。也就是说，结果被放在方法标题下，方法被放在另一个方法标题下，而真正的结果没有独立标题。读者从摘要抓取"结果"时会读到一段方法描述。

### 同一个客观缓解率在正文与讨论里差 0.2 个百分点

`Association Between Distant Metastasis and Treatment Response to First-Line Icotinib` 一节写"The ORR was 69.4% for patients treated with first-line icotinib"，`Discussion` 却写"Our study observed a similar ORR of 69.6% and a median PFS of 10.3 months from our cohort"。150/216=69.44%，四舍五入为 69.4%，因此讨论里的 69.6% 是错的。这个数字出现在与既往研究（"The prior studies showed an ORR of 62.9% and a median PFS of 11.2 months"）做比较的句子里，差 0.2 个百分点不影响结论方向，但它说明正文与讨论的数字不是从同一张表读出来的。

### 基线表被放进了补充材料

`Patient Characteristics` 一节写"The baseline clinical characteristics of the study population were summarized in Table S1"，正文里没有一张完整的基线表。读者能看到的唯一分组表是响应者与非响应者的比较（"The Difference of Basic Characteristics in Responders and Non-Responders"），而这张表没有标注表号，也没有给出年龄、性别、吸烟、病理类型、ECOG 在全队列的分布——这些信息只能去补充材料找。一篇以"某转移部位的预后价值"为主题的论文，把 216 例的基线整体分布放到补充材料，等于让读者无法在正文内判断肝转移 19 例、脑转移 59 例、肺转移 91 例的相对权重。

### 表格里的一个 P 值等于它上面的 HR

Table 2（PFS 单因素与多因素）中"Lung metastasis (contralateral) with vs without 0.871 (0.664–1.144) 0.871"——HR 与 P 值完全相同。统计上 HR 恰好等于 P 值的概率极低，这一格几乎肯定是把 P 值误填进了 HR 列，或把 HR 填进了 P 值列。同表"Age ≥60 vs <60 years 1.311 (0.999–1.720) 0.051"的置信区间下限 0.999 与 p=0.051 是自洽的，说明该列其余部分可信；问题集中在肺转移这一行。此外，正文引用该表时写"(HR: 1.311, 95% CI: 0.999–1.720, `p=0.051; Table 2)"，句中出现一个多余的反引号。

### 单位、字形与符号的损耗

`RESULTS` 与摘要里的生存时间写作"14.6m vs 33.0m""26.5m vs 33.8m"，而正文其余处写"months"，同一篇文章两套单位。Table 1 的年龄分组写作"˂60"，用的是 U+02C2 而非小于号"<"。心包转移的比例在 `Patient Characteristics` 一节写"2.8% had pericardial metastasis"（6/216），而 Table 1 的心包转移为"Presence 6 (4.0%) 1 (1.5%)"，合计 7 例（3.2%）；"other organs"一行的 3.2% 与心包转移的 2.8% 因此无法与表内计数一一对应。Table 1 的末行"Total patients 150 66"排在所有变量之后，读者要先看到 150 与 66 才知道两列的分母。

### 伦理、资助与数据可得性

`Patients` 一节写"This study was approved by the Ethics Committee of the Fourth Hospital of Hebei Medical University and conducted in accordance with the Declaration of Helsinki. As this study is retrospective, the requirement for informed consent by the ethics committee was waived. All data on the patients were anonymized or maintained with confidentiality."这三句写得比多数同类文章清楚，是加分项，但缺伦理批号。全文没有资助声明，没有作者贡献说明，没有数据可得性声明，只有文末一句"Disclosure: The authors report no conflicts of interest in this work"。对一项 216 例、含 4 种 EGFR 检测平台与多因素模型的回顾性研究，无数据可得性声明意味着 Table 2/3 无法被第三方复算。

### 同一个变量在正文与表格里用两种统计口径

`Patient Characteristics` 写"with a median age of 59.4 years (ranged from 31 to 83 years)"，而同一段引用的 Table S1 在正文表格里给出的年龄写作"60 (31–83)"。中位数 59.4 带一位小数、表里写 60，两处口径不同；更关键的是 `Statistical Analysis` 写"t-test for continuous variables"，即年龄被当作正态连续变量做 t 检验，而正文与表格都用中位数（四分位或全距）描述。方法写的检验与结果写的描述统计不匹配。

同类问题还有响应者表的年龄行："Age (range), years 60 (31–83) 60 (33–80) 0.778"，行标题写"range"，数值却是中位数；下面的"≥60 80 (53.3%) 34 (51.5%)"又把它二分。一个变量在同表内以三种形式出现（中位数、全距、二分类），读者无法判断 0.778 这个 P 值是对哪一种形式算的。

### 无法核实（需补充材料）

STROBE 清单是否随投稿提交；筛查与排除人数；Table S1 的完整基线；肺转移一行 HR 与 P 值的正确取值；心包转移究竟是 6 例还是 7 例；中位随访时间；四种 EGFR 检测方法各自的一致性；伦理批号；资助来源；作者贡献；个体水平数据——正文与可见材料均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 `peer_reviewed` 记录；所据文本是 PMC 正文 HTML，非出版方 PDF 排版版，无页码与期刊页眉页脚，因此无法从版式判断其为定稿还是接收稿。正文与文末的 `Disclosure` 只有利益冲突一句，未交代期刊的同行评审模式（开放评审、单盲或双盲），也没有致谢审稿人的段落。文本中未见预印本编号、勘误或版本更新说明；是否存在补充材料版本的更替，在这份 HTML 中无法确认。作者是否按 STROBE 提交清单，同样无法核实。

DeepSeek
