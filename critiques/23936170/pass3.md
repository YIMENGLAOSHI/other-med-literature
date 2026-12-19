# 成骨细胞 miR-17 通过增强 HIF-1α 部分促进造血干祖细胞扩增（*PLoS ONE*，2013）
证据基础：全文（*PLoS ONE*，2013；DOI: 10.1371/journal.pone.0070232）

## 第三遍：写作、报告规范与可复现性

### 人源细胞检测阈值在三处给了四个数

正文写 "the human 17a-satellite gene could be detected by PCR amplification when the percentage of human cells was over 0.72% (Figure 3B, lanes 3–6)"，而同一张图的图注写 "was detected when the human cells were over 0.70% (lanes 3–6)"；到 Fig. 6B，正文改成 "more than 0.56% (Figure 6B, lanes 3–5)"，图注又写成 "over 0.50% (lanes 3-5)"。0.72 与 0.70、0.56 与 0.50 不是同一读数，且两处都未说明阈值是系列稀释测得还是估算。这是判定"人源细胞是否植入"的门槛，门槛写不清，后续所有"植入率显著更高"的比较都失去参照。另需注意图注的泳道编号与正文列出的样本类型（fresh CD34⁺、17/KD、CTRL、17/OE、阳性对照）存在错位，读者无法据此复原每一泳道。

### 正文引用的作者名与文献表不符

讨论中写 "Jin et al [34] found that miR-17 modulated the diverse effect of canonical Wnt signaling in different microenvironments"，而编号 34 的条目是 "Liu W, Liu Y, Guo T, Hu C, Luo H, et al. (2013) TCF3, a novel positive regulator of osteogenesis…"，第一作者姓 Liu，全表无 Jin。这是正文与文献表之间的硬性错配，读者按编号查证会得到另一篇论文。对这一条被用来支撑"miR-17 的作用取决于微环境"这一关键解释而言，错配足以让该句失去出处。

### 同名对照在两张大表里的数值不一致

Table 2 的 CTRL 组 CD34⁺ 为 24.65±3.89，Table 3 的 CTRL 组为 30.02±3.99；CD34⁺CD38⁻ 一栏为 18.45±2.31 对 24.83±4.03。两张表的 CTRL 名义上是同一对照（空载体或乱序 shRNA），正文没有解释为何相差 20%–35%。可从设计上辩护：Table 3 的 CTRL 是"17/OE 加对照 shRNA"，属另一批细胞；但文中从未说明这一点，表注也统一写作 "CTRL cells"。读者会把两表当成同一基线的两次测量，从而低估批间波动。

### "triplicate"与"independent"混用，n 的含义不可辨

Fig. 1A 与 1B 的图注都写 "Each reaction was performed in triplicate"，Fig. 4A、4D、4E 写 "n = 3"，Fig. 2A 写 "n = 6"，Luciferase 一节写 "Three independent experiments were done in triplicate"。技术三复孔与三次独立实验在文中使用了几乎相同的表述，读者无法判断哪一个数字才是独立实验次数。对实时定量 PCR 而言，三复孔只反映加样误差；把复孔当 n 会把仪器精度当成生物学变异。

### shRNA 命名与引物表编号对不上

Methods 说 "The two miR-17-specific small hairpin RNAs (17/KD and 17/KD1) and HIF-1a-specific shRNA (HIF1a/KD) oligomers were tested"，而 Table 1 列的是 shRNA-I、shRNA-II、shRNA-III 与 Scrambled shRNA 四条，既没有把 17/KD、17/KD1、HIF1a/KD 与 I/II/III 对应起来，也没有给出三条序列各自靶向 miR-17 的哪一段。文中仅以 "Based on shRNA influence on miR-17 expression, 17/KD was chosen for further studies" 一句交代选择，未给三条 shRNA 的抑制效率数值。读者无法复现"哪一条序列对应哪一个组"。

### 数据可得性为零

全文没有 GEO/SRA 等任何登录号，没有补充材料清单，没有原始流式文件（FCS）、没有未裁剪的免疫印迹原图，也没有引物之外的载体图谱与测序峰图。2013 年的 PLoS ONE 已有数据可得性政策，本文未见对应声明。以本文的核心主张依赖多张流式散点图与免疫印迹为例，缺原始文件意味着第三方只能读图，不能复算百分比、不能核对门控策略，也不能判断 Fig. 2B 右图那几个 "p<0.05" 是基于多少个事件。

### 统计报告只有星号与五个精确 P 值

全文只在移植相关比较处给出精确值：P = 0.031、0.046（Fig. 2B 左）、0.026（Fig. 3C）、0.032、0.038（Fig. 6C）。其余比较一律写作 "*p<0.05" 或 "*p,0.05"（PDF 抽取把 "<" 读成逗号，这类形变在本文出现多处）。没有效应量、没有置信区间、没有报告检验的正态性前提；百分比数据在 n 小且分布明显偏斜时仍直接用均数与标准差。文中也未写统计软件与版本（PLoS ONE 通常要求）。图注的 "p,0.05" 与正文的 "p<0.05" 并存，属排版形变，但读者仍需自行判断阈值。

### 伦理与动物许可只到机构名

人体部分写 "This study was approved by the Ethics Committee of Peking University"，无批号、无脐血采集是否另经产科同意的说明；动物部分写 "All care and handling of animals were performed with the approval of Institutional Authority for Laboratory Animal Care of Peking University"，同样无批号。资助信息完整（31201019、5122022、8910026970103004），并声明资助方未参与设计，这一点值得肯定。所据文本由 PDF 抽取而来，Methods 各小节顺序被打乱（"Total DNA was isolated…" 一段插在 Introduction 与 Materials and Methods 之间），属抽取形态问题，不宜据此判断原文排版。

### 无法核实（需补充材料）

17α-satellite PCR 的系列稀释原始数据与泳道对应；三条 shRNA 与 17/KD、17/KD1 的对应关系及各自抑制效率；Table 2 与 Table 3 中 CTRL 的批次信息；流式门控策略与采集事件数；人体与动物伦理批号；原始 FCS 文件与未裁剪印迹图；Fig. 2B 右图各比较的具体 P 值与检验重数——以上均无法核实。

## 版本与同行评审状态

元数据中没有 peer_reviewed 字段，本批判因此不把"已通过同行评审"当作来自元数据的事实。所据文本是 PDF 抽取形态：含 PLOS 的 Citation、Editor、Received/Accepted/Published 日期（2013 年 1 月 22 日投稿、6 月 17 日接受、7 月 25 日发表）、Copyright、Funding 与 Competing Interests 各栏，但没有随文公开的评审意见、没有作者回复、也没有"Peer review history"链接，评审人姓名与轮次在本批判可及的文本中无法确认。正文未见预印本声明、更正（Correction）或版本更新记录；PLoS ONE 的评论栏与后续修订情况不在文本内，无法确认是否存在勘误。可以确认的只有时间线：投稿到接受约五个月，接受到发表约五周。是否经过外审、几轮、由谁审，均无法确认。

DeepSeek
