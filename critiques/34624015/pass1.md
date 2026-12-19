# 葡萄糖胺引发的独特细胞壁合成反应决定致病相关真菌细胞分化（*PLoS Genetics*，2021）
证据基础：全文（*PLoS Genetics*，2021;17(10):e1009817；DOI: 10.1371/journal.pgen.1009817）

## 第一遍：研究方法与统计

### 葡萄糖胺既是假定的信号，又是唯一的碳源

GlcN 诱导培养基 YPGlcN 的配方是 "1% yeast extract, 2% Bacto Peptone, 2% GlcN, and 2% Bacto Agar"，对照是 YPD 的 "1% yeast extract, 2% Bacto Peptone, 2% dextrose, and 2% Bacto Agar"。也就是说，实验组与对照组同时改变了两个变量：碳源种类，以及是否存在 GlcN 这一假定信号。全文没有"葡萄糖 + GlcN"的对照，没有用不可代谢的 GlcN 类似物，也没有比较"葡萄糖限制到同等生长速率"。在这样的设计下，细胞壁加厚（Fig. 2H, 2I）与细胞壁基因的全局诱导（Fig. 2G）既可能是 GlcN 作为信号分子触发的特异反应，也可能只是细胞改用一种非偏好碳源后的普遍重塑。这一条对全文是地基性的：摘要的核心句式是 "GlcN speciﬁcally triggers a unique cellular response"，而"特异"所需的对照恰好缺失。交配诱导用的是 V8 或 MS 培养基，与 YPGlcN 在碳源、pH、渗透压上均不同，跨培养基比较（Fig. 2F、2K、4C）也因此无法把差异归给刺激种类。

### 细胞壁厚度以单个细胞为统计单位

Fig. 2I、3I、4I、6C、S3F 的图注一律写 "For each condition, 100 yeast cells were randomly selected and used to calculate the cell wall thickness"，并注明 "Two-tailed Student's t-test"。同一培养皿、同一次固定、同一批切片上的 100 个细胞不是 100 次独立实验；把它们当作独立观测，自由度被放大两个数量级，P 值随之失真。更要紧的是这些图注没有给出独立实验次数：48 h 单一时间点、单次制样，读者无法判断这 100 个细胞来自几个生物学重复。正确做法是以独立培养/独立制样为统计单位（或用分层模型处理细胞嵌套于样本的结构）。Fig. 3H 的分选后比较（每群 50 个细胞）同样如此。

### 时间序列转录组的重复数只有一句"超过两个"

RNA-seq 方法节写 "In all RNA-seq assays performed in this study, more than two biological replicates were included"。"more than two" 可以是 3，也可以是 6，读者无法知道 DE 检验的实际 n。差异阈值给的是 "|log2(fold change)| > 1, Padj < 0.01"，正文另一处又加了 "TPM > 10"（"3950 genes that exhibited signiﬁcantly differential expression (|log2(fold change)| > 1, Padj < 0.01, transcripts per million mapped (TPM) > 10)"），两处阈值表述不完全一致。时间序列聚类用 "DP_GP_cluster method using default parameters"，默认参数具体取值未列；得到 15 个基因群后，group 1 的 GO 富集只报 "FDR, False discovery rate" 这一列名，正文没有给出任何一个通路的 FDR 数值。对整个"细胞壁反应是承诺事件"的论证来说，这层筛选的稳健性（换阈值、换重复数后 group 1 是否仍以细胞壁基因为主）没有被检验。

### 表型组关联在多维比较中只设了一个 P 值门槛

"129 kinase deletion mutants" 的既有表型谱涵盖 "30 distinct in vitro conditions"，作者用 Spearman 相关把 GIF 稳健性与这些表型逐一比对，以 "P < 0.01"（Fig. 2E 灰色虚线 "P = 0.01"）挑出四个显著相关表型。30 次比较、单侧门槛 0.01，未做 FDR 校正，也未报告相关系数与 q 值；按期望值估算，即使全部为真阴性也会出现约 0.3 个"显著"结果，四个阳性里究竟有几个能站住，文本无法回答。更值得注意的是 Supplementary Fig. 2C："A receiver operating characteristic (ROC) curve was used to evaluate the accuracy of the approach employed to evaluate phenotypic traits related to GIF robustness"，即用 ROC/AUC 评价自己这套半定量评分准不准——但评分是本研究自己产生的，ROC 所需的参考标准在正文与图注中都没有交代，这构成自证。

### 抑制剂浓度在方法与图中相差 400 倍

方法节写 GIF 与交配实验用 "0.0025% Calcofluor white or 0.0025% Congo red"，并断言 "cell wall inhibitors at these concentrations or even higher concentrations (up to 0.1%) cannot affect cryptococcal growth"。但 Fig. 2H 的图注写 "GlcN + CR: YP base medium plus 2% glucosamine and 1% Congo red"，Fig. 2I 与 2J 的 CR 处理同样是 1%，TEM 方法节也写 "YPGlcN supplemented with 1% CR or 1 mM NaAsO2"。1% 是 0.0025% 的 400 倍，也十倍于作者自己设定的"即便更高也不影响生长"的上限 0.1%。这两组数字不能同时为真：要么平板实验的浓度写错，要么 TEM 与 qRT-PCR 用的浓度会造成生长抑制，而后一种情况会直接动摇"CR 特异性阻断细胞壁反应"的解释。

### ATP 依赖只由一个广谱毒物支撑

论证"细胞壁合成耗能、故 GIF 需要 ATP"的实验是 arsenite 处理："the cells were treated with arsenite, an inhibitor of ATP synthesis"。1 mM NaAsO2 抑制的远不止 ATP 合成，它同时干扰含巯基的多种酶、影响氧化还原平衡。全文的支撑是 S3C 中胞内 ATP 下降，加上"交配不受影响、GIF 受影响"这一对照；但没有测 GlcN 条件下的 ATP 消耗速率，没有第二种 ATP 扰动（如寡霉素或 ATP 合成酶突变）做交叉验证，也没有排除"GIF 对能量更敏感"这一更平实的解释。以单一毒物的差异敏感性推断"某一反应特异依赖 ATP"，证据等级只到提示。

### 无法核实（需补充材料）

葡萄糖 + GlcN 的对照实验；不可代谢 GlcN 类似物实验；细胞壁厚度测定的独立实验次数与生物学重复结构；RNA-seq 每组的实际重复数与 DPGP 参数取值；group 1 GO 富集的 FDR 数值；129 个突变体表型相关的相关系数与 FDR；S2C 的 ROC 所用参考标准；CR 与 CFW 的实际工作浓度（0.0025% 或 1%）；第二种 ATP 抑制方式——正文与可见图注均未提供，本批判无法核实。

DeepSeek
