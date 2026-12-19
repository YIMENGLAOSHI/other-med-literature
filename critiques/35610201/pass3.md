# 破坏 β-catenin 介导的负反馈增强 cAMP 诱导的胶质瘤干细胞神经元分化（*Cell Death & Disease*，2022）
证据基础：全文（*Cell Death & Disease*，2022；DOI: 10.1038/s41419-022-04957-9，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 单位写错了两处关键的流式试剂浓度

"Flow cytometry analysis" 一段写 "the cells were incubated with 10 mM EdU (Sigma-Aldrich) for 2 h, and EdU was chemically conjugated to 50 mM Auto 488 (Sigma-Aldrich) for 1 h and incubated with 1 mg/mL DAPI for another 30 min"。EdU 掺入的常规工作浓度在微摩尔量级，10 mM 高出千倍；Auto 488 同样写成 50 mM。这两个数字若按字面执行，细胞会因渗透压与去垢剂效应死亡，实验无法成立。这不是排版小事：Figure 2E、Figure 4C、Figure 4H 的"增殖比例下降约 50%"全部依赖 EdU 掺入，方法中的浓度错误使这条读出在复现时无从下手。正确的写法应给出 μM 级浓度并说明每孔的孵育体积。同类问题还有 "1 mg/mL DAPI"：DAPI 常规工作浓度为 μg/mL 量级，二者相差三个数量级。

### 全文没有 ARRIVE 或任何动物实验报告清单

动物实验部分集中在 "Subcutaneous and intracranial xenograft models" 两段，内容包括鼠龄（4 周）、性别（BALB/c‑nu/nu 为雌性，原位模型只写 "athymic nude mice" 未写性别）、接种细胞数（1 × 10⁵ 与 5 × 10⁴）、成瘤后随机分组、给药方案与终点。缺项包括：样本量估算、随机化方法与分配隐藏、肿瘤测量的盲法、humane endpoint 的具体标准（只写 "sacrificed when neurological symptoms were observed"）、动物排除记录、福利与麻醉镇痛描述。全文未声明遵循 ARRIVE。

### 图注与正文的对应关系不完整

图注普遍给了处理与统计符号（"N.S., not significant; *, p < 0.05" 等），但多数图注没有给 n，只在正文散落出现（如 "n = 8"、"n = 7 animals for each group"），体外图的重复数始终未见。Figure 7 是机制示意图（"The schematic diagram shows the proposed mechanism"），却被放在讨论开头，正文中以 "(Fig. 7)" 引用，读者会误以为它是实验结果图。Figure 5F 的图注写 "H&E staining of tumors derived from GSCs subjected to different treatments. Tumor tissues were stained with antibodies against Ki‑67 and MAP2"，一句话里混了三种染色，且未说明各自对应的子图与定量方式。

### 语言与术语层面的错漏

可核对的问题包括："Neurosphere" 在正文中拼成 "neuroshpere"（"the effect of cAMP activation on the neuroshpere formation"）；"Merk Millipore" 应为 Merck Millipore；"After 1 weeks" 应为 1 week；"Luteolin" 有时首字母大写、有时小写；"cAMP agonist" 与 "cAMP activator" 交替使用，而 dbcAMP 是类似物、forskolin 与 Luteolin 是腺苷酸环化酶激活剂，三者机制不同却被统称；"Data are shown as the mean ± SD" 与 "Data are means ± SD" 两种句式并存。术语上最需要注意的是 "neuronal differentiation"：正文没有给出判定标准（哪些标志物、达到什么阈值算分化），而这一术语承担了全文的核心主张。

### 结构上的冗余与断裂

引言三段承担了从 GBM 流行病学到分化治疗再到 cAMP 的全部背景，其中 ATRA、PTPRK‑RSPO3、LSD1A、BMP4 四项例子各占一句，彼此之间没有比较或取舍说明，读者不清楚作者为何在四条分化治疗路线中选中 cAMP。讨论对同一结论（"β-catenin 抑制分化"）重复表述四次，而对最重要的方法学问题——为什么只有两株细胞、为什么不做过表达挽救——没有一句。结果各节的标题是小结论句而非内容描述（如 "cAMP drives neuronal differentiation in GSCs"），这在写作上可读，但会让读者在尚未看到数据前就接受结论；更中性的写法是描述实验内容，把判断留给结果段。

### 可复现性：数据可得性具体，但关键材料仍不可得

加分项：数据可得性写得很具体——"The key raw data have been uploaded onto the Research Data Deposit public platform (www.researchdata.org.cn), with the approval RDD number of RDDB2021173387"；抗体货号与稀释比逐一列出（CD133 #64326S、β-catenin #8480S、Ser675 #4176S、Ser9‑GSK3β #9336S 等）；Western 原膜声明放在补充材料；限稀实验给出 96 孔板、10 复孔、1 周读数与 ELDA 分析流程；转录组给出比对工具版本（TOPHAT v2.0.11）、参考基因组（hg19）与差异分析包（DESeq）。不足项：RNA 测序原始数据未见 GEO 或 SRA 编号；两株 GSC 的鉴定数据只在补充图 S1；siRNA 序列未给；FH535、Luteolin 的批号给了但纯度与配制后的稳定性未说明；作者贡献、利益冲突、伦理声明齐全，伦理只写 "approved by the institutional ethics committee of Sun Yat-sen University Cancer Center" 与 IACUC，无批号，也未说明人源肿瘤样本的知情同意方式。另有一处影响复现的细节：文中说 "Original uncropped WB are given in Supplementary Material"，但补充材料在本批判所据文本中只有一句在线获取说明，原膜是否真的随文公开无法确认；对以免疫印迹定量为主要证据的研究，原膜是判断裁剪与饱和的关键。

## 版本与同行评审状态

本文在元数据中没有 peer_reviewed 记录，无法确认其同行评审形式。所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，也无法由版式判断是出版方定稿还是接收稿。正文未交代期刊采用开放评审、单盲还是其他形式，也未提及预印本。文本中可见 "Edited by: Professor Massimiliano Agostini" 一行，说明有编辑处理记录，但不能据此推断评审类型。全文未见勘误、更正或版本更新说明；是否存在后续更正，本批判无法核实。另需说明：本批判所据文本正文中未见文内引用编号，参考文献列表亦无编号，无法判断这是原文呈现方式还是 HTML 抽取所致，故不据此判定作者引用规范。

DeepSeek
