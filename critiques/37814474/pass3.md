# 由化学诱导多能干细胞高效制备功能性人肝细胞（*Cell Proliferation*，2023）
证据基础：全文（*Cell Proliferation*，2023；DOI: 10.1111/cpr.13540）

## 第三遍：写作、报告规范与可复现性

### 全文没有局限性一节

Discussion 共四段：方法学总结、两阶段的意义（含一句自我反驳）、与胎肝的相似性、临床前景与展望。没有一段讨论本研究做不到什么。以本文缺失的环节之多（无移植、无成人肝细胞对照、无残留未分化细胞检测、无核型与致瘤性），"无局限性"本身就是一个需要指出的缺陷。讨论里唯一接近自我批评的是一句 "it could be possible that extended culturing hepatoblasts in the medium of Stage 3 may also promote the generation of hepatoblasts"，这是方法学上的备选解释，而不是对结论边界的说明。

### 数据可得性给了一个 "secure token"

DATA AVAILABILITY STATEMENT 写 "The next-generation sequencing datasets have been deposited to the Gene Expression Omnibus (GEO) with the accession GSE233413 (secure token: kxejokikpbwpnof)"。把访问令牌印在论文里，意味着该数据集在文稿阶段尚未公开；读者按 GSE233413 检索时能否直接访问，取决于令牌是否仍然有效、以及作者是否已按期刊要求解除限制。公开可核对的写法是"GSE233413，于某年某月解除限制"。同一段还给出 GSE112330（F-PHH、hFLC）与 GSE157329（CS 样本）以及 cellatlas.io 链接，公共数据的引用是清楚的；缺的是原始图像（免疫荧光、PAS、油红 O）、流式 FCS 文件与未裁剪的印迹图。

### 图注承担了 n，但没承担检验

Fig. 5G–I 的图注写 "as analysed by ELISA (n = 3)"、"Comparison of urea production ... (n = 3)"、"Comparison of metabolic activity of CYP3A4 ... (n = 3)"，但没有写用的是什么检验、与哪一组比、是否校正。Fig. 1C 与 Fig. 5D 的 RT-qPCR 图注写 "n = 3" 并说明是三条不同细胞系，这与其他图的 n 含义不统一。误差棒统一为 SD（正文声明），但图注没有逐图重复这一信息，读者若按惯例把误差棒读成 SEM，会低估离散度。

### 报告规范：干细胞分化研究缺清单

本文属于多能干细胞定向分化与功能表征研究，领域内通常参照 ISSCR 的干细胞研究报告建议（细胞系来源与鉴定、多能性验证、分化效率、基因组稳定性、残留未分化细胞）以及 MIQE（定量 PCR 的最小信息：引物序列、扩增效率、内参选择、生物学重复）。文中引物序列不在正文，扩增效率未报，内参基因未列；细胞系的多能性（OCT4/NANOG 免疫染色、碱性磷酸酶、畸胎瘤）未在本文报告（可能在前作中，但本文未引到具体图）。这些不是"锦上添花"，而是让读者判断"这批 hCiPSC 是否还是多能干细胞"的基本信息。

### 术语与缩写

"hiHPC"（hepatic progenitor）、"hiHEP"（hepatocyte）、"Heps"（Fig. 5F 的图注用 "Heps were incubated with DiI-Ac-LDL"）、"F-PHH"、"PHH"、"hFLC" 六个缩写在文中交替出现，其中 "Heps" 只在 Methods 出现一次、"F-PHH" 与 "PHH" 在 Fig. 5D 图注里同时使用（"normalized to PHHs" 而组名是 F-PHHs）。读者需要自己推断这些是否指同一群细胞。对一篇以"命名一个新细胞阶段"为核心的论文，术语稳定性直接影响读者对结论的理解。

### 伦理与资助写得完整，可作为参照

人体脂肪组织来源于 "informed written consent and approval by the Ethics Committee of Chinese PLA General Hospital (No. S2021-557-01) and the Institute of Ethics Committee Review Board in Peking University (IRB 00001052-19070)"——机构、批号、知情同意三要素齐全。资助给出 NSFC 32288102、32270603、国家重点研发 2021YFF1201100 与昌平实验室，并声明无利益冲突。作者贡献按人分工。这三节是全文报告质量最高的部分。

## 版本与同行评审状态

本文本取自 PMC 收录的 *Cell Proliferation* 全文 HTML（2023；DOI 10.1111/cpr.13540），为 Wiley 排版版本，含 Abstract、Introduction、Materials and Methods、Results、Discussion、Author Contributions、Funding Information、Conflict of Interest Statement、Data Availability Statement 与 Supporting Information 链接。文本内没有随文公开的评审历史、轮次、审稿人意见或作者回复；Wiley 旗下期刊一般不公开评审记录，故评审轮次与审稿人身份无法核实。是否先发预印本、是否存在更正（Correction）或撤稿，文本内均无记录，无法核实。可确认的是：文章为 2023 年发表，正文含 Figure 1–5 五张主图（Figure 4 只出现 A、B 两个面板的引用）与至少 Figure S1–S6 的补充图，GEO 登录号为 GSE233413 并附访问令牌。期刊分区与影响因子本批判不作判断。

DeepSeek
