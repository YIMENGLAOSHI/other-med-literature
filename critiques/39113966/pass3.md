# 一氧化碳中毒与心血管疾病风险的关联：系统综述与 meta 分析（*Heliyon*，2024）
证据基础：全文（*Heliyon*，2024；DOI: 10.1016/j.heliyon.2024.e34062，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 声明遵循 PRISMA 2020，但清单要素大面积缺失

`## Literature review` 写"This evidence-based analysis adheres to the guidelines outlined in the PRISMA 2020 Statement ... and was prospectively registered with PROSPERO (CRD42023478507)"。登记号与声明都在，但 PRISMA 2020 要求的若干项在正文中找不到：没有完整检索式（只在 Table S1，未随文提供），没有每个数据库的检索日期，没有列出被排除的全文研究及排除理由（Fig. 1 只给出流程，正文没有逐条说明），没有提供偏倚风险逐研究的评级明细（Table S2 未附），没有给出证据确定性评级（GRADE）。最要紧的是"结果综合"部分：PRISMA 要求说明效应量的选择依据，而本文对连续变量一律标为 HR，对二分类变量也标为 HR，从未出现 MD、SMD 或 RR。声明的规范与执行的内容之间有明显落差。

### 资助一栏是空模板

文末 `## Funding` 全文为"This study was funded by the Project (Project No. )."括号里没有项目名称，编号也是空的。这不是排版抽取造成的——句子的语法结构完整，只是两个占位符没有被填入。同一处上方是 Data availability 与 Ethics Statement，下方是 CRediT 作者贡献，格式齐整，唯独资助信息空缺。对读者而言，这既影响对利益关系的判断，也提示投稿前的通读没有覆盖全文；类似未被填写的痕迹还有 `## Objectives` 中把所有结局并列时出现的"carboxyhaemoglobin percent (COHB%)"与"Pondus Hydrogenii (PH)"——后者为"potential of hydrogen"的生造拉丁化写法，且 pH 不应大写。

### 全文没有一处文内引用

正文从 Introduction 到 Discussion 出现了大量具体研究叙述，例如"A Korean study, utilizing the National Health database, associated COP with an elevated risk of ischemic cardiomyopathy over a 6-year follow-up period"、"In a Taiwanese cohort study, CO poisoning was linked to an increased risk of subsequent arrhythmias and coronary heart disease through 6 years of follow-up"、"A Chinese national study revealed that for every 1 mg/m3 rise in average daily and previous day CO concentration, there was a 1.12 % increase in cardiovascular disease mortality"，以及讨论中"In the United States, approximately 50,000 COP cases"、"In Japan, COP accounts for 2000–5000 deaths yearly"。这些数字与结论都需要归属到具体文献，而全文没有任何编号、作者-年份或方括号标记。文末参考文献 34 条只有题名，没有作者、期刊、年份与卷页。系统综述的核心方法之一是让读者能追溯每条证据，引用系统的缺失使这一点无法做到。

### 数字与字母层面的错误密集出现在结果段

结果段存在多处影响数值读取的错误："Pooled analysis showed A higher incidence of MACE ... (HR:2.02; 95 % CI: 1.892.16; p < 0.00001)"中的"1.892.16"缺了连接号，读者无法判断是 1.89 至 2.16 还是 1.892 与 0.16；"No significant difference was foud"（found）；"Data on heart failure were collected from two aticles"（articles）；"differed siginicantly"（significantly）；"due to disruoted oxidative gradient"（disrupted）；"COHb% serveing as a pivotal diagnostic marker"（serving）。这类错误单独看是校对问题，但它们集中出现在承载关键数值的段落，与第一遍指出的 QTc 区间不含点估计、pH 区间上下限颠倒、韩国亚组 P=0.17 三处算术矛盾叠加，会让读者对全部数字的可靠性产生合理怀疑。

### Table 1 与 Table 2 的列结构不能自解释

Table 1 的表头为"Authors Study period Country Study design Patients (n) Population Quality score CO/Control"，但正文抽取后所有单元格连成一行，读者需要自行切分；"Population"一列在各研究中写的是纳入与排除条件（如"No arrhythmia, coronary heart disease, heart failure. Age, gender information was complete."），而不是人群特征，列名与内容不符。Table 2 的表头为"Outcomes Studies No. of patients HR or OR 95 % CI p-value Heterogeneity CO/Control Chi2 df p-value I2 (%)"，把"CO/Control"塞在"No. of patients"与"HR or OR"之间，导致每个单元格的归属不清；表注只有一行"*Statistically significant; T2DM, diabetes mellitus type 2."，没有说明 HR 与 OR 分别在哪些行使用、合并模型是固定效应还是随机效应、异质性检验用的是 Q 还是 I²。两张核心表都达不到自明标准。

### 图注只写图题，不写模型与样本

Fig. 1 的图注只有"Flowchart of the systematic search and selection process."，没有在正文外重复各阶段的人数（正文虽给了 1,555 篇与 1,250 篇，但被排除的 1,242 篇没有按原因分类）。Fig. 2 至 Fig. 12 的图注一律只有一句图题，例如"Forest plots of MACE."、"Funnel plots of MACE."、"Sensitivity analysis of MACE."，没有说明合并模型、效应量类型、异质性统计量或各组事件数。Fig. 6 的图注写"Forest plots of Blood gas index: (A) COHb% (B) PH."，而正文已把 pH 写成 PH。对系统综述而言，森林图是主要结果的载体，图注不交代模型与效应量，读者只能靠正文的转述，而正文的转述本身存在前述矛盾。

### 结局定义与缩写首次出现处未定义

摘要的 Outcomes 一句写"The outcomes included arrhythmia, coronary heart disease, heart failure, myocardial infarction, major adverse cardiovascular events (MACE), carboxyhaemoglobin percent (COHB%), Pondus Hydrogenii (PH) electrocardiography (ECG) parameters."奇怪的是，列出的九个结局中，正文真正做了合并的只有 MACE、冠心病、心衰、COHb%、pH 与四个心电图参数，心肌梗死与心律失常从未单独分析；这一点在方法与结果之间没有交代。MACE 的缩写虽在摘要中展开，但正文从未给出其组成部分（心血管死亡、心梗、卒中、血运重建等），而 MACE 恰恰是本文唯一显著的主要结局。一个核心结局在全文没有操作性定义，是报告规范上的实质性缺陷。

### 数据可得性与作者贡献的表述

`## Data availability Statement` 全文为"Data included in article/supp. material/referenced in article."这句话没有说明数据以何种形式提供、Supplementary 文件包含什么、是否可向作者索取原始提取表。对 meta 分析而言，最有共享价值的是逐研究的数据提取表（各研究的暴露定义、随访、事件数、调整变量），本文没有提供。`## CRediT authorship contribution statement` 列出 11 位作者，其中 Wenxia Du 与 Zhesen Tian 的贡献描述完全相同（"Writing – review & editing, Writing – original draft, Methodology, Data curation, Conceptualization"），没有标注共同第一作者；元数据中的第一作者为吕宝谱（Baopu Lv），在贡献声明中位列第三，其贡献为"Writing – original draft, Supervision, Software, Formal analysis"。作者顺序与贡献描述的对应关系需要澄清。

### 讨论中的自我评价段落不符合学术写作惯例

Discussion 末段写"This paper offers several merits. Firstly, it pioneers as the inaugural meta-analysis exploring the relationship between COP and cardiovascular diseases, a notably innovative subject. Secondly, it meticulously examines numerous research aspects across multiple subgroups ... Thirdly, the inclusion of a sizable sample enhances the reliability of the conclusions drawn."三段自我评价（首创、细致、样本量大）没有对应任何可核对的指标，且与同文摘要的"updated overview"以及讨论中对"only two studies"的承认相冲突。学术论文通常以局限性段落平衡优势陈述，而本文的局限性只有三条（回顾性、地区集中、基线不平衡），未涉及第一遍与第二遍指出的样本量加总不一致、连续变量误用 HR、发表偏倚检验违规、亚组差异未检验等更实质的问题。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，故无页码与期刊页眉页脚，无法据版式判断是出版方定稿还是接收稿。正文未交代同行评审类型，也未提及评审报告是否随文发布，评审方式无法核实。全文未见预印本、勘误、更正或版本更新说明；资助一栏的空白占位与"1.892.16"这类数值残缺，究竟源自原稿还是 HTML 抽取，仅凭文本无法判定，需比对出版方 PDF 与任何已发布的更正。

DeepSeek
