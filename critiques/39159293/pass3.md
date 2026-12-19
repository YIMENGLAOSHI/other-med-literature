# 人参皂苷 Rg3 经 GRB2 恢复线粒体心磷脂稳态以预防帕金森病（*Advanced Science*，2024）
证据基础：全文（*Advanced Science*，2024；DOI: 10.1002/advs.202403058）

## 第三遍：写作、报告规范与可复现性

### 数据可得性声明把读者带到了一句话

Data Availability Statement 全文只有一句："The data that support the findings of this study are available in the supplementary material of this article." 图注则写 "Source data are provided in the Source Data file." 两句话合起来仍不覆盖本文最关键的三类原始数据：LiP-SMap 的质谱原始文件（应入 PRIDE/ProteomeXchange）、脂质组学的原始谱图与心磷脂分子种定量表、以及全部未裁剪的免疫印迹与共聚焦原始图。线虫寿命、行为学轨迹、流式（Annexin V–CL 外化）的原始文件同样未见。对一篇以"化合物直接靶点"为核心主张的论文，靶点鉴定的原始质谱不可得，等于第三方无法复算那 1448 个蛋白与 13 个候选。

### 动物伦理批号与作者单位的对应关系需要说明

Ethics Approval 写 "approved by the Institutional Animal Care and Use Committee of China Pharmaceutical University (Ethical approval number: 2023-05-022)"，而本文署名单位为北京大学基础医学院医学生物信息学系。动物实验在中国药科大学完成本身完全正常（合作研究常见），但正文没有交代实验地点、饲养设施与承担单位，读者无法判断该批号覆盖的是哪一批实验、哪个物种、哪个时间窗。文中还使用了秀丽隐杆线虫（N2、BZ555、NL5901、SJ4100）与 AAV5 注射，线虫实验是否在同一伦理框架内也未有说明。

### 人源 iPSC 的伦理与知情同意整段缺失

UC017 与 SPD501 两株 iPSC 来源的多巴胺能神经元，是全篇唯一的人源材料。正文只在 Results 提到"derived from a healthy donor (UC017) and a patient with sporadic PD (SPD501)"并附一条文献引用，Methods 的 iPSC 分化一节只写培养基与因子，没有写细胞系来源机构、供者知情同意、伦理批号、是否经过重编程整合检测或核型鉴定。按照干细胞研究的通行报告要求（ISSCR 指南与期刊政策），这四项属于必须披露项。它们缺失使读者无法判断这两株细胞是否可以合法、可重复地获得。

### ARRIVE 的关键条目成组缺席

按 ARRIVE 2.0 对照：随机化有（"randomly grouped through the implementation of a method based on a random number table"）；盲法无（全篇无 blind 相关表述，而开野、爬杆、转棒三项都是人工计时或人工判读）；样本量依据无；排除标准与安乐死标准无；饲养环境给了温度、光周期与自由进食，但未给笼位密度、 enrichment、健康监测。图 6 的 TH⁺ 计数由显微镜下人工完成，未提盲法，这是行为学与病理学同时缺乏盲法的一篇。

### n 的写法在同一张图内互相矛盾

Figure 1 的图注对同一批细胞给出三种口径：b、d、e、h、i 为 "three independent experiments"，c 为 "five independent experiments"，l 又回到 "three"；Figure 6 则是行为学 n = 10 mice、免疫组化 n = 3 mice、组织 Western/CL "three independent experiments"三种并列。补充图（Figure S2–S13）绝大多数面板根本没有标 n，只在正文写"三项独立实验"。对读者而言，最需要知道的"这只小鼠算一个 n 还是一片胶算一个 n"始终没有答案，而这直接决定了 Figure 6i 的 CL 差异是否具有统计意义。

### 统计报告只有星号，没有效应量与区间

全文没有一处给出精确 P 值、效应量（Cohen's d、η²）或置信区间，所有比较以 *、**、***、**** 呈现。对 n = 3 的细胞实验，星号几乎不携带信息：在 SEM 归一化的图上，一个 15% 的差异即可标三星。Figure 3i–k 的"5-fold increase"与 Figure 6c 的"total distance"都没有给原始尺度。图注虽然逐一标了检验方法（这一点比多数论文规范），但检验前提（正态性、方差齐性）与多重比较的家族定义未交代。

### 术语与软件在正文内部不一致

同一蛋白在不同位置写作 GRB2/grb2、CRLS1/Crls1/Crls-1、EVI1/Evi1，小鼠基因与人类基因的命名规则没有区分；MPP⁺ 被写成 "mpp+"；"TRKA1" 出现在 Figure S6d 的叙述里，而全篇其余位置为 TRKA。分子对接的软件在 Methods 写 "Discovery Studio 3.0 … LibDock protocol"，在 Results 写 "Molecular docking of Rg3 onto GRB2 (PDB: 1CJ1) was executed using the Autodock software"，两处指向不同程序与不同算法，读者无法复现对接参数。此外，讨论中两处关键结论以 "data not shown" 交代（内质网 UPR 与热休克反应无影响、hsp-6 敲低后保护消失），这两条恰是"选择性激活 mitoUPR"这一说法的支撑，却没有任何图或数值。

### 补充材料的编号体系可用性差

正文对补充材料的引用密集到 Figure S13、Table S11，但主文没有一张补充材料清单，读者必须逐条翻检；Table S1（LiP-SMap 全表）、Table S9（SPR 筛出的 11 个化合物 KD）承载了筛选与靶点两部分的核心结果，却全部置于补充材料。以本文的结论强度而言，至少 Table S1 的完整蛋白列表与 Figure S2 的初筛原始读数应随主文呈现。

## 版本与同行评审状态

本文本取自 PMC 全文 HTML，对应 *Advanced Science* 的在线版本（DOI: 10.1002/advs.202403058），Wiley 版式特征（"Supporting Information"分节、Figure S 编号体系）完整。文本中参考文献编号被抽取为空方括号，属 HTML 转换形态问题，不应据此判断原文引用缺失。评审历史、审稿轮次、审稿人身份与编辑决定信均不在文本内，无法核实；*Advanced Science* 是否公开评审文件，本批判亦无法从文本判断。是否为预印本、是否存在更正（Correction）或关注声明，文本中没有任何记录，无法核实。可以确认的只有：文章含 Conflict of Interest（声明无利益冲突）、Author Contributions、Data Availability Statement 三项，且未出现期刊分区或影响因子信息。

DeepSeek
