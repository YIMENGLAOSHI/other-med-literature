# 脑膜炎致病真菌生殖灵活性的转录调控基础（*Nature Communications*，2022）
证据基础：全文（*Nature Communications*，2022；DOI: 10.1038/s41467-022-35549-y）

## 第三遍：写作、报告规范与可复现性

### 图注承担了本该由正文承担的统计功能

多张图的图注以同一句收尾："Images are representative of three independent experiments conducted with similar results."这句话在 Fig. 4f、4i、4j、5e、6a、7d、7g、7h 反复出现，却不回答读者最需要知道的三件事：该图为定性还是定量、定量部分的重复数、误差棒代表什么。Fig. 5f 给了 "Pearson correlation coefficient (r)" 却没有 r 值；Fig. 4g 写 "Two-sided Pearson test" 也不给 r 与 P。正文对效应量的唯一具体数字是 "P = 0.33, Student's t test"（说明 cqs2Δ 不影响两性融合），其余全是 P<0.05 或星号。对一篇以"调控网络"为主张的论文，读者无法从图注复原任何一次比较的精确值与不确定度，只能转去 Source Data 自行计算——Source Data 的存在是加分项，但图注不能因此省掉关键统计。

### 基因命名在四套体系之间来回切换

同一个基因先以登录号出现、后以功能名出现，中间没有对照表：CNF00230 命名为 FMP1；CNA06220 命名为 CUA1，而同种的其它基因用 CNF 前缀，CNA 前缀在文中另指 C. neoformans 的编号传统；跨种验证时又出现 CNAG_07699（C. neoformans）与 NCU07565（N. crassa）。Methods 的 RNA-seq 一节写 "mapped to the genome sequence of C. neoformans XL280α"，而全文其余部分称该株为 C. deneoformans，两个种名在同一篇里指同一株，读者需要自己判断这是旧名沿用还是笔误。菌株名也混用：Fig. 5a 图注的 "CQS2OE (PH3-CQS2)" 在正文称 PH3-CQS2，在补充图里又可能出现别名。命名不稳直接影响复现，因为读者无法确定该向哪个保藏中心索要哪一株。

### 抽取文本中可见的笔误与未定义缩写

"DNA binding domain(s) of each TF are listed in Supplementary Date 1"（应为 Data）；"Though these combined analyses, we retrieved a total of 228 putative TF genes"（应为 Through）。缩写方面，PD（ploidy doubling）在 Introduction 末尾首次出现后，图注与正文交替使用 "unisexual PD""bisexual PD""autodiploidization"，三者是否完全同义未作说明；BMS 在 Fig. 2b、Fig. 5b、Fig. 6b 反复出现，其分级尺度（几档、每档判据）只在 Methods 一句 "as previously described" 里带过。Fig. 7b 的 "over 10 blastospores" 是模糊量词，读者不知道是 11 还是 40，而这一数字决定该面板的结论强度。

### 数据可得性只到一个总登录号

Data availability 写测序数据存于 GEO，编号 GSE135566；Source Data 随文提供；引物列于 Supplementary Data 10，菌株列于 Supplementary Data 11。这些是本文可复现性的主要支撑，值得肯定。缺的是：一个总登录号覆盖了七株 TF 突变体的 RNA-seq、Cqs2 的两种标签 ChIP-seq 以及 PUM1 过表达株的 RNA-seq，文中没有给出样本与子系列的对应表，读者无法判断哪一个 GSM 对应哪一张图；没有代码或脚本（网络构建用 Gephi 0.9.3、Cytoscape 3.8.0，聚类与基因年龄用 MMseqs 2.0，均只给软件版本，未给参数文件或仓库）；没有 FACS 原始文件、没有未裁剪的免疫印迹原图、没有显微镜原始图像。ChIP-seq 未报告抗体验证方式（例如在缺失株中的阴性对照），而本文"直接结合"的核心主张正建立在这批峰上。

### 伦理披露合格，资助披露缺失

动物部分给出许可编号 "Permit No. APIMCAS2021146" 与伦理委员会名称，这在同类论文中属于较完整的一档；小鼠来源、周龄、性别、饲养条件、感染剂量与观察方式均有交代。不足在于未写人道终点、未写剔除标准、未写是否盲法评估生存。本文本中没有致谢与资助声明段落，也没有作者单位与通讯作者信息，无法判断是抽取遗漏还是原文如此；Competing interests 明确写 "The authors declare no competing interests."。按 Nature Portfolio 的要求，研究设计摘要（Reporting Summary）以链接形式提供，本文本只见到指向它的那句话，未见其内容。

### 报告规范：无对口清单，只有通用声明

这是一项以遗传筛选加机制验证为主的真菌学研究，不对应 CONSORT、STROBE、PRISMA 中的任何一项；动物部分本可按 ARRIVE 逐项报告（样本量依据、随机化、盲法、排除标准），文中只有"n = 10、随机分配"两条。筛库部分最需要的是"判定规则表"：每个性状的定量方法、阈值、重复数、冲突时如何裁决。Methods 对此有分散描述（100 个微菌落、100 条菌丝、5 个微菌落、至少两个独立突变体），但没有汇成一张可核对的表，读者要跨四段拼装。

## 版本与同行评审状态

所据文本为 PMC 全文 HTML，对应 *Nature Communications* 的正式发表版本，含 Author contributions、Data availability、Competing interests 与 Peer review 栏。该栏写明 "Nature Communications thanks the anonymous reviewers for their contribution to the peer review of this work. Peer reviewer reports are available."，即期刊声明评审报告可获取，但报告正文、轮次与审稿人身份不在本文本内，本文本无法核实具体评审意见；也无法核实是否存在预印本、更正（Correction）或撤稿记录。文本未见卷号、页码与出版日期，年份依据 DOI（s41467-022）推定为 2022 年；期刊分区与影响因子不在本文本内，无法核实。

DeepSeek
