# 全基因组测序在中国家族性肌萎缩侧索硬化患者中鉴定出 KIF5A N 端结构域新突变（*Genes*，2024）
证据基础：全文（*Genes*，2024；DOI: 10.3390/genes15060680）

## 第三遍：写作、报告规范与可复现性

### 数据可得性声明显然与事实相反

Data Availability Statement 写"No new data were created or analyzed in this study. Data sharing is not applicable to this article."。本文对 34 例先证者做了全基因组测序，测序数据是新产生的；文中还引用了 Supplementary Table S1（每样本的平均深度、覆盖率、比对率）与 Supplementary Table S2（114 个 ALS 基因清单），并报告了具体变异（c.86A>G，坐标 12:57550357，GRCh37）。这样一份研究既没有把 WGS 数据存入 GSA/SRA/ENA，也没有把变异提交至 ClinVar 或 LOVD，更没有给出可复现的过滤脚本。"no new data"这句话在同一篇文章里自相矛盾，且会让后续研究者无法核对该变异的原始证据。

### 术语错误出现在两处关键定义句

引言与讨论各有一句"KIF5A is a member of the dynamin proteins family"。KIF5A 属于驱动蛋白（kinesin）超家族，同一段后文也写"can bind to kinesin light chains"，术语与内容自相矛盾。对一篇以 KIF5A 为主题的遗传学论文，这句话出现在定义蛋白结构的第一段，会直接影响读者对作者专业判断的信任。此外，"missesnse_variant"（Methods 2.4 的 consequence 类型列表）是明显拼写错误，而该列表正是变异过滤的核心规则。

### 表格里有三处数字与标注需要修正

Table 1 的性别一行写作"MaleFemale 80 (63%) 47 (27%)"：80 + 47 = 127，与总人数相符，但 63% + 27% = 90%，47/127 应为 37.0%。同表的表头把先证者标为"Patient Carrying KIF5A p.K29R Variant and CNV"，脚注也定义了 CNV，正文却从未描述这名患者携带何种拷贝数变异（见第一遍）。Table 2 列出 ExAC (EAS) 与 gnomAD v3 两列，均为"—"，而正文引用的频率来自 gnomAD v4.0.0（2 名东亚人，0.00005038）——表与正文引用的数据库版本不一致，读者无法在同一处核对。Table 3 中 MutationTaster 记为"NA"，也未说明是未运行还是无输出。

### 报告规范：家系研究该有的要素缺了一半

按遗传学病例—家系研究的通行要求，至少应给出：家系图（有，Figure 2）、每个被检测成员的基因型与采样状态（无）、先证者的完整诊断依据（部分）、变异命名所依据的转录本编号（无，只写 c.86A>G）、ACMG 各条证据的逐项打分（无，只在讨论给结论 VUS）、以及家系成员的随访年限（无）。Figure 2 的图注只解释了圆、方、斜线、箭头的含义，没有标注谁做了基因检测、谁携带变异、谁的表型如何，这张图目前只能读结构，不能读数据。

### 临床数据的呈现方式不利于核对

先证者的肌力分级写得很细（Ⅲ+、Ⅱ、Ⅲ、Ⅴ、Ⅴ−），但 ALSFRS 只给了诊断时的总分 31，没有给随访过程中的变化序列；文中提到"18 months of post-onset monitoring"期间 ALSFRS 与体重"no significant changes"，却没有给出这两个时间点的具体数值。生存时间 68 个月与 Table 1 中本队列中位生存 54 个月、正文引用的中国患者中位生存 33 个月并列使用，三个参照系混在一段里，读者无法判断比较对象是谁。

### 伦理与知情同意的覆盖年限需要说明

伦理批号为"IRB00006761-L2010055"，Methods 写"approved by the Ethics Committee of Peking University Third Hospital (No. IRB00006761-L2010055)"，批准年份从编号看为 2010 年；而队列纳入时间为 2003–2018 年。2003–2010 年间入组的受试者，其知情同意与伦理批准是如何覆盖的，文中没有说明。手签知情同意写得很明确（"Hand-signed informed consent was obtained from each participant"），这一点合规；缺的是时间跨度上的衔接说明。

### 补充材料的引用方式不规范

正文对补充材料的引用只有两处（Supplementary Table S1、S2），Supplementary Materials 一节写"The following supporting information can be downloaded at ."，URL 为空（属抽取形态问题，但也说明该栏没有列出文件名与内容说明）。对一篇核心过滤流程放在补充表里的论文，缺少清单会让读者不知道有哪些文件、每个文件对应哪一步分析。

## 版本与同行评审状态

本文本取自 PMC 全文 HTML，对应 *Genes*（MDPI）的在线版本（DOI: 10.3390/genes15060680）。文本保留了 MDPI 的标准栏目：Supplementary Materials、Author Contributions、Institutional Review Board Statement、Informed Consent Statement、Data Availability Statement、Conflicts of Interest 与 Disclaimer/Publisher's Note。文本中没有审稿人姓名、评审轮次或评审报告链接，该刊是否随文公开评审记录无法从文本判断，同行评审状态无法核实；是否为预印本、有无更正或撤稿，文本中亦无记录，无法核实。文章未标注出版年份与卷期（DOI 前缀 genes15060680 提示 2024 年第 15 卷第 6 期），年份以 DOI 为准，具体卷期页码无法核实。期刊分区与影响因子不在文本内，无法核实。

DeepSeek
