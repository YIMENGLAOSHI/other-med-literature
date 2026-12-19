# PLOD1 表达水平与胶质瘤预后的公共数据库分析（*PeerJ*，2021）
证据基础：全文（*PeerJ*，2021；DOI: 10.7717/peerj.11422，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 全文没有一个文内引用标记

`## Introduction` 写"Both PLOD2 and PLOD3 had been reported to be highly expressed in gliomas and were associated with tumor progression and prognosis"、"Some previous studies revealed that PLOD1 promoted tumorigenesis and metastasis in osteosarcoma, bladder cancer and esophageal squamous cell carcinoma"，这些句子在文献里确有出处，但正文任何位置都没有出现编号、作者-年份或方括号标记。文末的 `## References` 只有 39 条题名，没有作者、没有期刊、没有年份、没有卷页、没有 DOI。这使两类核对都无法进行：读者不能确认"PLOD2 与 PLOD3 在胶质瘤中高表达"这一前提是否被正确归属，也不能判断 Discussion 中关于 PITX2 调控 PLOD1、BMP-2 与 TGF-β1 诱导 PLOD1 的三处机制陈述来自哪项研究。对一篇综述性引言占比不小的生物信息学论文，引用缺失直接破坏了论证链的可追溯性。

### 图注中的数据集名称是空的

Figure 2 的图注为"(A) Comparison of PLOD1 expression levels between glioma and normal tissue in the CGGA datasets. (B) dataset. (C) dataset. (D) dataset."三个括号后面没有内容。这个问题与前两遍指出的方法学缺失是同一处排版痕迹在不同位置的重复：作者显然用了模板占位符，投稿时未回填。同类占位符痕迹还出现在 `## Data collection and download` 的"selected , and as validation sets"与 `## Characteristics of the samples` 的"obtained from the CGGA, TCGA, , and datasets"。同一篇论文里四处占位符同时留空，说明校对流程未覆盖全文；读者有理由怀疑其它未留空但同样关键的参数（如 42 岁切点、P<0.001 阈值）是否也经过了同样的核对。

### 摘要不报告样本量，结论却给出治疗建议

摘要 Methods 只写"We collected gene expression and corresponding clinical data of glioma from the Chinese Glioma Genome Atlas (CGGA) database, The Cancer Genome Atlas (TCGA) database and the Gene Expression Omnibus (GEO) database"，没有出现 636、592、153、80、117 中的任何一个数字，也没有说明分组方式（中位数切分）、随访时间或事件数。摘要结论却写"PLOD1 is an independent prognostic factor and a novel biomarker for the treatment of glioma. Furthermore, targeting PLOD1 is most likely a potential therapeutic strategy for glioma patients."按照肿瘤标志物报告的基本要求，摘要至少应给出队列来源与例数、切点定义、效应量与置信区间。现在读者从摘要里拿不到任何一个可核对的数。

### Table 1 缺行、缺定义、缺合计

Table 1 的 CGGA 列在 MGMT 与 Radio 之间没有"Unknown"或缺失行，而 MGMT 两行百分比合计 98.0%，说明存在未列出的缺失类别；表格没有给出任何变量的缺失例数。缩写表只解释了 CGGA、TCGA、IDH、MGMT，"PRS type"在表与 Figure 5C 中反复出现却从未展开（按行内容推测为原发/复发/继发，但正文未定义）。P 值一列在 Table 1 中完全不存在，读者无法判断两个队列的构成差异是否显著。表格还缺少随访时间与事件数这两个生存分析的必要字段。

### 图注不给检验、不给 n、不给交互 P

Figure 3 的图注描述了四条曲线的颜色，却没有给出每组人数、中位生存时间、log-rank 检验名称；Figure 3C 是四组比较，图注没有说明是否做了交互检验，正文却据此写"patients with IDH mutation had a longer survival regardless of the level of PLOD1 expression"。Figure 3E 与 3F 的 ROC 图注写"Red lines represent 5 year survival, green lines represent 3 year survival and blue lines represent one 1 survival"，"one 1 survival"是明显的笔误，且没有交代时间依赖 ROC 的估计方法。Figure 6A 的阈值与 Methods 冲突（校正 P 对未校正 P），Figure 6C 只给 NES 与 normalized P，方法里却要求 FDR<0.05。

### 结果段把 AUC 与 P 值写进了同一个括号

`## Survival analysis and prognostic values of PLOD1 in glioma patients` 有一句"The results showed that patients with IDH mutation had a longer survival regardless of the level of PLOD1 expression (AUC = p < 0.001, Fig. 3C)"。这里"舒适地"把两个不同统计量并列，既非 AUC 值也非规范的 P 值写法，读者无法知道到底报告了什么。同一段随后给 ROC 的 AUC 时反倒没有置信区间。这种把量纲不同的统计量混写的现象，在结果与讨论中至少还出现在"the AUC values of ROC curves for PLOD1 at 1, 3, and 5 years were all >0.7, which also suggested that PLOD1 was a predictor of survival"——以阈值"大于 0.7"作为判据，而不是以与基线模型的增量为判据。

### 数据可得性声明与内容不符

`## Data Availability` 写"The following information was supplied regarding data availability: The raw data are available in the Supplementary Files."按本文的数据来源，原始数据属于 CGGA、TCGA 与 GEO，作者无权也无法在补充文件中重新发布；读者真正需要的是分析代码、中间数据框（含 PLOD1 表达值、分组、生存时间与状态）以及三个 GSE 的编号。PMC 版正文中没有列出任何补充文件清单。也就是说，这份声明既不可执行，也没有对应的实物。

### 语言与单位层面的系统性问题

正文存在多处影响语义的用词错误：`## Co-expression analysis` 写"every common gene was preformed in GEPIA"，应为 performed；`## Methods` 标题写成"Materials & Methods"，与期刊风格不一致；"The mRNA sequencing datas in glioma from CGGA datasets were normalized"一句没有说明归一化方法；"correlationship"、"developping"、"corelating"、"were also be performed"等错误分布在方法、讨论与结论三处。Figure 2H 的 Y 轴只被描述为"represents the expression level of PLOD1 in different cancer cell lines"，没有单位、没有说明是否 log 转换。这些不是文风偏好问题：在缺少文内引用与 GEO 编号的情况下，语言层面的不精确会让读者无法分辨哪些句子是数据陈述、哪些是推测。

### 结论段自己承认了最大的局限，却与摘要冲突

`## Conclusions` 最后一句写"However, this study mainly relies on bioinformatics analysiswith certain limitations and more in vitro or in vivo validation experiments can make it more reliable."这句承认是恰当的，但它与摘要中"targeting PLOD1 is most likely a potential therapeutic strategy for glioma patients"直接冲突：前者说需要验证，后者已经给出治疗方向。同一篇论文的摘要与结论对同一证据给出两种确定性，属于三方一致性失败（摘要、正文、结论），也是审稿中最容易被要求统一的地方。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法从版式判断其是否为出版方定稿。正文未提及同行评审形式，*PeerJ* 通常公开评审历史，但本文文本中没有评审报告链接或声明，评审类型无法核实。全文未见预印本、勘误、更正或版本更新记录；`## Data Availability` 所称的补充文件在 PMC 版本中没有清单，无法核实其是否存在。文本中多处占位符留空（GEO 编号、图注数据集名）究竟是排版抽取所致还是原文如此，仅凭 HTML 无法判定，需比对出版方 PDF。

DeepSeek
