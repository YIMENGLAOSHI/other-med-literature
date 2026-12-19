# 癌/睾丸抗原 MAGEA3 与 STAT1 相互作用并重塑肿瘤微环境（*International Journal of Medical Sciences*，2018）
证据基础：全文（*International Journal of Medical Sciences*，2018；DOI: 10.7150/ijms.27643）

## 第二遍：证据强度、偏倚与结论边界

### 富集分析的结论由基因集的定义预先决定

先把 MSigDB 中"STAT1-related"基因集里的 3083 个基因摆出来，再在这个子集里筛差异基因，然后做 GO 与 KEGG 富集，最后发现"type I interferon signaling pathway、immune response、antigen presentation、chemokine activity"是最显著的条目——这不是发现，而是定义的回声：既然候选基因本就选自 STAT1 相关集，它们富集于干扰素与免疫通路几乎是必然的。真正有信息量的做法是以全转录组为背景筛差异基因（不预设 STAT1 相关性），再把结果与 STAT1 靶基因集取交集，看交集是否显著多于随机期望。本文的流程无法区分"敲低 MAGEA3 广泛改变了转录组"与"敲低 MAGEA3 特异性地影响了 STAT1 通路"，而后者才是题目所主张的。

### "重塑肿瘤微环境"这个标题所指的对象从未被测量

标题写 "Remodels the Tumor Microenvironment"，摘要写 "MAGEA3 expression in tumor cells is associated with immune cells infiltration into tumor microenvironment and anti-tumor immune responses"。全文测量的对象是培养皿里的黑色素瘤细胞：qRT-PCR 的趋化因子、ELISA 的上清浓度、TAP1/TAP2/HLA-B/ISG15 的 mRNA、CDH5 与 TFPI2 的蛋白、Matrigel 上的成管。没有任何一个实验包含免疫细胞：没有 PBMC 或 T 细胞共培养、没有趋化实验（Transwell）、没有杀伤实验、没有小鼠成瘤与浸润分析、没有患者组织的多重染色。趋化因子分泌量上升与"免疫细胞浸润增加"之间，至少隔着趋化梯度、受体表达、基质屏障三道关；作者用"may be involved in regulating infiltration"这样的措辞在正文中是恰当的，但标题与摘要把可能性写成了结论。

### 相互作用只有免疫共沉淀，没有直接结合的证据

Co-IP 在三种体系里做了：SK-Mel-28 中转染三种不同标签位置的 MAGEA3 质粒后抗 Flag 拉下做质谱（Fig. 1A）、同一体系用抗 STAT1 做免疫印迹验证（Fig. 1B）、HEK293T 中共转 Flag-STAT1 与 HA-MAGEA3 做双向 IP（Fig. 1C）、Hs294T 中用抗 STAT1 拉内源 MAGEA3（Fig. 1D）。这四组数据足以说明"在同一细胞裂解液里两者可以被同一抗体复合物带下来"，但不足以说明直接结合：没有纯化蛋白的 GST pull-down、没有结构域缺失体定位结合区、没有分子筛或 SPR 测亲和力、没有化学计量关系，也没有说明互作是否依赖 STAT1 的磷酸化状态。Co-IP 的经典陷阱是两者同处于一个大分子复合物或聚集体中；本文连"用去垢剂强度不同的裂解液重复"这一步都没有，互作的直接性仍属待证。

### 方向性叙事缺少关键对照：MAGEA3 高表达的肿瘤是否抗原呈递更低

全文的逻辑是：MAGEA3 抑制 STAT1 → 抗原呈递与趋化因子下降 → 免疫逃逸。若这一逻辑成立，应当能在真实肿瘤中观察到 MAGEA3 表达与 HLA-I/TAP 表达或 CD8 浸润的负相关。本文没有任何患者数据、没有任何公共队列的相关性分析，也没有在另一株黑色素瘤细胞里重复敲低实验。于是"免疫逃逸"这一落点完全由"一个细胞系、两条 siRNA、一批未校正的差异基因"支撑。作者在讨论中引用了 MAGEA3 与 CTLA4 阻断耐药相关的文献，却没有讨论一个更直接的检验：若 MAGEA3 抑制 STAT1，则针对 MAGEA3 的疫苗或 TCR 治疗在 MAGEA3 高表达肿瘤中是否因 HLA-I 下调而疗效受限——这恰恰是本文声称要"provide promising strategies for improving MAGEA3-targeted immunotherapy"的地方。

### 三个 VM 标志物的方向互相矛盾，矛盾被承认但结论未改

作者依据既有文献把 CDH5 与 TFPI2 定为促进 VM、XAF1 定为抑制 VM；敲低 MAGEA3 后 CDH5 下降（按此框架应减少 VM）、XAF1 上升（减少 VM）、TFPI2 上升（按此框架应增加 VM）。三个标志物里有两个支持"敲低减少 VM"，一个反对。作者在讨论中用一句"It should be pointed out that the altered expression of TFPI2 in our study is in conflict with Wolfram's report"承认了冲突，却没有调整结论。诚实地处理应当是：TFPI2 的方向与成管表型相反，说明 VM 的分子基础在本细胞系中并不由这三个标志物共同决定；仅凭成管照片无法判定哪一条通路在起作用。承认矛盾而不修正推论，等于把矛盾留给读者。

### 细胞系与暴露条件的边界

功能实验全部在 Hs294T 一株细胞上完成，Co-IP 的另一株是 SK-Mel-28，两者都是黑色素瘤；没有癌种间的验证，也没有正常黑素细胞的对照。MAGEA3 在 Hs294T 中的基础表达量、在五株细胞中的相对高低均未报告，因此"敲低有效"只以免疫印迹的一条带呈现，未见定量。转染试剂在三种细胞中各不相同（HEK293T 用 VigoFect、SK-Mel-28 用 MegaTran、Hs294T 用 jetPRIME），转染效率与细胞毒性未评估，而 siRNA 本身可引起干扰素反应——这一点在本文尤其要紧：以"干扰素通路基因上调"为主要发现的研究，必须先排除 siRNA 触发的先天免疫反应，文中没有这一步。

### 无法核实（需补充材料）

MAGEA3 在各细胞系中的基础表达；siRNA 的敲低效率与是否诱发 IFN 反应；直接结合实验（pull-down、结构域定位）；患者样本或公共队列中 MAGEA3 与 HLA-I/CD8 的相关性；成管实验的定量与重复；TFPI2 方向矛盾的解释实验——正文均未提供，本批判无法核实。

DeepSeek
