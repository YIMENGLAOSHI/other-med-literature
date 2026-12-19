# PINA 3.0：癌症相互作用组的挖掘平台（*Nucleic Acids Research*，2021）
证据基础：全文（*Nucleic Acids Research*，2021；DOI: 10.1093/nar/gkaa1075）

## 第二遍：证据强度、偏倚与结论边界

### 摘要的覆盖度在结果节缩了水

摘要说平台整合了 "RNA-seq transcriptomes and mass spectrometry-based proteomes across tens of cancer types"，一句话把两个模态并列在同一个量级上。结果节给出的实数是：TCGA 9870 个肿瘤、33 个癌种；CPTAC 936 个肿瘤、8 个癌种。33 勉强能算 "tens"，8 不能。这个差别的后果不是修辞层面的：Figure 3D 展示 LKB1–CDC37 这对互作的 mRNA 与蛋白丰度相关性"across all integrated tumor types"，而在只有 8 个癌种有蛋白数据的前提下，这条热图上任何"跨癌种一致"或"跨癌种相反"的读法，都建立在一个远小于 mRNA 层的分母上。读者若按摘要预期去解读蛋白层面的结论，会系统性地高估其普遍性。

### 驱动基因与药物靶点是被搬运的，不是被识别的

摘要承诺 "identifying candidate ... putative cancer drivers, and therapeutic targets for a specific cancer type"。Methods 交代得很坦白：driver 名单取自一项 TCGA 泛癌分析（9423 个肿瘤外显子、299 个驱动基因，其中 258 个来自系统方法、41 个来自对各癌种 marker 论文的人工整理）；药物与靶点取自 GDSC release 8.3（812 个细胞系映射到 30 个癌种）。也就是说，PINA 在这一环上做的是"把外部名单挂到节点上并按癌种过滤"，没有做任何推断、打分、优先级排序或验证。功能描述把它写成 "identifying"，把注释能力说成了发现能力。对使用者最实际的风险是：界面上被高亮为"癌症驱动基因"或"候选治疗靶点"的节点，其证据权重完全来自原始名单的整理质量，而 PINA 既未评估也未传递这一权重。

### 与五个同类资源零比较

Introduction 依次列出 HIPPIE、IID、TissueNet、MyProteinNet、HURI，指出它们的 context-specific PPI "mostly inferred based on gene expression profiles of normal human tissues from the GTEx program or the HPA project"，随后直接转入本文功能。全文没有一次把 PINA 与其中任一资源放到同一输入上比较：边数、癌种覆盖、重叠率、假阳性、查询耗时，一项都没有。于是"comprehensive resources to investigate cancer contexts for human PPIs remain limited"这一新颖性主张，实际是一句未经测量的判断。数据库类论文的新颖性通常靠在同类资源上的横向基准来确立，本文跳过了这一步，等于要求读者接受作者对领域空白的自述。

### 界面示例被当成验证来用

Figure 3 用 LKB1 在肺腺癌中的网络、以及 H2AX 的 KM 曲线作演示，图注详细说明了配色与线宽，但没有一处说明这些示例是否复现了既有文献的结论，也没有报告任何已知阳性或阴性对照基因在该流程下的表现。演示与验证是两件事：前者说明功能能跑通，后者说明跑出来的结果接近真实。全文缺后者。当工具的核心卖点是"帮你发现候选预后标志物"，而没有任何一个候选被独立数据或文献验证过，"发现"的可信度就只能停在界面层面。

### 两个模态用不同归一化，却放在同一张相关热图里

TCGA 侧写的是 "batch-corrected and upper quartile normalized RSEM measurements were log2 transformed"；CPTAC 侧写的是 CDAP 生成的相对丰度经 limma 的 normalizeQuantiles 做分位数归一化。前者是计数型数据的标准化，后者是相对丰度的分布对齐，两者的零点与尺度含义不同。文本随后把 mRNA 与蛋白的表达相关性并置展示（Figure 3D），却未说明跨模态比较时如何处理这种不可通约性，也未讨论 iTRAQ/TMT 的比值压缩（ratio compression）会系统性压低蛋白层面的相关系数。若蛋白相关系数被技术性压低，读者看到的"mRNA 与蛋白不一致"就可能主要是方法产物。此外，肿瘤纯度与间质比例对两种模态的影响不同，全文未提。

### 下载了分期与年龄，却只做了单基因二分

Methods 说得很清楚：临床信息包括 "survival time, tumor site, age, ethnicity and grade"，来自 GDC 与 CPTAC 两侧。但在生存分析一节，唯一用到的是生存时间与二分的表达量，age、grade、ethnicity 三项下载之后从未出现在任何模型里。后果是：一个被高亮为"预后不良"的蛋白，可能只是分期较晚或年龄较大的替代变量，读者无法把它的预后价值与已知临床因素分开。这不是苛求多因素 Cox，而是说，既然数据已经写进方法，却不进入分析，读者会被"我们考虑了临床信息"这一印象误导。同一批数据在共表达一侧还额外缺了肿瘤纯度——纯度差异会同时抬高任意两个基因的相关系数。

### 只保留原发瘤，适用边界因此被限定

数据库 "Only primary tumors were included"。这条规则合理，但它把平台能回答的问题限定在初诊、可切除或可活检的原发肿瘤上：复发灶、转移灶、以及治疗后的样本全部缺席。而临床上最需要预后标志物的恰恰是复发与转移场景。文本没有任何一句提示这一点，摘要反而用 "for a specific cancer type" 这种一般化说法。工具的用户群若主要是做机制假设的研究者，这个限制可以接受；若有人据界面结论去谈"某癌种的预后标志物"，就会把适用人群悄悄扩大。

### 无法核实（需补充材料）

逐癌种样本数（尤其 CPTAC 的 8 个癌种各多少例）；与 HIPPIE、IID、TissueNet、MyProteinNet、HURI 的重叠与差异；任何示例基因的独立验证；蛋白层面相关系数是否做过衰减校正；肿瘤纯度是否纳入；"tens of cancer types" 这一表述所指的确切范围——正文与图注均未提供，本批判无法核实。

DeepSeek
