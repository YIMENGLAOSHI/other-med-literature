# 恩度与顺铂同时及序贯联合治疗对小鼠胃癌腹膜转移模型的影响（*Gastroenterology Research and Practice*，2017）
证据基础：全文（*Gastroenterology Research and Practice*，2017；DOI: 10.1155/2017/2920384，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 图注与正文逐字重复，且几乎不承载信息

五张图的图注在抽取文本中各出现两次，一次以"[图注]"开头，紧随其后的段落与前一句完全相同。内容层面，Figure 1 的图注是"The differences in weight changes in nude mice among the four treatment groups as presented by the repeated measures process of the general linear model"——这句话描述的是统计方法，不是图里画了什么；Figure 2 的图注只有"Photons analysis of the four experimental groups"；Figure 3 的图注是"Photons analysis of the experimental groups by repeated measures process of the general linear model"。

五张图里只有 Figure 5 的图注写了误差棒含义（"mean ± SD"）。其余四张既没有 n，也没有说明误差棒是 SD 还是 SEM，更没有标注用了哪种检验。对一组以"IVIS 比传统指标更有用"为核心主张的数据，图注不写 n 与误差定义，等于让读者无法判断差异是否超出测量噪声。

### 讨论里有一段整句重复，还带着自相矛盾的解剖词

`## 4. Discussion` 的同一段内，"Compared with orthotopic transplantation models, NUGC-4-Luc peritoneal subcutaneous implants have been reported to better simulate the transfer process in the body and the biological behavior of peritoneal metastasis [ 30 ]."这句话一字不差地出现了两次，中间只隔了几句关于荧光素酶发光原理的说明。

更值得注意的是这个词组本身："peritoneal subcutaneous implants"。腹膜腔与皮下是两个不同的解剖部位，一个移植物不可能同时是"腹膜"与"皮下"的。从上下文看，作者想说的是"腹腔种植"（peritoneal implantation）或"皮下种植"（subcutaneous implantation）之一，两者在模拟腹膜转移的能力上差别很大——皮下种植恰恰不模拟腹膜播散。这一处用词混乱直接影响模型效度的表述。

### 章节结构与期刊体例不对齐

正文的编号是 `## 1. Introduction`、`## 2. Materials and Methods`（2.1–2.5）、`## 3. Results`（3.1–3.4）、`## 4. Discussion`，之后直接是 `## Competing Interests` 与 `## References`，没有 `## 5. Conclusions`。结论被塞进讨论末段的同一段里，与"局限"混在一起（"In conclusion, we established... There are some limitations to the present study..."）。这让读者很难分辨哪些句子是结论、哪些是自我限定。

同段还有一处句子功能错位："It has been suggested that molecular markers can be used to forecast peritoneal vascular endothelial changes, and functional imaging can be used to monitor the number of cancer cells and guide the rational choice of drugs, as well as the timing of administration."这是对未来研究的展望，却放在"我们建立了模型"的结论句之后，与本文的实际发现没有对应。

### 细胞与试剂的来源写了，鉴定没写

`## 2.1. Cell Line and Animals` 写"Human gastric adenocarcinoma cell line NUGC-4 was obtained from Japan RIKEN BioResource (Tokyo, Japan). A luciferase-expressing human gastric cancer cell line, NUGC-4-Luc, was established by GenScript Co., Ltd. (Nanjing, China)."来源交代清楚，但缺少三样可复现性要素：细胞系的短串联重复序列（STR）鉴定、支原体检测、以及 NUGC-4-Luc 的荧光素酶表达稳定性验证（传代多少代后仍稳定）。`## 2.2.` 又称其为"stable integrated luciferase gastric undifferentiated NUGC-4-Luc cell lines"，"undifferentiated"一词在此没有定义。

培养基的写法也不统一：`## 2.1.` 写"RPMI-1640 medium"，`## 2.2.` 写"RPMI1640 medium + 10% FBS + 1% P/S"；`## 2.1.` 一句之内两次出现"at 37°C"（"Cells were maintained at 37°C in RPMI-1640 medium... supplemented with 10% fetal bovine serum at 37°C in a humidified atmosphere"）。

### 引用与伦理、资助、数据可得性

`## 2.2.` 给对照组标注"[ 10 , 22 ]"：文献 10 是 Ma 等关于恩度抑制恶性胸腔积液血管与淋巴管生成的研究，文献 22 是 Fang 等关于"recombinant human endostatin adenovirus in a mouse model of malignant pleural effusion"的研究。用这两条支撑"50 μ L of normal saline at days 1–7"这一对照处理，属于引用与内容不相干。

`## 2.1.` 写"The study protocol was approved by the local Institutional Review Board, and animal experiments were conducted in accordance with the guideline of the local Institutional Animal Care and Use Committee, which has been accredited by the Association for Assessment and Accreditation of Laboratory Animal Care International."——没有伦理批号、没有动物实验许可证号、没有实验动物使用数量与 3R 原则的说明，全文也未声明遵循 ARRIVE。全文没有资助声明，没有作者贡献，没有数据可得性声明，只有一句 `## Competing Interests`。

### 讨论的篇幅花在与本文结果无关的内容上

`## 3. Results` 四个小节合起来只占两三页，而 `## 4. Discussion` 长达其两倍以上，其中相当篇幅与本文结果无关：一段讲绿色/红色荧光蛋白（GFP/RFP）的适用场景并引 [ 26 – 29 ] 四篇荧光成像文献，一段讲荧光素酶与 GFP 的发射波长差异，一段重复解释荧光素酶基因整合与发光线性关系。这些是背景知识，放在引言里更合适。

与之相对，结果部分对三个终点的描述各只有两三句，既没有给每组的中位数与四分位，也没有给任何一张汇总表。全文没有表格，所有数字都散在正文句子里（"group 4 (4.87 ± 0.45) > group 1 (3.1 ± 0.53) > group 2 (2.0 ± 0.08) > group 3 (1.8 ± 0.16)"）。这种"讨论长、结果短、无表格"的结构，使得读者必须自己在句子间拼出数据，也让三处互相矛盾的结果方向更难被发现。

### 无法核实（需补充材料）

细胞系的 STR 鉴定与支原体检测；NUGC-4-Luc 荧光素酶表达的传代稳定性；动物伦理批号与许可证号；随机化与盲法细节；每组进入统计的实际动物数；图注中误差棒的定义；IVIS 光子数与细胞数的标准曲线；是否存在补充材料；资助来源；作者贡献——正文与可见材料均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 `peer_reviewed` 记录；所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，无页码与期刊页眉页脚，无法从版式判断其为定稿还是接收稿。正文未交代期刊的同行评审模式，文末只有 `## Competing Interests` 一句声明，没有致谢审稿人的内容。文本中未见预印本编号、勘误或更正说明；这是一篇 2017 年的动物实验论文，是否在后续版本中更正过"intrapleural"与"MPE"等错误，无法从这份 HTML 判断。ARRIVE 清单是否随投稿提交，同样无法核实。

DeepSeek
