# 超级增强子介导的 circRNA 呈现高环化剪接多样性与转录活性（*Nucleic Acids Research*，2025）
证据基础：全文（*Nucleic Acids Research*，2025；DOI: 10.1093/nar/gkaf505）

## 第二遍：因果主张与结论边界

### "SE 促进环化多样性"里，转录与环化没有被拆开

标题用 "Super-enhancer-mediated"，摘要用 "significantly enhance"。机制上，SE 首先提高宿主基因的转录速率，而反向剪接与线性剪接共享同一个前体 RNA 池；转录越快，前体越多，被检出的 BSJ 种类自然越多。本文确实做了表达量匹配（Figure 2F），这在一定程度上排除了"只是转录更多"，但匹配的是稳态 mRNA 水平，不是转录速率。真正需要的读数是在转录被拉到同一水平后，环化/线性的比值（circRNA/linear ratio）是否仍随 SE 状态变化；文中没有这个比值。作者引用 CLIP-seq 的 RBP 与 DRB/TTchem-seq 的 Pol II 速度作为旁证，这两条线索说明可能有共转录耦合，却同样不能把"多样性"归因给 SE 本身而不是转录活性。

### CRISPRi 那一组是二次挖掘，落不到因果

把 OVCAR-3 的公共 CRISPRi 数据（CIRCexplorer3 默认参数、单端测序）当作"functional validation"，能说明的只有：扰动一批 SE 之后，其邻近 circRNA 的检出数下降。dCas9-KRAB 打掉 SE 会同时压低该位点所有转录产物，circRNA 减少因此是预期内的下游现象。要把它变成环化特异性的证据，需要看同一基因的线性 mRNA 是否同比下降、circRNA/mRNA 比值是否改变；单端测序还会系统性漏检 BSJ，使"检出数下降"部分来自技术噪声。

### 三类基因的梯度可能只是增强子宽度的梯度

结果反复出现 SE > TE > NE 的单调梯度，作者把它解释为"增强子区域递减对应环化潜力递减"。但 SE、TE、NE 的划分本身依据 H3K27ac 峰宽与信号强度，而 H3K27ac 强度同时反映位点活跃度、染色质开放度与拷贝数变异。肿瘤细胞系普遍存在扩增，癌基因位点的 H3K27ac 与转录都偏高，于是"SE 基因多样性高"与"癌基因活跃"难以分离。文中对拷贝数没有做任何校正，也没有在二倍体原代细胞中复核这一梯度。

### CIRSE 评分在同一个队列里定义、又在同一个队列里验证

"CIRSE"由泛癌细胞系的 isoform 减少基因集构成，随后在 LUAD 病人中与总生存、无病生存关联（Figure 5H、5I）。问题有三：其一，训练与检验共用同一套 TCGA/CircNet 数据，没有独立队列；其二，分组用中位数切分，未做多因素校正（年龄、分期、治疗），而分期本身与 CIRSE 评分相关（Figure 5J 显示晚期患者评分更低），因此预后关联很可能只是分期的替身；其三，circRNA 表达来自芯片（CircNet），芯片对 circRNA 的定量依赖于探针设计，与 RNA-seq 的 BSJ 计数不是同一把尺子。摘要写 "strong prognostic potential... validated by comprehensive survival analyses"，"validated" 一词在无外部验证的设计里用得过重。

### 敲低实验支持方向，但撑不起"肿瘤抑制"这个类名

在 H1975 中敲低三条 CIRSE circRNA 后增殖加快，方向与该 circRNA 具肿瘤抑制作用的假设一致，这是本文唯一的自有功能数据。它不足以支撑"CIRSE 定义的一类 circRNA 是肿瘤抑制因子"：只有一株细胞、一个表型（增殖），没有侵袭/成瘤/动物实验，没有回补，也没有在另一株细胞重复。作者在讨论中把 CIRSE 与 CIILE 对比、把评分与"mutation-agnostic discovery"相连，这些推论都超出了三条 siRNA 所能承载的范围。

### 与既有文献的关系：一致之处多为描述性

本文与"SE 相关 circRNA 参与多种病理过程"的既有报道方向一致，也复现了"多数 circRNA 低丰度、外显子来源为主"的常识。真正的新意是"isoform count"这一指标与 CIRSE 评分，而这两者都依赖检测与插补的技术选择。作者在讨论里承认 BSJ 检测的局限，却把这一局限当作提出新指标的理由，而不是当作需要交叉验证的风险；逻辑上，正是因为检测不稳，才更需要用正交方法（RNase R、Nanopore 全长、circularization ratio）确认同一基因的 isoform 数目，而不是用插补把不稳的部分补平。

### 结论可以走到哪一步

以现有证据，可以稳妥地说：在 195 套公共 RNA-seq 中，H3K27ac 宽阔的基因倾向检出更多 circRNA isoform，这一倾向在按长度与表达匹配后仍存在，并在泛癌细胞系中与肿瘤状态呈负相关。不能稳妥地说：SE 通过增强环化效率导致多样性上升；CIRSE 可作为肺癌预后标志物；CIRSE circRNA 具有肿瘤抑制功能。前者需要环化/线性比值与转录速率读数，中者需要独立队列与多因素模型，后者需要动物成瘤与回补实验。

DeepSeek
