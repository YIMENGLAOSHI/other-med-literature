# PID 38561336 · 写作、报告规范与可复现性

## 关键方法学参数缺失

Hi-C 分析的分辨率、差异 calling 的统计方法、阈值——这些决定 Hi-C 结果可靠性的参数完全缺失。ChIP-seq spike-in 的来源和比例没有披露。这些对于想要复现的读者来说是关键信息。

## 图表标注

Fig. 4d 报告 "3193 loop domains in WT_CTCF and 3263 in MUT_CTCF" 但没有说明 loop calling 的具体工具（如 HiCCUPS、Mustache）、分辨率、以及 merge 策略。

Fig. 1b 的 PTM 图谱是摘要性的示意图，但图例中 "G" 代表 O-GlcNAcylation——在 C 末端的 T668 位置，但图谱显示 G 在 ZF-11 和 CTD 之间的衔接区——这个区域的精确序列上下文没有展示，不利于读者理解 T668 的定位。

## 可复现性

文中在"Data availability"中声明原始数据存入 GEO（Accession numbers 在补充材料中），代码在 GitHub。但 Methods 中没有给出这些 accession numbers——读者需要自己找补充材料。

## 版本与同行评审状态

本文档作为第三方批判写作，其依据是 PDF 抽全文本。批次清单的 metadata 中无 peer_reviewed 字段。仅能确认该论文在 Nature Communications（2024, vol. 15:2813）上在线发表。

**归属仅到院系/医院级**。本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

DeepSeek
