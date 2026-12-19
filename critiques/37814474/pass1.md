# 由化学诱导多能干细胞高效制备功能性人肝细胞（*Cell Proliferation*，2023）
证据基础：全文（*Cell Proliferation*，2023；DOI: 10.1111/cpr.13540）

## 第一遍：研究方法与统计

### 一句 "default parameters" 承担了全部统计

Statistical analysis 全文只有三句："For all measurements, 'n' represents the number of biological replicates. Unless described otherwise, standard statistical analyses were performed with Graph Pad Prism 7 using default parameters. All of the error bars represent SD."没有说明用的是 t 检验还是方差分析，没有说明多重比较如何处理，没有给任何精确 P 值，也没有说明"default parameters"具体指哪一种检验的哪一种选项。对一篇含十余个定量图面板的论文，这等于把统计方法整体留白；读者无法判断 Fig. 5G–I 的三组比较（hCiPSC、hiHPC、hiHEP、F-PHH 四组）是两两比还是与同一对照比，也无法判断是否校正。

### n = 3 是三条细胞系还是三次实验

Fig. 1C 的图注写 "hiHPCs (n = 3) derived from different hCiPSC lines"，这是明确的生物学重复（C16、C19、10.7 三条独立重编程系），值得肯定。但 Fig. 5G–I（ALB 分泌、尿素生成、CYP3A4 活性）的图注只写 "n = 3"，没有说明这 3 个是三条细胞系还是同一条系的三个孔/三次实验。若为后者，则三孔共享同一批培养基、同一批胎肝细胞对照，独立性不成立；若为前者，则应像 Fig. 1C 那样写明。同一篇论文里两种 n 的写法并存，读者只能猜。

### "comparable" 是一个没有等效性检验的阴性结论

正文反复用 "albumin secretion and urea production ... were at comparable levels to those of F-PHHs"、"CYP3A4 activity ... similar to that in F-PHHs"、"expression levels of which were comparable with those of F-PHHs"。这些都是"未发现显著差异"的阴性结论。n = 3、误差棒为 SD 的条件下，未达显著既可以来自"真的相同"，也可以来自"样本太小、变异太大"。要支撑 "comparable"，需要用等效性检验（TOST）并预设等效界值（例如 ±20%），或直接给出两组均值差的置信区间；文中两者都没有。

### "高效"只有一个百分比

摘要写 "with high efficiency"，正文的依据是流式 "the percentage of cells expressing α-fetoprotein (AFP) was over 97%" 与 "more than 96% of the differentiated cells expressed ... ALB"。这两个数字是纯度，不是产率：从 1 个 hCiPSC 能拿到多少 hiHPC/hiHEP、一个 6 孔能产出多少细胞、需要几次传代，全文未给。对"高效制备"这一标题级主张，产率与纯度是两回事；而 hiHPC 的可扩增性（"would be generated and expanded in medium ..."）也只有定性描述。

### 单细胞比较先做批次校正，再谈相似

scRNA-seq 部分把自产的 Stage 3/4 数据与两套公开数据（CS 样本 GSE157329、PCW 样本来自 cellatlas.io）合并，用 Harmony 去批次，再用 ClusterMap 做层次聚类匹配。批次校正的目的是消除数据集间的技术差异，但当"相似性"本身就是结论时，去批次会同时消除一部分真实的生物学差异；校正强度（Harmony 的迭代次数、theta）没有报告，也没有做"不去批次"的敏感性比较。ClusterMap 的匹配阈值写 "default cutoff 0.1"，同样没有说明该阈值下匹配的稳定性。

### 相似度分数没有被定义成可检验的量

"Stage 3 resembles CS12 or PCW5"、"Stage 4 resembles CS15–16 or PCW6" 这两句结论，建立在 ClusterMap 的相似度分数与 marker 基因重叠之上。文中没有给出相似度的数值分布、没有给出与"错配"阶段（如 Stage 3 vs CS15）的对照分数，也没有置换检验。缺乏阴性对照时，"最相似"只能说明在四个被比较的阶段里最近，不能说明"等同于"该发育阶段。

### 没有样本量与效能的事先考虑

全文没有一处讨论需要几条细胞系、几次分化才能支持"可重复"的结论。三条 hCiPSC 系是本文设计上最强的一点，但它只用于 RT-qPCR（Fig. 1C、5D）；功能实验（Fig. 5G–I）是否也覆盖三条系，无法从文本判断。若功能数据只来自一条系，则"protocol is applicable"这一推广缺少最基本的重复。

### 无法核实

Fig. 5G–I 的 3 个重复来自几条细胞系；每次分化的批次数与传代数；hiHPC 的扩增倍数与倍增时间；流式抗体的克隆号与门控策略；scRNA 的细胞数、测序深度与质控阈值；ClusterMap 相似度的具体数值与阴性对照；ALB/尿素的归一化方式（每细胞、每毫克蛋白还是每孔）。以上均无法从本文本核实。

DeepSeek
