# 新辅助靶向治疗后未达病理完全缓解患者的 HER2 状态变化与生存结局（*Medicine*，2023）
证据基础：全文（*Medicine*，2023；DOI: 10.1097/MD.0000000000033086，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要没有结构标题，也没有关键词

文章开头是一整段无小标题的文字，从"Breast cancer has become the most common malignant tumor..."一路写到"these findings may provide a reference for clinical decision-making"，中间没有 Objective、Methods、Results、Conclusion 的分段。读者要读完五六百字才能找到研究设计（"We retrospectively analyzed 499 patients..."）。

对 *Medicine* 这类要求结构化摘要的期刊，这一段的格式是不合格的；更实际的影响是，检索者与二次文献作者难以从中抽取样本量、终点与结论。文末也没有关键词。

### 事件数与百分比在四个位置互不相容

`Results` 写 pCR 组"4 (0.40%) had recurrence or metastasis，and 2 (0.40%) died"；非 pCR 组"19 patients (2.61%) had recurrence or metastasis，and 6 patients (1.20%) died"。以 255 与 244 为分母，4 例应为 1.57%、2 例应为 0.78%、19 例应为 7.79%、6 例应为 2.46%。

文中给出的 0.40%、2.61%、1.20% 与任何一组分母都对不上（0.40% 接近 2/499，2.61% 接近 13/499）。而紧随其后的 DFS 数字（98.43%=251/255、92.21%=225/244）与 4 例、19 例完全吻合，说明事件计数是可信的、百分比是错的。同一段话里，计数与百分比用了两套算法。

### 伦理句里插进了图表引用

`Ethics` 段写"This study was approved by the Ethics Committee of our hospital (Ethics number: 2020048) (Fig. 1 and Table 1)"。括号里的"Fig. 1 and Table 1"属于图表的首次引用标记，被误插在伦理批准号的后面。

这类错位在排版上无害，但它提示作者在拼装稿件时没有通读：一句讲伦理批准的话里突然指向流程图与基线表，读者会短暂地以为伦理批号与流程图有关。同样的错位在方法段还有若干处，例如分期标准一句"According to the 2017 AJCC clinical staging criteria."是独立成句的残句，没有主语与谓语。

### 表格脚注与统计符号不统一

Table 3 中 HR 阳性那一行标了星号（39.880*），而表下的脚注只解释"a"（"Fisher exact probability test"），没有解释星号。Table 1 的 HER2 状态行给出 P=.087，但同一张表的临床分期行给出 χ²=4.912、P=.555，两行的统计量呈现格式不同（一行给 χ²，一行不给）。

生存曲线的图注写"Log-Rank test, χ2=8.536"，而表 3 的对比又写"χ2 = 4.188, P=.041"，两种写法（χ2 与 χ²）在全文中交替出现，上标也时有时无。

### 报告规范、数据可得性与作者贡献

文章没有声明遵循任何报告规范（如 STROBE），也没有流程图说明 499 例的筛选过程——纳入标准写"patients who completed 6–8 cycles"，但没有给出初始筛查人数与排除人数。`Data availability` 写"the datasets used and/or analyzed during the current study are available from the corresponding author on reasonable request"，对一项 499 例、含 32 例关键亚组的回顾性研究，这一表述无法支撑复算。

`Author contributions` 逐人列出了角色（"Conceptualization: XX""Data curation: XX"），这是加分项；`Funding` 给出了省级项目编号，`Conflicts of interest` 声明无。补充材料是否存在，文中未提。

### 免疫组化结果的报告方式不可复现

`Results` 对 HER2 与激素受体状态只给阳性/阴性的例数与百分比，没有给 IHC 的分级分布（HER2 0、1+、2+、3+ 各多少，ER/PR 的百分比与强度）。

对"HER2 由阳性转为阴性"这一核心变量，0 与 1+ 的分界是定义的关键；而 ER/PR 的阳性百分比阈值（1% 还是 10%）会直接改变"HR 阳性/阴性"的分组，进而改变 Table 1 与 Table 3 的所有分层。文中没有给阈值，也没有给各分级的例数。

### 表格之间的事件数需要交叉核对

Table 3 的 DFS 与 OS 比较给出 χ² 与 P 值，但没有给出各组的风险人数（number at risk）与事件数；KM 图（Figure 2、Figure 3）的横轴时间点与风险人数表是否附在图上，正文没有说明。

在没有风险人数的情况下，读者无法判断曲线末端的估计是否稳定。对一篇以生存为核心结果的论文，风险人数表是标准配置，缺了它，曲线的后段就无法被评估。

### 方法段的时序描述不完整

`Methods` 写患者接受"6–8 cycles"新辅助治疗，但没有说明手术与靶向治疗之间的间隔、术后开始辅助治疗的时间、以及随访的门诊频率。对一项以 DFS 为终点的研究，这些时间节点决定了事件能否被及时捕获。

同一段写"All patients continued targeted therapy for 1 year after surgery"，但没有说明这一年内是否做过剂量调整、是否因心脏毒性中断。曲妥珠单抗与帕妥珠单抗的心脏毒性会导致治疗中断，而中断与 DFS 的关系在本文中没有被考虑。

### 无法核实（需补充材料）

499 例的筛查与排除流程；pCR 判定所用标准（ypT0/Tis 与 RCB 0 各占多少）；HER2 复检细节；非 pCR 患者的术后治疗方案；STROBE 清单；随访截止日期；各亚组的完整事件数；补充材料与个体数据——正文与可见材料均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 `peer_reviewed` 记录；所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为定稿还是接收稿。正文未交代期刊采用何种同行评审模式，也没有致谢审稿人的段落。

`Medicine` 在 2023 年前后经历过出版流程与编辑政策的调整，这份 HTML 中没有留下任何与评审过程相关的记录（无审稿日期、无审稿人致谢、无评审报告附件）。文本中未见预印本编号、勘误或更正说明；若文章在出版后更正过百分比或摘要格式，在这份 HTML 中无法体现，只能记为无法核实。

DeepSeek
