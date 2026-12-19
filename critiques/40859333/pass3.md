# 甜菜碱代谢受损促进 Th17 分化介导甲基苯丙胺诱导的抑郁样行为（*Journal of Neuroinflammation*，2025）
证据基础：全文（*Journal of Neuroinflammation*，2025；DOI: 10.1186/s12974-025-03532-1）

## 第三遍：写作、报告规范与可复现性

### Methods 部分的实验描述细节缺失

全文 Methods 部分对于关键实验的描述相对简略。RNA-seq 只写"bulk RNA sequencing was performed"没有给出：测序平台（Illumina NovaSeq？BGI DNBSEQ？）、测序 depth 目标（每个样本多少 M reads？）、质控软件（FastQC + Trimmomatic？）、mapping 参考基因组（mm10？mm39？）、差异基因分析工具（DESeq2？edgeR？limma-voom？）。Metabolomics 只写"LC-MS analysis"没有给出：色谱柱类型、mobile phase gradient、MS 扫描模式（正离子/负离子/全扫描/定向扫描）、内标选择。流式细胞术的 CD4+ Th17 染色没有给出：抗体 clone、稀释比、固定/破膜方案（Foxp3/Transcription Factor Staining Buffer Set？）、Th17 gating strategy（CD45+ → CD3+ → CD4+ → RORγt+ 还是 IL-17A+？是胞内染色还是表面染色？是否用了 PMA/Ionomycin 刺激？）。这些参数的缺失使得任何试图独立复现的实验室都需要猜测大量实验条件。

### 图注的信息密度

Fig. 3 的 betaine metabolism 相关图注写"Splenic metabolomics revealed altered betaine-related metabolites in METH-treated mice"但没有标注：红色/蓝色圆点代表什么（up/down regulated？FDR cutoff 是多少？）；betaine、dimethylglycine、sarcosine 等具体代谢物的 fold change 和 p-value；metabolomics 的样本量 n=多少。Fig. 5 的 IL-17RA blocking antibody 实验图注写"n = 8"但 Methods 里没有说明抗体的 clone、dosage、delivery route、什么时候开始 blocking（METH 前还是 METH 后？）。所有图的统计比较方式（Student's t test？one-way ANOVA？two-way ANOVA？）都只在正文中出现一次，没有统一放在图注里。

### 伦理声明

全文在 Methods 开头写"All animal procedures were approved by the Animal Care and Use Committee of Hebei Medical University (approval number: DM-20191105) and conducted in accordance with the Guiding Principles for the Care and Use of Laboratory Animals"——伦理批号有，完整。但：所有动物实验是否做了 ARRIVE checklist？Methods 里只字未提。53 名健康供体的血液样本写"Peripheral blood mononuclear cells (PBMCs) were isolated from whole blood samples obtained from healthy donors"——没有伦理批准号、没有知情同意声明、没有供体的人口统计学特征（年龄范围？性别？排除标准？）。

### 数据可得性声明缺失

全文没有 Data Availability Statement。所有 RNA-seq、metabolomics、behavioral、flow cytometry 和 ELISA 的 raw data 或汇总数据存放在哪里没有任何说明。特别是 RNA-seq 的 FASTQ files 是否存入 GEO/SRA、metabolomics 的 raw data 是否存入 Metabolomics Workbench——这些对于独立复现至关重要的信息完全缺失。

### 术语的使用一致性

METH 的全称 Methamphetamine 在 Introduction 里先出现然后缩写，但 Methods 里的 METH injection 的体积（10 mL/kg？每只小鼠打 300 μL 3 mg/mL METH？）没有明确，读者需要自己从 3 mg/kg dose 反推。所有涉及细胞因子的部分："IL-17 A"有空格出现（如 Methods 写 IL-17 A），也有"IL-17A"无空格出现——这种不一致性虽然不影响理解，但在正式发表的文章里应该统一。

### 无法核实（需补充材料）

RNA-seq 和 metabolomics 的完整方法描述（测序平台、depth、mapping 软件、差异分析参数、内标选择、LC-MS 参数）；流式细胞术的具体 gating strategy 和抗体信息；所有动物实验的 Cohen's d 和 95% CI；健康供体血液样本的伦理批准和知情同意声明；ARRIVE checklist 是否提交；全部原始数据的存放位置（GEO/SRA/Metabolomics Workbench）——这些决定独立复现能否实现的信息，正文均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中未记录 peer_reviewed 字段。所据文本为出版方 PDF 抽取（含期刊排版页眉 "(2025) 22:207 Hui et al. Journal of Neuroinflammation" 和 Received 13 June 2024 / Accepted 20 January 2025 的时间戳），可确认是最终出版版本。Journal of Neuroinflammation 期刊的同行评审类型为开放评审（Open Peer Review），但正文中未明确声明。全文未提及预印本、勘误、更正或后续版本更新信息。

DeepSeek
