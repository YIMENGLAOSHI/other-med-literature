# 小檗碱经整体调节 lncRNA 与 mRNA 表达谱改善高血压小鼠血管功能（*PLoS ONE*，2021）
证据基础：全文（*PLoS ONE*，2021；DOI: 10.1371/journal.pone.0247621）

## 第三遍：写作、报告规范与可复现性

### 摘要与结果给了两套差异基因计数

摘要写 "578 lncRNAs and 554 mRNAs were up-regulated, while 320 lncRNAs and 377 mRNAs were down-regulated in the aortae by Ang Ⅱ"，而 Results 第一段写 "2298 differentially expressed (DE) lncRNAs (including 1211 up-regulated and 1087 down-regulated) and 2186 DE-mRNAs (including 1312 up-regulated and 874 down-regulated)"。两组数字互不相等，也不是简单的四舍五入关系。摘要口径比结果小得多，可能是"被小檗碱完全逆转"的子集，也可能源自更早一版分析；文中没有任何一句解释这层对应。审稿人 #2 的评审意见里也原样复述了 578/554 这组数字，说明该口径至少在评审阶段就已存在。读者如果只看摘要引用"578 个 lncRNA"，得到的将是与正文不同的结论。

### FDR 门槛写成 1，等于没有门槛

Methods 的共表达网络一段："Pearson correlation coefficients not less than 0.9, p-value ≤ 0.05, and FDR ≤ 1 were selected"。FDR 的取值上限本就是 1，这一条件对任何基因对都成立。同段的另一处 "According to the size of the enrichment factor, the top 10 terms or pathways were extracted" 也未说明 enrichment factor 如何计算。这类表述在方法学上不构成可执行的筛选规则，第三方照此复现会得到不同网络；而全文的功能推断（"可能通过靶向关键 mRNA"）恰恰建立在这个网络上。

### 图注与统计报告的完整性

图注写得比较齐：Fig. 1 给出每组的 n（5、4、4）、误差棒为标准误、星号对应 Veh 与 Ang Ⅱ 两个参照；Fig. 4 给出 n = 5 与两套参照符号。缺的是精确 P 值与效应量，也没有说明"每组 4–5 只"是设计值还是可用值。Fig. 2 的火山图与 Fig. 3 的热图未标注差异基因的筛选阈值方向（倍数变化与 p 值），读者无法从图上判断点云边界。全文未报告统计软件之外的分析软件版本（除 GeneSpring GX 12.1 与 Cytoscape）。

### 数据可得性做得不错，但只到矩阵层面

Microarray 数据已存入 GEO，登录号为 GSE159725，文中给了完整链接；引物序列放在 S1、S2 Table，差异基因清单在 S3、S4 Table，补充方法在 S1 File。这在同类文章中属于合格水平。缺的是：原始 CEL 文件是否一并上传（从正文无法确认）、芯片的批次与扫描参数、qPCR 的熔解曲线与扩增效率、以及血管功能实验的原始张力曲线。若要复算"578/554"与"1211/1312"的差异，没有分析脚本几乎无法完成。

### 伦理、资助与利益冲突

动物实验写明经北京大学医学部实验动物伦理委员会批准，批号 LA2020122，并声明遵循 NIH 第八版指南；这一条可核。文中未见资助与利益冲突声明段落（文本内检索不到基金编号或 competing interests 一节），PLoS ONE 要求的两项披露在本篇文本中缺失，只能列为无法核实。作者单位与通讯信息在文本中亦不完整。

### 评审过程是公开的，这一点应写进引用说明

本篇的 PMC 文本附有完整的评审历史：Academic Editor 为 Yu Huang，两位审稿人同意公开身份（Wai San Cheang、Chenglin Zhang），共一轮修改。审稿人 #1 提了三条，全部围绕动物给药细节（Ang Ⅱ 剂量、试剂来源与溶媒、给药途径）与"请在讨论中写明局限"；审稿人 #2 提了两条：五个 lncRNA 与血压调控是否已有文献支持、它们是否主要表达于内皮细胞。作者的回应是补做原代内皮/平滑肌 qPCR（即 S7 Fig）并加写 Limitations。换言之，这一轮评审没有触及芯片的样本量、差异基因筛选的 FDR 与共表达网络的门槛——这也是本文方法学薄弱处得以保留的原因。评审记录公开本身值得肯定，读者可据此判断"已通过同行评审"的分量。

## 版本与同行评审状态

本文本来自 PMC 全文 HTML，对应 *PLoS ONE* 的发表版（DOI: 10.1371/journal.pone.0247621），含正文、图注、补充材料清单、评审历史（Decision Letter 0 与作者回复）以及录用信。评审轮次可核实为一轮（Decision Letter 0 → 回复 → 录用），审稿人身份因作者选择公开而可核实；至于 Academic Editor 的姓名与编辑部内部流程细节，文本只给出签名，其职责范围无法进一步核实。是否曾以预印本发布、发表后有无更正或撤稿，不在文本内，无法核实。

DeepSeek
