# Gremlin1 对人尿源诱导多能干细胞向内皮祖细胞分化与扩增的阶段特异性调控（*Journal of Cellular and Molecular Medicine*，2020）
证据基础：全文（*Journal of Cellular and Molecular Medicine*，2020；DOI: 10.1111/jcmm.15433，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复核性

### 用眼科生物测量仪做荧光显微成像

`MATERIALS AND METHODS` 的免疫荧光一节写 "the cells were observed by Zeiss IOL Master 700 microscope (Carl Zeiss Meditec AG)"，Ac-LDL 摄取一节写 "the uptake of Ac‐LDL was confirmed using a Zeiss IOL Master 700 microscope (Carl Zeiss Meditec AG)"。IOL Master 700 是眼科用于测量眼轴长度与角膜曲率的光学生物测量仪，没有荧光光路，也不能接培养皿做细胞成像。同一个错误型号在两处出现，说明这不是笔误而是复制粘贴的结果。它带来的后果是实质性的：读者无法知道免疫荧光图像与 Ac-LDL 摄取图像究竟是用什么设备、在什么滤片与曝光条件下采集的，而这两类图像正是本文"内皮身份"与"功能"两项主张的主要证据。

### siRNA 的浓度与序列都不成立

`MATERIALS AND METHODS` 写 "siGREM1(20μM) or siCtrl was added at day0, day2 or day5"，20 μM 是常规 siRNA 工作浓度（20 nM）的一千倍，这个量级下的脂质转染会产生明显的细胞毒性与脱靶效应。同一段给出的双链序列是 "siRNA‐GREM1 (sense) 5' CAUCGAUUUGGAUUAAGCC dTdT 3‘ (anti‐sense) 3‘ dTdT GUAGCUAAACCUAAUUCGG 5’"：正义链为 CAUCGAUUUGGAUUAAGCC，其互补反义链应为 GGCUUAAUCCAAAUCGAUG，而文中写的是 GUAGCUAAACCUAAUUCGG，与正义链并不互补，且以 3'→5' 的方式书写、方向与常规相反。作为对照，同一段给出的靶序列 "5′‐CATCGATTTGGATTAAGCC‐3′" 与正义链是一致的。也就是说，靶序列与正义链对得上，反义链对不上。对一篇以 RNAi 为核心手段的论文，这是最不该出错的地方。

### 仪器名称与试剂名称的连串错误

流式细胞仪写作 "FACS Caliber Flow Cytometer"，标准名称是 FACSCalibur；分析软件写 "Cell Quest‐Pro software"，标准名称是 CellQuest Pro。通路实验中的 "Akt inhibitor (ADJ6244, 20 μM)"，"ADJ6244" 不是任何一种常见的 Akt 抑制剂商品名，读者无法据此购置试剂。`RESULTS` 写 "BMP4 and its downstream phospharated‐smad1/5/8 were down‐regulated"，"phospharated" 应为 phosphorylated；Figure 1 图注写 "Gene expression of hPSC markers, POUSF1, NANOG and SOX2 was detected by qRT‐PCT"，"POUSF1" 应为 POU5F1，"qRT‐PCT" 应为 qRT-PCR。同一篇里还有 "1 hours"、"24 hour" 这类单复数混用。这些错误单独看都不致命，但集中出现在方法段与图注这两处最需要被照抄的位置，累积起来会让复现者不断怀疑自己是否看错。

### 重组蛋白的缩写从未定义

`RESULTS` 写 "increased from (2.42 ± 0.91)% to (9.46 ± 1.50)% at S phase in Rb‐GREM1 group"。全文没有一处定义 "Rb-GREM1" 是什么：是 recombinant protein GREM1 的缩写，还是某种融合蛋白？同一篇里既用 "recombinant protein GREM1"，也用 "Rb‐GREM1"，还用过 "GREM1 recombinant protein"，三种写法指同一件事却没有任何一处说明。在一篇讨论"浓度必须精确"的论文里，连加进去的是什么蛋白都没有说清楚，读者无法判断剂量与构型。

### 图注与正文的流式组合对不上

Figure 1 的图注写 "F, Co‐expression of CD34/VEGFR2 or CD34/CD144 for endothelial progenitors was detected by FACS"，而 `RESULTS` 正文写 "FACS analysis confirmed the success of EP differentiation, as indicated by CD34/CD31 and VEGFR2/CD144 double positive rates"。一处说测的是 CD34/VEGFR2 与 CD34/CD144，一处说是 CD34/CD31 与 VEGFR2/CD144。三对抗体组合里到底测了哪两对，读者只能猜。到 Figure 7 又变成 "CD31/34 co‐expression" 与 "VEGFR2/CD144"，写法再次不同。分化效率是全文的核心数字（24.17%、34.52% 等），而定义这个数字的标志组合在图注与正文之间游移，这让"效率"的可比性打了折扣。

### 结果段的数值缺单位

`RESULTS` 写 "Ac‐LDL positive cells were increased from (23.33 ± 1.20) to (31.00 ± 1.53), P < .05"，此处应为百分比却省去了 %；同一段的 Ki67 与细胞周期数据又带了 %（"(79.66 ± 3.79)%"）。管腔形成的数据也有符号问题："178.00 + 27.15"、"230.00 + 23.85"，"+" 显然应为 "±"。这些是排版层面的疏漏，但当读者要从文中直接摘取效应量做比较时，缺单位与错符号会造成实际困难。

### 摘要的一句话逻辑不通

摘要写 "Exogenous addition of GREM1 recombinant protein in the endothelial progenitors' expansion stage (Stage 3) promoted the expansion of hUiPSC‐EPs although the activation of VEGFR2/Akt or VEGFR2/p42/44MAPK pathway"。按语义，"although" 表示让步（"虽然……"），但作者想说的是"通过"（through）。由于这个连词，"激活 VEGFR2/Akt 通路"被写成了一个与"促进扩增"相反或至少相悖的事实，整句的因果方向被颠倒。摘要另一处 "afforded a novel strategy to improve stem cell‐based therapy for the ischaemic diseases" 中的 "afforded" 也是不常见的搭配。摘要是一篇论文被读得最多的部分，这类语法错误会直接影响理解。

### 伦理、数据与贡献声明缺失

抽取文本中没有 Ethics 声明、没有 Data Availability、没有 Author Contributions、没有 Conflict of Interest 段落，正文以 `DISCUSSION` 结束。这在本文尤其要紧：研究使用了本院"建立"的两株 hESC 系（H1、H9），以及来自尿液脱落肾上皮细胞重编程的 hUiPSC 系（由合作组提供）。hESC 的建立涉及胚胎捐赠的伦理审批与捐赠者知情同意，尿液样本的采集涉及供者同意与隐私处理，两者都需要明确的伦理声明与批号。此外，GREM1 重组蛋白与 siRNA 的供应商信息不全，也没有说明是否存在利益冲突。若这些板块在原刊中存在而被抽取遗漏，应以出版方版本为准；若确实缺失，则属于报告规范的实质缺项。

### 值得肯定的部分

方法部分在若干处写得相当具体：CHIR99021 的浓度（6 μM）、抗坏血酸的浓度（100 μg/ml）、换液节奏（Day 0 加 CHIR99021、Day 2 撤药后每日换液、Day 5 收获、Day 8 扩增结束）、抗体的稀释比（CD31 1:200、CD144 1:50、pVEGFR2 1:100）、qPCR 做两个复孔且三次独立实验、WB 上样 30 μg 等，都具备可操作性。三阶段方案本身来自该领域已被引用的方法，作者在其上做阶段拆解，思路清楚。作者还主动报告了对自己不利的补充结果（GREM1 对非内皮细胞同样促增殖，Figure S4），并在讨论中承认"非选择性促增殖"，这一点比隐去不报要好。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，非出版方 PDF 排版版，因此无页码、无期刊页眉页脚，无法凭版式判断所见是出版方定稿还是接收后未排版的稿件。正文未交代该刊的同行评审模式（开放评审、单盲或双盲），也未附评审历史或作者回复，评审过程无法核实。文中未见预印本声明、勘误或版本更新说明；考虑到本文方法段存在仪器型号与 siRNA 序列这类硬错，若后续有更正，本批判所据文本无法反映，此项无法核实。可以确认的是文章具备摘要、缩略语表、方法、结果与讨论的完整结构，并引用了补充表 S1–S3 的抗体与引物信息。

DeepSeek
