# 尿液代谢组学揭示猴痘患者类固醇激素合成通路的代谢紊乱（*iScience*，2025）
证据基础：全文（*iScience*，2025；DOI: 10.1016/j.isci.2025.112554，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 关键资源表列出的软件与统计节声明的流程不是同一套

Key resources table 的「Software and algorithms」一栏列出 Proteowizard v3.0.8789、R XCMS v3.12.0、MSConvert V3.0.8789、pheatmap V1.0.12、dendextend v1.15.2、cor v4.0.3、Wilcox.test/t.test v4.0.3、ropls V1.22.0、metaX、Analyst 1.6，显示这是一条 R 加 XCMS 加 metaX 的代谢组学流程；而「Quantification and statistical analysis」一节写的是「differential metabolomic analysis was performed using the MSstats R package ... on the Spectronaut and Skyline quantitative data」，那是蛋白质组学的 DIA 定量链。同一篇文章的两张「方法表」互相不认识，且版本号也对不上（正文 R 3.5.0，表中包为 4.0.3）。读者若按其中一处复现，必然失败。

### 表格里有一处百分比与分子分母对不上

Table 1 的并发症部分写作「lymphadenitis 1 (0.02%)」，同一行后面两列是 PLwoH「1 (4.34%)」与 PLWH「0」。按 MPXV 合计 49 例计算，1 例应为 2.04%，写成 0.02% 差了两个数量级；按 PLwoH 的 23 例计算则与 4.34% 相符。这一处的错误模式（把 2.04 写成 0.02）说明百分比是手工录入而非由程序生成。对一张承载全部人群构成信息的基线表，读片人无法判断还有没有别的手工错误，而正是因为这张表，读者才知道「49 例全部为男性、HIV 合并 26 例」。

### 组名在表格与正文之间换了一套

Table 1 使用 PLwoH（n = 23）与 PLWH（n = 26）两个缩写，正文则一律写「patients with MPXV」「HIV-negative mpox」「HIV-negative mpox patients」以及「HIV-MPXV co-infected」「MPXV+HIV」。PLwoH 与 PLWH 在正文中从未定义（按语境应分别是「无 HIV 的猴痘」与「合并 HIV 的猴痘」）。图注又使用「MPXV group」「HIV group」「HIV-MPXV group」「health group」四套称呼。同一批受试者有四套标签，读者需要反复对照才能确认 Figure 1A 的 26 例与 Table 1 的 PLWH 26 例是同一组。

### 资助信息在文本里只剩空括号

「Acknowledgments」一节原文是「This work was supported by the Introduced Innovative R&D team project of "" (); , China (); Basic Research Program of (); () and ().」。项目名称被引号括成空串，编号与依托单位全是空括号。这可能源于文本抽取时的脱敏处理（同一文本中通讯作者邮箱被替换为「[邮箱已隐去]」），但无论原因，本批判所据文本无法确认资助来源，也就无法评估资助方在设计、分析与投稿中的角色。按现行报告规范，资助与角色声明是可复现性的一部分，此项在本批判中只能列入「无法核实」。

### 灭活步骤被一句话带过，而这直接关系到代谢物是否稳定

方法节写「After collecting all samples, they were thawed and inactivated under biosafety level 3 laboratory containment conditions following the mpox Diagnosis and Treatment Guidelines (2022 Edition)」，随后「packaged and stored」。这里没有写灭活的具体方式（加热、去污剂、紫外还是过滤），也没有写灭活前后的温度与时长。类固醇与核苷类代谢物对热与反复冻融的敏感性不同，若采用加热灭活，部分代谢物可能已在检测前发生变化；而全部样本都经历「−80 °C 保存 → 解冻 → 灭活 → 再保存 → 检测」的流程，冻融次数没有被记录。对于一个以「广泛下调」为主要发现的代谢组研究，前分析阶段的处理是需要交代的。

### 数据可得性有实质进步，但仍缺分析代码与中间表

「Data and code availability」写「All metabolomic raw data used in this publication have been deposited on Mendeley Data: https://www.doi.org/10.17632/4f3txzm3j4.1」以及「No original code has been produced in this study」。给出原始数据的存放地址，在同类论文中属于较好的一档；但「没有产生原始代码」这一句与正文描述的多步处理（Compound Discoverer 参数、metaX 归一化、随机森林特征选择、ROC 计算）不相符——这些步骤必然涉及脚本或至少是软件参数设置。缺了参数与脚本，即使有原始数据，也无法重现 19,671 个特征到 198 或 206 个差异代谢物的过程。

### 伦理声明有知情同意，但没有批准号

「Ethics statement and biosafety」写「This work was approved by the Ethics Committee on Research with Humans from the Institute of Guangzhou Eighth People's Hospital, Guangzhou Medical University. All participants provided written informed consent, which was the review procedure of the ethics committee」。有委员会名称、有书面知情同意的表述，但正文没有给出批准号或批准日期；对于一项在 2023 年 6 月至 7 月突发疫情期间招募 121 名受试者的研究（23 + 32 + 26 + 40），批准号是读者核对伦理审查范围（是否覆盖尿液代谢组与基因数据）的唯一线索。此外，BSL-3 灭活操作的设施许可与操作审批也未提及。

### 摘要、Highlights 与讨论三处的强度不一致

Highlights 第二条写「5′-dihydroadenosine (MPXV) and uric acid (HIV-MPXV) are potential molecular markers」，用的是 potential；摘要写「can serve as potential molecular markers」，仍留有余地；讨论却写「ROC curve analysis suggests that 5′-dihydroadenosine could serve as a potential biomarker for mpox」，并对 urocanic acid 加了一句「ROC curve analysis revealed an AUC value of 1, suggesting that UCA could be a potential biomarker for HIV-MPXV co-infection, warranting further investigation」。AUC 为 1 在这里被当作「提示」，而不是被当作需要警惕的过拟合信号。三处措辞都对，但都把「同一批数据上选出的最佳分类器」呈现为「被发现的现象」，读者很难从中读出方法学的不确定性。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，无页码、无期刊页眉页脚，故无法从版式判断其为出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，正文亦未说明 *iScience* 采用何种评审模式（该刊公开评审历史，但文本内未见相关链接）。全文未提及预印本、勘误、更正或版本更新，是否存在早期版本无法核实。可确认的是，文本中保留了「sampleswe」「finaly」「and and」等多处拼接错误与 Table 1 的百分比错误，说明这份 HTML 未经二次校对；出版版是否已修正，同样无法核实。

DeepSeek
