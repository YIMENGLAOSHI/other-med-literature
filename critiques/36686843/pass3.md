# 乳房切除术后自体乳房重建的生存结局：一项配对病例对照研究（*Frontiers in Oncology*，2022）
证据基础：全文（*Frontiers in Oncology*，2022；DOI: 10.3389/fonc.2022.943371，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要里"11038 例被匹配"与"各 5519 例"是同一件事的两种说法

摘要写"Of 27893 eligible patients, 11038 patients were matched..."，紧接着写"5519 (50%) patients received ABR and 5519 (50%) did not"。两个数字一致（5,519×2=11,038），但第一句把 11,038 说成"被匹配的人数"，读者会以为有 22,076 人参与匹配、11,038 人被留下。

更清楚的说法是"27,893 例中，经 1:1 倾向评分匹配得到 5,519 对、共 11,038 例"。同句的"50%"也没有信息量——1:1 匹配后两组必然各占一半。

### Table 2 的表头重复，正文有空白括号

Table 2 的表头把两组标签写了两遍："The entire cohort before PSM M (N=21981) ABR (N=5912) M (N=21981) ABR (N=5912)"。同一张表里四列标签、两个组名、两个样本量，读者不知道该读哪一组；随后"After PSM"又给出"M (N=5519) ABR (N=5519)"。表头重复使这张表在视觉上无法解析。

正文另有几处拼装痕迹：`Methods` 写"nearly 30% of the US population ()"——括号里是空的，本应是一个引用或数字；`Discussion` 写"Pre-matching results showed a that patients submitted do reconstruction as they are younger..."——"a that"与"submitted do"都是拼装错误；摘要与结果中多处把 ABR 写成"ARB"（ARB 是血管紧张素受体阻滞剂）。

### 结论句与讨论的因果层次不一致

`Discussion` 用了较大篇幅讨论"为什么重建组生存更好"，提出包括"更密切的随访""更早发现复发""心理获益"在内的几种解释，并明确写"this study is a retrospective analysis and cannot establish causality"。

但 `Conclusion` 写"our study provides strong evidence"，摘要写"ABR was associated with better OS"，标题写"matched case-control study"（实际是队列内的匹配分析，不是病例对照）。三处的证据强度从"不能确立因果"一路升到"strong evidence"，读者读到的版本取决于先读哪一段。

### 伦理与数据可得性的表述前后矛盾

`Ethics` 段写本研究"was exempted by the ethics committee of the Forth Hospital of Hebei Medical University"——"Forth"应为"Fourth"，且 SEER 数据的使用通常由美国国立癌症研究所的伦理审查体系覆盖，本地伦理委员会的"豁免"与数据来源之间的关系没有说明。

`Data availability` 写"The datasets used and/or analyzed during the current study can be found in online repositories. The names of the repository/repositories and accession number(s) can be found in the article/Supplementary Material."——但全文没有出现任何仓库名称或登录号，也没有补充材料的清单。这句话承诺了一个读者找不到的东西。

### 报告规范与缺失的流程图

文章没有声明遵循 STROBE，也没有流程图：从 SEER 中按纳入与排除条件筛出 27,893 例的过程，只以一句"Of 27893 eligible patients"呈现，中间每一步剩余多少例没有交代。

对一篇以"大样本匹配"为核心卖点的研究，流程图不仅是为了合规，更是让读者判断匹配前的两组是否可比。缺少它，"5,519 对"这个数字的来源就只能是作者的一句话。

### 摘要的"50%"与标题的"case-control"都名不副实

标题写"a matched case-control study"，本文实际是在一个队列内按暴露（是否重建）分组、再做倾向评分匹配的分析，属于匹配队列研究，不是病例对照（后者按结局抽样）。

摘要写"5519 (50%) patients received ABR and 5519 (50%) did not"，1:1 匹配后两组必然各占一半，这个"50%"不携带信息，却占了两个位置。摘要真正需要给出的是：匹配前两组的人数与比例（21,981 与 5,912），以及匹配丢弃了多少例。

### 讨论的段落之间缺少"本研究发现了什么"的过渡

讨论从复述 OS 与 CSS 的 HR 开始，随后转到"为什么"，再依次讲重建的心理与社会获益、局限与结论。这些部分之间没有一句"本研究的主要发现是……，其含义是……"的过渡句。

其结果是，读者需要自己从开头的数字跳到后面的解释，而中间那层"我们的数据能支持到哪一步"从未被明说。对一篇结论写"strong evidence"的论文，这一层恰恰最需要写出来。

### 无法核实（需补充材料）

SEER 字段与编码规则；年龄上限 60 岁的依据；匹配算法与卡钳值；匹配前后的 SMD；随访截止日期与中位随访；5 年与 8 年生存率的计算方式；重建类型分布；STROBE 清单与流程图；仓库名称与登录号；补充材料是否存在——正文与可见材料均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 `peer_reviewed` 记录；所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为定稿还是接收稿。正文未交代期刊采用何种同行评审模式（*Frontiers* 系列通常标注评审类型并公开审稿人姓名，但这份 HTML 未见相关字段），也没有致谢审稿人的段落。

文本中未见预印本编号、勘误或版本更新说明；`Funding` 列出河北省"100 Foreign Experts Plan"（编号 2022001）与另一项省级项目，`Conflict of interest` 声明无。若文章在出版后更正过 Table 2 的表头或数据可得性声明，在这份 HTML 中无法体现，只能记为无法核实。

DeepSeek
