# ICU护理人员睡眠质量与精神症状的网络分析（*Journal of Nursing Management*，2026）
证据基础：全文（*Journal of Nursing Management*，2026；DOI: 10.1155/jonm/8812047，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 声明了 STROBE，却没有流程图与缺失数据说明

`Methods` 一处写本研究"reported in accordance with the Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement"。STROBE 的第四项与第十二项分别要求给出参与者流程图与缺失数据处理，本文两者都没有：没有受邀人数、没有排除人数、没有无效问卷的数量与判定标准，也没有说明 SCL-90 或 PSQI 存在条目缺失时如何处理（剔除整份、按均值填补还是按量表规则）。

5560 这个数字在文中只出现一次，就是最终样本量；它前面没有分母。一份声明遵循 STROBE 的稿件，读者本应能从流程图上读出"接触—受邀—应答—有效"四级人数，本文把这条链整段省略了。

### 网络图与表格之间没有索引

文中描述网络结构的段落（"the strongest edge in the network was between..."之类）与 Figure 1、Figure 2 的对应关系，依赖图内的节点标签（PSQI1–PSQI7、SCL1–SCL10、Age、Gender、Shift）。正文从未给出一张节点对照表，读者要自己把 PSQI1 还原为"主观睡眠质量"、把 SCL5 还原为"焦虑"、把 SCL10 还原为"睡眠与进食问题"。

Table 2 给出中心性指标，但表头只写"Strength""Closeness""Betweenness""Expected Influence"，没有说明这些指标是原始值还是标准化值（z 分数），也没有给出排序的置信区间。网络研究里中心性排序的不确定性通常以 bootstrap 的 CS-coefficient 与差值检验表达，本文只在正文给了一个 0.75，表格里没有任何区间。

### 数字格式与缩写的不一致

全文在"PSQI"与"Pittsburgh Sleep Quality Index"之间反复切换，SCL-90 的十个因子在表中以"SCL1–SCL10"表示，正文却时而写"anxiety"、时而写"SCL5"。伦理批准号在文中写作"20,190,436"（带千位分隔符），这显然是排版时把一串数字按数值格式处理的结果，正确写法应为连续的编号；同一处还缺少批准机构的全称。

样本量段落写"210 parameters"（20 个节点的一阶偏相关数），随后写"3–5 participants per parameter"，得到 630–1050；这一换算本身清楚，但文中把 5560 描述为"exceeded the required sample size"时没有给出上限的 5 倍这一事实——5560 约为上限的 5.3 倍，这个倍数本应作为"远高于所需"的具体依据写出来。

### 伦理、知情同意与数据可得性

`Ethics` 段写研究经某医院伦理委员会批准（批准号见上），并写参与者"were assured of anonymity and confidentiality"。全文没有说明是否取得书面或电子知情同意、是否在问卷首页设置同意选项、是否允许中途退出并删除数据。对一项涉及精神症状筛查的问卷调查，"保证匿名"与"取得同意"是两件事，前者不能替代后者。

`Data Availability` 写数据"available from the corresponding author upon reasonable request"。网络分析的可复现性高度依赖两样东西：相关矩阵（或原始数据）与分析代码（R 的 qgraph/bootnet 脚本）。只写"应要求提供"，等于把复现的门槛留给了作者的好意。

### 讨论的结构：发现、机制、意义三段之间缺少连接

讨论开头复述结果，随后讲 HPA 轴与瘦素/胃饥饿素，再讲"方法学严谨性是差异点"，最后讲临床意义。这些部分之间没有过渡句说明"这条机制与本队列的哪个具体边对应"。例如讨论写"SCL5 (anxiety) served as the primary bridge symptom"，紧接着转入神经内分泌机制，读者无法判断作者是说"焦虑通过皮质醇影响睡眠"还是"睡眠不足通过皮质醇引起焦虑"——这两个方向在横断面数据里都无法区分，而讨论的措辞让人以为已经确定。

### 无法核实（需补充材料）

STROBE 清单是否随投稿提交；伦理批号的正确写法与批准机构；知情同意的方式；问卷平台与作答时长；网络图的节点对照表；中心性指标的标准化方式与置信区间；CS-coefficient 在紧密度与中介度上的取值；数据与分析代码——正文与可见材料均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 `peer_reviewed` 记录；所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为定稿还是接收稿。正文未交代期刊采用何种同行评审模式，也没有致谢审稿人的段落；`Conflict of Interest` 只写作者声明无利益冲突。文本中未见预印本编号、勘误或版本更新说明。这是一篇 2026 年的文章，若出版方后续发布了更正（例如伦理批准号格式、饮酒率数据），在这份 HTML 中无法体现，只能记为无法核实。

DeepSeek
