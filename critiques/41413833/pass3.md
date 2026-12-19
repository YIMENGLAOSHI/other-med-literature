# 心肌细胞线粒体来源囊泡作为应激反应器（*Cell Communication and Signaling*，2025）
证据基础：全文（*Cell Communication and Signaling*，2025；DOI: 10.1186/s12964-025-02547-8）

## 第三遍：写作、报告规范与可复现性

### 摘要与正文对差异基因门槛的写法不一致

结构化摘要里只给结论，不涉及方法；但正文内部就有两套门槛：Methods 的 RNA-sequencing analysis 写 "The screening criteria for significant DEGs were P < 0.05 and |log2FoldChange| ≥ 1; the Padj value was used for further analysis of target genes"，Results 写 "Padj < 0.05, |log2FoldChange| ≥ 1"，Fig. 5 图注写 "Padj<0.05"。同一批 2,382 个基因，在不同位置被贴上不同门槛的标签。读者无法判断这 2,382 是未校正 P 还是校正后 Padj 得到的；两者在 3 对 6 的样本量下可能相差数倍。

### 动物实验的报告项按 ARRIVE 逐条对不上

ARRIVE 2.0 的十项核心条目里，本文可核对的只有少数：动物种系与来源（Sprague-Dawley，成年心室肌与新生 24–48 h 心室，但供应商、体重、性别未写全）；样本量依据（无）；随机化（"randomly selected cardiac regions" 只针对 TEM 视野，动物分组是否随机未写）；盲法（仅 TEM 计数"two blinded raters"，其余成像与 Western blot 未写）；排除标准（无）；人道终点（无）；实验单位与独立重复的定义（只在图注里以"three independent experiments"出现）。细胞实验部分同样缺 H9c2 与 HL-1 的来源、STR 鉴定与支原体检测。

### 数据可得性：RNA-seq 有登录号，蛋白组学没有

Data availability 只写 "The data underlying this article will be shared on reasonable request to the corresponding author"，而正文又明确给出 RNA-seq 已上传 SRA（BioProject ID: PRJNA1054296）。两处并存，说明声明没有随数据实际状态更新。缺号的部分更关键：label-free 蛋白组学（Echo Biotech 完成，429 个线粒体蛋白与 MDV 蛋白列表）没有任何 ProteomeXchange/PRIDE 编号，而 Fig. 3E–K 的全部结论都建立在这份蛋白表上；原始 TEM 图像、NTA 粒径曲线、未裁剪的 Western blot（Fig. 5P）也未提供。以"合理请求"作为唯一的获取途径，对一组无法从图上复算的计数数据而言，等于不可复现。

### 伦理只到机构名

动物实验部分写 "All animal procedures were approved by the Institutional Animal Care and Use Committee of the Peking University Health Science Center"，没有批号或批准日期。同一篇论文的 Data availability 与 Funding 都写得较细（六项国家自然科学基金、重点研发计划、北京市自然科学基金等），唯独伦理编号缺失。对以活体大鼠注射 LPS 与 Langendorff 灌流为方法的论文，这一项是期刊与读者都会核对的基本信息。

### 统计信息几乎全部压在图注里

Methods 的 Statistical analyses 一段写得比多数同类论文细：n ≥ 6 先做 Shapiro-Wilk，正态用 t 检验或单因素方差分析加 Dunnett/Bonferroni，非正态或 n < 6 用 Mann-Whitney U 或 Kruskal-Wallis 加 Dunnett/Dunn-Bonferroni，软件为 GraphPad Prism 8.0.2。问题在于：正文与图注都没有说明哪张图用了哪个检验，也没有给出精确 P 值（只有星号）与效应量。读者若想知道 Fig. 4E 的六个处理组是与同一个对照比还是两两比，只能靠猜。另有一处规则本身奇怪：以 n ≥ 6 作为是否做正态性检验的开关，等于让样本量决定方法选择，而不是让分布决定。

### 术语与结构

"MDV"、"S-MDV/L-MDV"（短/长距离运动囊泡）、"SVs"（synthetic vesicles，合成囊泡）三个缩写承担了全文的概念骨架，但 SVs 只在 Fig. 5 一段解释一次，且"合成囊泡"与"无 cargo 囊泡"两种说法混用；读者容易把它误解为"分泌囊泡"。另外，正文把"分离的 MDV 在缓冲液中产 ATP"与"细胞内呼吸功能"用同一个 "respiratory functions" 表述，两者在实验层面并不同源。

## 版本与同行评审状态

本文本取自 PMC 收录的 *Cell Communication and Signaling* 全文 HTML（2025；DOI 10.1186/s12964-025-02547-8），对应 BMC 排版版本，含结构化摘要（Background/Methods/Results/Conclusion）、Supplementary Information 链接、Declarations（Consent for publication、Competing interests、Funding、Data availability）与 Publisher's Note。文本内没有随文公开的评审历史、审稿轮次、审稿人意见或作者回复；BMC 系列对部分论文公开评审记录，本文文本未见，故评审轮次与审稿人身份无法核实。是否先发预印本、是否存在更正（Correction）或撤稿，文本内均无记录，无法核实。可确认的是：文章含 6 张主图与多个补充图/视频（Supplementary Video 3 被正文引用），说明补充材料体量不小，但这些文件的清单与获取方式在本批判可及的文本中不完整。期刊分区与影响因子本批判不作判断。

DeepSeek
