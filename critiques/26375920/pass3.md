# ADTRP 启动子常见变异与中国南方汉族早发冠心病相关（*PLoS One*，2015）
证据基础：全文（*PLoS One*，2015；DOI: 10.1371/journal.pone.0137547，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 诊断标准被挂上了 AHA 的名，但列出的条目不是 AHA 标准

`Methods` 写"Eligible standards of CAD conform to the diagnostic guideline declared by American Heart Association"，随后列出六条，其中第五条是"50% ≤ luminal stenosis < 70% and simultaneously younger than 50 (male)/55 (female) years old"，第六条是"25% ≤ luminal stenosis < 50% and younger than 40 (male)/45 (female) years old"。

以 25% 到 50% 的狭窄、且年龄低于 40 岁作为冠心病的诊断依据，是一个为扩大病例数而设的宽口径，不是任何一份 AHA 指南的判据；把年龄与狭窄程度绑定的写法也只在少数早发冠心病研究里出现。最要紧的是，这份宽口径与本文的早发定义（≤50/55 岁首次诊断）互相纠缠：按第六条入组的人本身就"年轻且狭窄轻"，他们天然集中在早发组，于是早发组与对照组在冠脉病变的严重程度上不可比。这一层后果，方法段与讨论都没有提。

### 摘要给出的单倍型 OR 与表内频率对不上，而表注不说模型

摘要写"A haplotype AGCG (constructed by rs2076188, rs7753407, rs11966356 and rs1018383) was identified to protect subjects from early-onset CAD (OR = 0.332, 95% CI = 0.105–0.879, adjusted P = 0.010)"。Table 4 给出的频率是：该单倍型在病例 0.373、对照 0.434。

按每拷贝计算，(0.373/0.627)÷(0.434/0.566)=0.595÷0.767=0.776。报告值是 0.332，约为前者的平方，提示作者用的可能是"单倍型纯合 vs 其他"的基因型模型。但 Table 4 的表注只写"ORadj, odds ratio after adjustment for the covariates"，没有一句说明 OR 是每拷贝还是按基因型二分。读者无法判断 0.332 与 0.105–0.879 这个区间是在哪个模型下算出来的，也无法与其他单倍型研究对照。

### Table 1 的年龄一行是两个不同的量

表内写"Age a (years) 64.86 ± 11.422 / 59.70 ± 12.106"，脚注写"aAge at the first diagnosis for CAD and age at the time of enrollment for control"。也就是说，病例那一列是首次诊断年龄，对照那一列是入组时年龄。

脚注把差异说明了，但比较本身仍然错位：对照的"入组年龄"没有对应的"首次诊断"概念，而病例的入组年龄可能比 64.86 更大。若目的是说明两组年龄可比，应当同时给出两组的入组年龄；若目的是说明病例发病更早，那 59.70 这个对照值不构成参照。Table 1 的 P=0.0017 是建立在这两个不同定义的量上的。

同一张表还有精度与写法的混乱：性别与年龄的 P 值在正文写"P = 9.0×10−4"、在表内写"0.0009"；TG、LDL-C 给中位数（四分位距），Tch、HDL-C、年龄给均值±标准差，而 `Statistic analysis` 只说用 χ² 与 logistic 回归，没有说明连续变量在模型里如何进入。

### 三处"data not shown"承担了关键论证

`Results` 与 `Discussion` 共有三处以"data not shown"代替数据：晚发 CAD 的全部分析、rs11966356 与 rs1018383 的表达比较、以及"we also found ADTRP mRNA expression..."相关的补充结果。

其中第一处最要紧。"早发有、晚发没有"是本文解释遗传异质性的唯一依据，而这个对比既没有数字、也没有交互检验、也没有表格。第二处同样：三个位点被并列为"显著"，但表达证据只给了 rs7753407 一个，另两个以"Similar results ... were obtained (data not shown)"带过。对一篇没有补充材料的论文，"data not shown"等于把可核查性降到零。

### 关键参数缺失：分型质量、效能、伦理与数据

全文没有任何一处给出八个位点的分型成功率、重复一致率、空白对照结果。质量控制只有一句"20 samples were randomly selected for direct DNA sequencing to verify the genotyping results. All sequencing results matched that by the MassArray method."——20 例、八个位点、共 160 个基因型，这个规模能发现系统性错误，但对低频基因型的误判不敏感。

`Statistic analysis` 写"Statistical power was calculated with Quanto system"，全文没有效能数值。对一个以"调整后才显著"为核心的结论，效能恰恰是最需要交代的。

伦理段写"This study was approved by the ethics committee of Sun Yat-Sen University and complied with the Declaration of Helsinki"，没有批号，没有说明血样是临床剩余血还是专为研究采集。文末没有资助声明、没有作者贡献、没有利益冲突声明、没有数据可得性声明——四份必需声明一份都没有。对一篇以基因型数据为核心的论文，缺少数据可得性意味着 Table 2 至 Table 4 的任何一个 OR 都无法被独立复算。

### 术语、拼写与缩写的不一致

`Methods` 里"Subjects with congenital heart disease, childhood hypertension, typeIdiabetes, myocardial bridge or myocardial spasms were excluded"一句有两处问题："typeIdiabetes"显然是"type 1 diabetes"在排版中丢字，"myocardial spasms"应为"coronary artery spasm"（心肌痉挛不是一个诊断）。

缩写体系也不统一：方法段写"type 2 diabetes"，Table 1 用"T2DM"，正文用"diabetes"；"Tch"与"total cholesterol"混用；"CAG"在首次出现处展开为"coronary angiography (CAG)"，但同一段的第 2、3 条又用"percutaneous coronary intervention"与"coronary artery bypass graft"的全称而不给缩写。"MassARRAY® Genetic Analysis System (Sequenom...)"与"MassArray method"两种大小写并存。

图注的规则也要读者自己领会：Fig 1 的说明写"D' was signed with a number in a diamond. Red diamond without a number refers to D' = 100."，即"没有数字的红菱形等于 100"，这是一个需要记住的例外规则，而图内并没有标出哪些菱形是红的（在无彩色版本中完全失效）。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法据版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段；正文未附审稿历史、编辑姓名或评审报告，*PLoS One* 的评审模式（该刊通常公开审稿历史）在本文文本中查不到任何交代，也没有审稿历史链接。是否存在预印本、勘误、更正或版本更新，正文一字未提。可确认的是 DOI 10.1371/journal.pone.0137547、伦理批件仅以"the ethics committee of Sun Yat-Sen University"指称而无编号；其余版本信息无法核实。

DeepSeek
