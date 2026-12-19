# 以 17 个突触相关基因构成的面板作为胶质瘤生物标志物（*Frontiers in Neuroscience*，2020）
证据基础：全文（*Frontiers in Neuroscience*，2020；DOI: 10.3389/fnins.2020.00822）

## 第三遍：写作、报告规范与可复现

### 术语在三个层次间滑动

"enrichment score (ES)"是 ssGSEA 的输出，"synapse score"是它被赋予的新名字，"stemness"则是一个从未被测量的构念。三者在摘要、结果、讨论中交替出现，读者很难分清哪一个是操作性定义。方法节写得很清楚（"We defined the ES as synapse score"），但摘要没有跟上这一限定。

### 生存分析的报告要素残缺

KM 图（Fig 2）只给两条曲线与 log-rank 的星号，没有 risk table、没有中位生存期、没有随访时间分布，也没有各组事件数。Table 1 给了 HR 与区间，却缺事件数这一列——而 HR 的可信度直接取决于事件数。对一篇以生存为核心卖点的论文，这是最基础的报告缺口。

### 阴性结果与敏感性分析

作者坦白"top 10 词条的选择可能过于任意"，并做了加入三个词条的敏感性分析（得 20 基因集）；也讨论了 17 个方向相反的词条、4 个两批都不显著的词条。这些自我检查值得肯定，且是全文最可信的部分。不足在于：敏感性分析只在训练集上比较，没有用同一套外部数据看 20 基因集与 17 基因集的差异是否同等稳定。

### 报告规范

这是预后标志物研究，最贴近 TRIPOD。逐条对照，缺：缺失数据与预处理的完整描述（只写用 sva 去批次）、候选预测因子的来源清单、模型建立与验证的明确分界、校准（calibration）评估、乐观度校正、以及样本量／事件数的考量。全文没有声明遵循任何报告规范，也没有提供清单。

### 数据与代码可得性

Data Availability 只列了四个数据库首页。可取的是：17 基因清单在 Supplementary Table S1，Supplementary File S1–S4 分别承载词条 HR、基因 HR、基因集大小扫描与置换结果，这种把中间产物一并交出的做法在同类文章中不多见。缺的是三样：每个样本的 synapse score 数值表、分析脚本（R 与 Python 版本都给了，但无代码）、combined FDR 的具体计算实现。没有这三样，Table 1 与 Fig 1D 无法复算。

### 伦理声明缺席

分析对象是公开的去标识数据，通常只需一句"数据来自已获伦理批准并取得知情同意的原始研究"，或写明本分析豁免审查。全文没有任何伦理表述，也没有说明 TCGA 与 CGGA 的注释版本。利益冲突声明为"无"，资助信息列了三项国家自然科学基金编号，这两项是完整的。

### 引文断裂与作者贡献模板化

Methods 有一句 "WHO grade, IDH mutation status, and 1p/19q codeletion status were obtained from the study by."——句末没有文献，而 IDH 与 1p/19q 注释恰是 Table 1 全部校正分析的基础。作者贡献写 "XJ performed the analysis and conducted the experiments"，但全文没有实验，属模板化表述，也让"谁做了哪一部分"无法核对。

### ## 版本与同行评审状态

本文本取自 PMC 全文 HTML，对应期刊正式发表版本。文本内没有审稿意见、修回记录或编辑决定，因此审稿轮次、审稿人身份、是否先以预印本发布、发表后有无更正或撤稿，均无法核实。期刊分区与影响因子无法核实。补充材料的实际内容（Table S1、S2 与 File S1–S4）不在本文本内，只能依据正文的引述判断，其具体数值同样无法核实。

### 一处值得肯定的写法

讨论倒数第二段主动承认"heuristic algorithms do not always get the best results. There could be a gene set and a machine learning method with better prognostic ability"。这种自陈局限的写法在这类生信文章中并不常见，应当记在账上；问题只是它停在"承认"，没有转化为对结论强度的下调。

DeepSeek
