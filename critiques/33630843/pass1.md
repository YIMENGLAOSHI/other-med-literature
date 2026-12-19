# 阿尔茨海默病的海马转录组关联研究与神经生物学通路分析（*PLoS Genetics*，2021）
证据基础：全文（*PLoS Genetics*，2021；17(2):e1009363；DOI: 10.1371/journal.pgen.1009363）

## 第一遍：研究方法与统计

### 基因表达预测模型的训练与验证偏差

GTEx V7 管线的 nested cross-validation elastic-net 用于训练 15,831 个蛋白编码基因的海马表达预测模型。作者声称 94.9% 的基因有显著预测模型（r > 0.1 且 pc < 3.16×10−6），平均 Pearson r=0.73±0.12。但 111 个 GTEx 海马样本的样本量对于 elastic-net 训练来说偏小——GTEx V7 其他组织（如 whole blood 有 369 例、skeletal muscle 有 351 例）通常有更大样本量来训练预测模型。作者没有报告 elastic-net 的 alpha 和 lambda 超参数是如何通过内部交叉验证确定的，也没有做外部独立数据集的验证——如果用 GTEx V8 的海马数据（更大样本量）来测试模型性能，预测精度可能会大幅下降。更关键的是，作者没有区分"有显著 cis-eQTL 的基因"和"预测模型显著但可能无 cis-eQTL 的基因"——后者可能只是模型对训练集的过拟合。

### GWAS 汇总数据的异质性处理

两个 AD GWAS meta-analysis 被用于 TWAS 检验：PGC-ALZ+IGAP+ADSP+UKBB 合并的 455,258 人（71,880 AD cases），和后续更新的 63,926 人（21,982 cases）。但 UKBB 的 AD-by-proxy 定义（用母亲/父亲的 AD 状态代替自身诊断）与 PGC-ALZ 的"临床诊断 AD"定义不同；IGAP 和 ADSP 的基因分型平台、种族构成、协变量调整也各不相同。作者将四个队列的汇总统计量合并做 TWAS，没有报告每个队列内 TWAS 结果的异质性检验——如果某个队列驱动了一个显著的 TWAS hit，而其他队列不支持，作者没有分析这种差异。

### TWAS 方法的选择与多重比较

作者没有明确说明使用的 TWAS 具体算法（是 PrediXcan、TWAS/FUSION、还是自定义方法），只写了"based on the obtained SNP-expression associations and SNP-AD associations identified by AD-GWAS, TWAS was performed"。PrediXcan 和 FUSION 的实现逻辑不同：PrediXcan 基于个体水平的基因型和表达预测值，FUSION 可以用汇总 GWAS 数据。对于汇总 GWAS 数据，作者的方法学选择至关重要但未披露。多重比较方面，作者对 15,831 个基因做 TWAS，使用 Bonferroni 校正（0.05/15831），发现 54 个显著基因——这个阈值是否考虑了 TWAS 基因间的 LD 相关性（高度关联的基因可能被同一条染色体上的同一个 eQTL 驱动），没有说明。

### 孟德尔随机化与 fine-mapping 的因果推断

作者做了 fine-mapping 来"prioritize 24 AD-related genes whose effects on AD were mediated by hippocampal expression"，但具体使用的 fine-mapping 方法（是 MAGMA、PAINTOR、还是其他整合 eQTL 和 GWAS 的方法）没有说明。对于 APOE 这是一个经典的 AD 基因，其 eQTL 信号和 AD GWAS 信号高度重叠是预期中的；但对于 PTPN9 和 PCDHA4 这两个"novel genes"，作者没有报告：(1) 它们是否有独立于 APOE ε4 单倍型的信号；(2) fine-mapping 后是否还有多个候选基因共享同一个 causal variant；(3) 海马表达预测值和 AD 风险之间是否真的是因果关系还是被混杂因素驱动（如性别、年龄、APOE 状态）。

### 中介分析的因果方向

核心结论之一是"hippocampal volume mediated the effect of hippocampal gene expression (QPCTL and ERCC2) on AD"。中介分析假设因果方向为：基因表达 → 海马体积 → AD 诊断。但 AD 是一个进行性疾病，AD 诊断本身可能导致海马体积缩小（反向因果）。作者没有进行反向中介分析（AD 诊断 → 海马体积 → 基因表达）来排除这个可能性。此外，ADNI 的海马体积测量方法是 MRI 自动分割（FreeSurfer？），但海马体积与脑萎缩、年龄、性别等强相关变量——作者报告的中介模型是否调整了这些协变量，PDF 文本中没有给出完整的公式和调整项。

### 无法核实（需补充材料）

TWAS 的具体算法实现（PrediXcan/FUSION/自定义）；elastic-net 的 alpha 和 lambda 超参数；15,017 个有显著预测模型的基因中，有多少有独立的 cis-eQTL 信号；54 个显著 TWAS hit 在四个合并 GWAS 队列中各自的 z-score 和 p 值；fine-mapping 使用的具体方法和参数；中介分析的完整模型公式、协变量调整和效应量分解（直接效应、间接效应、总效应）；QPCTL 和 ERCC2 在 ADNI 队列中的表达预测值分布和海马体积相关性散点图。

DeepSeek
