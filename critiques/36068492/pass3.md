# 不同术前左心耳排空速度对持续性心房颤动患者左心耳封堵联合导管消融术后左心房功能的影响（*BMC Cardiovascular Disorders*，2022）
证据基础：全文（*BMC Cardiovascular Disorders*，2022；DOI: 10.1186/s12872-022-02941-x，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 正文的方向词与自己的数字相反

`Results` 写"The preoperative LAVmax in the LAAEV < 25 cm/s group was lower than in the LAAEV ≥ 25 cm/s group (91.46 ± 16.17 vs. 81.49 ± 14.28; P = 0.004)"。括号里 91.46 大于 81.49，"lower than"与数字方向相反。紧接着的一句同样如此："and the preoperative LAVmin was lower... (65.85 ± 18.17 vs. 56.02 ± 16.21; P = 0.012)"——65.85 大于 56.02。

两句话的 P 值（0.004、0.012）与数字一致地指向"低排空组更大"，只有方向词写反。这类错误在结果段最危险：读者若只读句子，会得到与表格、与摘要相反的结论。

同一段的应变值还有一处小差：正文写基线 SRs"1.15 ± 0.44"，Table 2 写"1.15 ± 0.33"。数值相同、标准差不同，需核对哪一个是最终值。

### SRa 的基线在表里是空的，正文却引用了基线值

Table 2 的 SRa 一行，基线两列写作"–"（无数据），从 1 周起才有数值（-1.05 ± 0.48 与 -1.35 ± 0.48）。这本身是合理的：持续性房颤时没有心房收缩，SRa 无从测量。

但 `Results` 写"The preoperative SRa in the two groups was -1.05 ± 0.44 and -1.35 ± 0.48, respectively"，把 Table 2 中"1 周"列的数值当成了"术前"。而 Table 3 的 SRa 行只有四个数值（0.30、0.49、0.78、0.92），比表头五个时点少一个——"1 个月减去 1 周"这一列有值，而"1 个月减基线"开始的三列才应有值。表格列与行发生了错位。

对一个以 SRa 随时间的恢复作为"心房功能改善"证据之一的研究，基线缺失与列的错位使这一指标无法被解读。

### 缩略语与符号的排版损耗

正文中代表四腔应变的符号在抽取文本里表现为"Ƹ"，全篇未给其希腊字母原形（应为 ε）与单位。SRs、SRe、SRa 三个应变率指标在第一次出现时没有给出全称与单位（s⁻¹），读者需要从上下文推断。

"Watchman"封堵器在正文中被写作"the Watchman device"，方法段提到"the PASS criteria"，但没有说明封堵器型号与随访方案（45 天、6 个月、12 个月的 TEE 或 CTA）。"LAAEV"与"LAA emptying velocity"在正文中交替出现，Table 1 的表头又写作"LAAEV (cm/s)"，单位与定义分散在不同位置。

### 伦理与知情同意的表述

`Ethics` 段写研究经某医院伦理委员会批准（编号 2020-R128），`Methods` 另写"Written informed consent was obtained from all participants"。伦理批号 2020-R128 与文中"patients who underwent the procedure between January 2017 and..."的时间关系没有交代：若数据收集始于 2017 年，而伦理批准在 2020 年，属回顾性批准，应说明。

对一项回顾性超声与病历资料的回顾，要求"所有参与者签署书面知情同意"也偏高——通常是豁免或仅对仍在随访者补签。文中没有区分。

### 数据可得性与报告规范

`Data availability` 写"All data generated or analysed during this study are included in this published article"，但本文没有补充材料，正文也没有给出个体水平数据、Table 2/Table 3 的完整原始值或统计代码。一句"数据都包含在本文中"不能替代共享。

文章没有声明遵循 STROBE，也没有流程图：163 例如何变成 82 例、每一步排除多少，只有一句"82 met the study requirements"。对一篇以"筛选后队列的功能变化"为核心的研究，这个流程图是必需的。

### 摘要的结论句加了"推断"这个限定词，正文没有

摘要写"The inferred improvement in LA structure and function in the LAAEV < 25 cm/s group was superior to that in the LAAEV ≥ 25 cm/s group"，用了"inferred（推断的）"这一限定。正文的 `Conclusion` 与讨论却没有这层限定，直接写"the improvement... was more significant"。

一个限定词只出现在摘要，说明作者知道这一结论不是直接观察到的；但读者通常以正文结论为准。两处的语气应当统一，且都应说明"改善"是相对于本组基线的相对变化，不是两组之间的绝对差异。

### 表格的列标题与内容不对齐

Table 1 的列标题写作两组，但表内各变量的括号里有时是标准差、有时是四分位距，没有一行说明；Table 2 的列标题是六个时点，SRa 一行却在基线与 1 周之间出现空缺；Table 3 的列标题是五个"变化率"列，SRa 一行只有四个值。

三张表的列结构各自不同，读者需要在表间来回对照才能确定某个数字属于哪个时点。对一篇以"六个时点的曲线"为核心的研究，表格的列对齐是最基本的要求。

### 无法核实（需补充材料）

SRa 基线缺失的原因与 Table 3 的列错位；四腔应变的符号原形、单位与测量软件；封堵器型号与随访影像方案；伦理批准与 2017 年数据收集的时间关系；知情同意的取得方式；STROBE 清单与流程图；Table 2/Table 3 的原始值——正文与可见材料均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 `peer_reviewed` 记录；所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为定稿还是接收稿。正文未交代期刊采用何种同行评审模式（*BMC Cardiovascular Disorders* 通常在文末公开评审历史，但这份 HTML 未见审稿报告与作者回复），也没有致谢审稿人的段落。

文本中未见预印本编号、勘误或版本更新说明；`Funding` 列出河北省省级项目编号，`Competing interests` 声明无。若文章在出版后更正过 Table 2 的方向词或 SRa 行，在这份 HTML 中无法体现，只能记为无法核实。

DeepSeek
