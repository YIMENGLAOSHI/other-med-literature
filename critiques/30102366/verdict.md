# 将疾病与基因型、表型及环境暴露相关联的计算资源（*Briefings in Bioinformatics*，2019）
证据基础：全文（*Briefings in Bioinformatics*，2019；DOI: 10.1093/bib/bby071，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **自称"systematically review"，却没有任何检索策略（第一遍发现，最要害）**：正文开头写"Here … we systematically review the public computational resources"，但全文没有检索数据库、检索式、时间窗、纳入与排除标准，也没有初筛与最终纳入的数量。资源清单的完备性因此不可评估，"more than 100 computational resources"这一量级断言也无法由文中表格复算——把 Table 1（约 46 个数据库）、Table 2（约 51 个）、Table 3（约 24 个工具）、Table 4（6 个）、Table 5（5 个平台）相加并去重，约为 80 余项。对一份资源选择指南，这等于方法的缺失。

2. **数字与成员资格在正文、Table 1、Table 2 之间对不上（第一遍与第三遍共同发现，最要害）**：CTD 在正文是"over 30.5 million toxicogenomic relationships"，在 Table 2 是 1 379 105 + 202 085 + 33 583（约 161 万），相差近二十倍，而 CTD 被明确推荐；MARRVEL 在 Table 5 是"12.3 million variants; 6.95 million genotype–phenotype relationships"，正文却写"about 18 million public data records"；Table 2 收录的 Gene2phenotype、LOVD 2.0、MITOMAP、miRNASNP、MouseNet v2、ExposomeExplorer、CEBS 七项在 Table 1 中缺席，Table 1 的 FINDbase 又不在 Table 2 中；引言点名的 dbGaP 两张表里都没有。

3. **清单的时点与维护状态没有被处理（第二遍发现，重要）**：Table 2 的统计日期覆盖 2012–2018 年，HMDD 的"Jun 2013p"数字在正文里仍被称为"The current release"；Table 3 的"Regular update"列记录了 SIFT"Last update in Aug 2011"、LRT"Last update in Nov 2009"、IMHOTEP"Unknown"，等于一份停更清单，但推荐句从未据此区分活跃与存档工具。综述发表于 2019 年，读者拿到手的却是一份混合了六年前数字的横断面。

**可信度评级与判断**

评级：**低**。判断：**可作为资源索引使用，不可作为"系统综述"或选型依据引用**。如需引用，只能这样写："该文按基因型、非编码 RNA、基因组变异、群体频率、模式生物、环境暴露与药物七类，汇编了人类疾病相关计算资源的名称、主要功能与各资源自报的规模（统计时间多为 2012–2018 年）；该文未报告检索策略与纳入标准，文中若干规模数字与表格不一致，推荐结论亦未给出判据。"

理由：先说本文真正有用的部分。作为一份检索入口，它的覆盖面的确宽：七类分组清楚，每类都点出了代表资源与各自定位（OMIM 对孟德尔病、Orphanet 对罕见病、DIDA 对双基因病、DiseaseMeth 对甲基化），Table 4 把六个表型驱动工具的可用形式、操作系统依赖、输入文件与每例限制列了出来，这张表对实际使用者价值最高；Table 5 说明各平台整合了多少个上游资源，也提供了一个可比较的维度。写作上，Key Points 五条与正文结构一一对应，没有空话。

但评级不能因此提高，原因是它的核心主张与它的方法不匹配。一篇声称"systematically"的综述，最低限度要交代检索与筛选，否则读者无法区分"作者没有收录"与"该资源不合格"；一篇要给临床医生做选型建议的综述，最低限度要让推荐可复算，而本文的推荐只凭"maturity and the data quality"四个字；一篇以数字规模作为推荐理由的综述，数字本身在正文与表格之间差一个数量级。加上作者自有工具（VarCards）以第三人称出现在清单中而全文没有利益冲突声明，推荐的中立性也无法由文本自身保证。这些问题都不是笔误级别：它们共同使这份清单只能被当作索引，不能被当作评价。

需要补充一句公允的话：2019 年时点上，把基因型、表型、暴露、药物四类资源放在同一张框架里讨论的综述确实不多，Figure 2 提出的"统一本体 + 统一评分"的设想在方向上是对的。问题在于文章把这一设想写成了对现状的总结，而不是对未来的建议。

还有一点与评级直接相关：这篇综述的读者定位是"researchers and clinicians"，但两类读者的需求差别很大。研究者需要知道哪个资源的数据可以批量下载、哪个工具的输入格式是什么；临床医生需要知道在只有 VCF 与一组 HPO 词的情况下第一步做什么。本文对前一类需求提供了部分答案（Table 3、Table 4 的输入输出描述），对后一类几乎没有提供任何可执行路径，结尾 Figure 2 给出的是一个尚不存在的平台蓝图。也就是说，它对两类读者都没有完成"帮助选择"这一任务，只是在两类读者之间提供了一份资源名录。若作者愿意把推荐表与决策路径补上，这份材料仍有二次使用的价值；按现状，它更适合被当作检索起点，而不是选型依据。

**归属仅到院系/医院级**：本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**无法核实清单**

- 检索式、检索数据库与检索日期；
- 资源初筛与最终纳入的数量及排除理由；
- "more than 100"这一计数的构成与去重规则；
- CTD"30.5 million"与 Table 2 约 161 万的口径差异；
- MARRVEL 的"about 18 million"如何由 12.3 million 与 6.95 million 得出；
- Table 1 与 Table 2 成员不一致的原因；
- dbGaP 未进入任何表格的原因；
- 各资源在 2019 年的实际版本与规模；
- 工具性能比较（Eigen 对 CADD、MutationTaster2、Phen-Gen 对 eXtasy 等）的基准数据集与版本；
- VarCards 作者与本文作者是否为同一人，以及是否存在需披露的利益关系；
- 各资源的许可、注册与 API 限制。

**最关键的三条修改建议**

1. **补上方法段并公开清单**：写明检索的数据库、检索式、时间窗与纳入/排除标准，给出初筛与纳入数量；把全部资源的名单、版本、统计日期、URL、许可与 API 条件做成一张可下载的表，并在正文给出计数规则，使"more than 100"可复算。
2. **统一数字口径并修正表格**：对 CTD、MARRVEL 等规模数字回到同一版本的官方页面重取，统一"关联数/关系数/记录数"的定义；补齐 Table 1 与 Table 2 的成员差异（至少加入 Gene2phenotype、LOVD、MITOMAP、miRNASNP、MouseNet、ExposomeExplorer、CEBS、FINDbase 与 dbGaP），把 Table 1 的 √(M)/√(F) 记法改为三档明确标注。
3. **把推荐变成可复算的判断**：为"maturity""data quality"给出可观察的代理指标（最近更新时间、人工审校比例、注释来源数、是否提供 API、许可类型），据此生成一张推荐表；对 Table 3 中"Last update"早于五年的工具明确标注为"存档/慎用"，并在正文中说明作者自有资源（VarCards）的身份，补上利益冲突声明。

DeepSeek
