# 建立 MAGEC2 敲除细胞系并研究其在肿瘤细胞中的功能（Cancer Science，年份未标注）
证据基础：全文（Cancer Science，年份未标注；DOI: 10.1111/cas.13082）

## 第一遍：重复的定义与检验的可行性

### 三个"生物学重复"是三个克隆
iTRAQ 一节写"three pairs of biological replicates from the aforementioned CRISPR-Cas9-generated A375 cell clones (WT1–3 vs KO1–3)"。WT1、WT2、WT3 与 KO1、KO2、KO3 是六个各自独立的单克隆，标签 113–118 分别对应它们。克隆之间的差异既包含基因型效应，也包含每个克隆在建系过程中固定下来的背景差异（染色体数目、整合位点、表观漂移）。用四个 sgRNA 得到七个 KO 克隆本是本文的长处，因为它天然提供了"不同编辑事件、同一表型"的重复；但作者只取了三个 KO 与三个 WT 做定量蛋白组，且没有说明三个 WT 克隆是如何来的（空载体转染后的单克隆？亲本细胞？）。若 WT 是同一批亲本的三个亚克隆，比较尚可；若是同一株细胞的三次传代，那它就不是克隆对照。

### 3 对 3 的秩和检验不可能给出 P<0.05
Statistical analysis 写"Statistical analysis of differentially expressed proteins between the WT group (tags 113, 114, and 115) and KO group (tags 116, 117, and 118) was carried out using the Mann–Whitney test"。三对三的 Wilcoxon 秩和检验，双侧最小可能 P 值为 0.1；换言之，若统计单位真的是三个通道，P<0.05 在算术上无法出现。那么 Scaffold 给出的 P 只能是按肽段或谱图计算的——那是以肽段为 n 的伪重复，同一个蛋白的多条肽段共享同一次标记与同一次进样，彼此不独立。两种可能都指向同一个结论：这条 P 值不能按作者描述的方式解读。

### 4424 个蛋白、无 FDR，229 个"显著"落在噪声期望内
作者对 4424 个定量蛋白逐个做检验，取 P<0.05，没有做多重比较校正。在完全没有真实差异的零假设下，α=0.05 预期产生约 221 个假阳性；本文报告 229 个差异蛋白（141 上调、88 下调）。这个数字与噪声期望几乎重合，而作者没有给出任何 FDR、q 值或置换检验来控制。Fold change>1.2 的阈值来自 Gan 等的生物学变异法（约 15% 变异），但图 S2 只给了一句"88% coverage"，没有分布图与拟合过程。整份差异蛋白清单因此不能作为"Hits"使用，只能作为待验证的候选池。

### 凋亡表型只在 CHX 存在时成立
Results 写"Because TNF-α is insufficient to trigger apoptosis in A375 cells… CHX, a translational inhibitor, was used"。CHX 本身阻断短半衰期抗凋亡蛋白（如 c-FLIP、IAP）的合成，是通用增敏剂；在 CHX 背景下，任何影响蛋白稳态或 NF-κB 通路的扰动都会改变凋亡比例。文中没有"仅 CHX"的剂量反应对照，也没有比较两组对 CHX 单独毒性的敏感性。因此"敲除 MAGEC2 使细胞对 TNF-α 诱导凋亡更敏感"这一句，实际测到的是"在翻译被抑制时更易凋亡"。

### 移植实验的分组与统计单位
Fig 7 写"MAGEC2-WT or MAGEC2-knockout (KO) A375 cells (1 × 10⁵) were injected s.c. into 6-week-old NOD/SCID mice, five mice per group"。每组五只，但注射的是混合克隆（WT1 与 WT3，KO1、KO2 与 KO4），每只小鼠接受哪个克隆、每个克隆打几只，正文没有写。统计以瘤为 n，五只小鼠即五个瘤，没有随机化与测量盲法说明。64% 的体积差在小样本下仍可能显著，但效应量的不确定性未被报告。

### 没有独立的统计方法小节
全文没有 Statistical analysis 一节。凋亡实验（"three separate experiments"）用的是什么检验、移植瘤生长曲线用的是什么模型（重复测量？终点 t 检验？）、Western 定量的样本数，均未写明。Fig 5 的验证性印迹只写"average results from more than two samples"，"more than two"不是可核对的 n。

### 脱靶检查的覆盖面
作者用 Cas-OFFinder 预测、对三个错配位点做 Sanger 测序，结论是"no genome mutations at the potential off-target sites (not shown)"。这一策略只覆盖了预测列表的一小部分，且结果未展示；对 A375 这种核型高度异常的细胞，缺全基因组水平的脱靶评估（GUIDE-seq、CIRCLE-seq）意味着"表型来自 MAGEC2 缺失"这一前提没有被严格检验。

DeepSeek
