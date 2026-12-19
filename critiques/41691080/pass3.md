# Kinic 指数：面向肝细胞癌的 AI 预测模型与多靶点药物发现框架（*npj Precision Oncology*，2026）
证据基础：全文（*npj Precision Oncology*，2026；DOI: 10.1038/s41698-026-01324-1）

## 第三遍：写作、报告规范与可复现性

### 图注块与正文交错，读者分不清层次

Results 的每个小节都以一段图注开头（"Landscape of Kinic-DEGs in HCC patients. A DEGs in … B The expression of …"），紧接着才是叙述。这种排版在 HTML 里尤其难读：一段是图的说明，一段是作者的解释，两者交替出现，读者必须先判断这一行属于哪一层。作为对照，Discussion 写得连贯得多，说明问题出在结构而非写作能力。

### 两套分层概念混用

"high-Kinic subgroup"（共识聚类得到的 C1）与 "high-KinicI"（连续评分二分后的高风险组）是两个不同的分层，文中多处并列出现且都简称"high-risk"。摘要说 "classify HCC patients into two distinct Kinic subgroups"，结果先说聚类、后说评分，读者容易把它们当成同一件事。实际上 C1/C2 与 KinicI 高/低是两套划分，二者的重合度从未报告。

### 标识符与数字格式不统一

Methods 写 "OPE00321"，其余各处写 "OPE000321"；化合物数写成 "2,49,445" 与 "2,39,122"，为印度式千分位，与全文其余数字的写法不一致；"ADMET-AI database" 与后文的 "ADMET-AI"（模型）指代不一。这些都不影响结论，但在一个以计算流程为核心的方法学论文里，标识符不一致会直接妨碍复现。

### 报告规范：TRIPOD 的条目大面积缺席

这是预后模型研究，最贴近 TRIPOD。逐条对照，缺：缺失数据的处理、预测因子的定义与测量时点、模型构建的全部超参数与随机种子、校准的量化（只有一张校准图，无斜率与截距）、乐观度校正、事件数与每变量事件数、以及模型的可移植形式（公式、系数表或评分表）。Fig 5B 给了 nomogram，但正文没有列出各变量的系数与分值换算，读者无法在别的队列里重新计算 KinicI。

### 数据与代码

优点明确：数据来源逐一给出（TCGA-LIHC、HCCDB 的 OPE000321、GEO 的五个系列、ZINC-20），补充材料给了化合物筛选的三份数据（Supplementary Data S1–S3）。不足在于 Code availability 只有一句"向通讯作者合理索取"。对一篇包含 101 个模型配置、单细胞、空间去卷积、对接与 100 ns 分子动力学的论文，没有脚本、没有输入文件、没有参数记录，等于把复现的门槛设在作者本人身上。至少应公开：模型配置清单与选择记录、随机种子、SPOTlight 与 Monocle2 的参数、对接的格点盒与 MD 的拓扑文件。

### 伦理与数据许可

"仅使用公开去标识数据、原始研究已获伦理批准与知情同意、本研究依赫尔辛基宣言、无需额外 IRB"——这段声明在形式上完整，写法也恰当。缺的是数据使用条款的说明：HCCDB 的 OPE000321 与 GEO 各系列的使用许可不同，作者没有交代是否逐一核对。

### 竞争利益的说明空间

讨论写 Kinic 修饰是 "discovered in our laboratory"，Introduction 又说它 "first reported in 2021"。如果首报确出自本文作者团队，那么围绕该修饰构建指数、并以之命名，属于应当在 Competing interests 中说明的学术利益关系；文中只写"无竞争利益"。这一点是否构成需要声明的利益，取决于首报归属，而文本对归属的表述本身就不一致，故只能列为无法核实。

### ## 版本与同行评审状态

本文本取自 PMC 全文 HTML，对应期刊正式发表版本，含 Supplementary information 与 Publisher's note 段。文本内没有审稿意见、修回记录或编辑决定，因此审稿轮次、审稿人身份、是否曾以预印本先行发布、发表后有无更正或撤稿，均无法核实。期刊分区与影响因子无法核实。Supplementary Data S1–S3 的具体内容不在本文本内。

### 一处值得记下的写法

讨论最后一段主动写 "Future validation of KinicI in multicentric cohorts and experimental assays will be essential to translate these computational findings into clinical precision oncology"。这句限定是准确的，问题在于它与摘要中 "powerful AI-enabled platform"、"providing a foundation for precision oncology" 的口气不匹配。同一篇文章里两种强度并存，读者通常只会记住摘要那一种。

DeepSeek
