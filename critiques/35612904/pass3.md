# 伏隔核 Tet3 缺失增强小鼠恐惧泛化与焦虑样行为（*Brain pathology*，2022）
证据基础：全文（*Brain pathology*，2022；DOI: 10.1111/bpa.13080，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 正文精确到 panel 字母，图注却只给一个区间，读者无法逐条核对

`RESULTS` 描述旷场时写"knockdown of TET3 did not alter the total movement distances of mice (Figure 3A,B,E) but induced anxiety-like behavior as the central activity time and distance decreased (Figure 3A,C,D)"。Fig. 3 的图注对应的却是"（A−E）Open filed test shows the central distance, total distance, central time, and rearing events"，没有说明哪一格是哪一个指标。于是正文里的 B、C、D、E 四个字母在图注中无对应项，读者无法确认"总距离不变"指的是 B 还是 E。

同类错位不止一处。"TET3 expression was reduced by 50% ... (Figure 1E)"指向的是注射位点的荧光显微图，而 TET3 阳性的定量在 Fig. 1F″；"whereas TET1 and 2 were unaffected (Figure 1F,G′)"把免疫荧光图与 Western 定量图混在一起引用；Fig. 4A 被用来支撑 5hmC/5mC 的测定，而方法段给的试剂是 hMeDIP 与 MethylFlash 两套盒，图注只写"Enzyme‐linked immunosorbent assay"。三处都是同一类失误：文字与图之间没有逐格对齐。

### 关键参数只出现在结果里，方法段没有

`Behavior test` 一节描述恐惧条件化时只写"a 1‐s scrambled foot shock (US)"，没有电流强度。三档强度（"weak shock (0.4 mA)"、"moderate shock (0.8 mA)"、"strong shock (1.2 mA)"）第一次出现在 `RESULTS` 里，读者读完方法也无法复制这个范式。

同样缺席的还有：shock 的施加方式（恒定电流还是恒定电压、是否扫掠）、动物的分组方式与随机化单位（只有一句"subjects were randomly selected from different littermates"，语义指向窝别而非处理分配）、每笼动物数、行为测试的时段（光照周期的哪个相位）、测试房间的照度与背景噪声、以及实验者是否知道分组。这些不是苛求细节：恐惧条件化对背景线索、时段与操作者极其敏感，缺一项就意味着另一实验室无法重复。

Golgi 与电镜的参数倒是写得很细（浸渍液更换、Apotome 与 Tecnai 的放大倍数、PSD 厚度按"膜厚除以长度"计算），说明作者有能力写方法；缺的恰恰是最影响结论的那几项。

### "deficiency""absence""lack""knockdown"四个词在同一篇里指同一个操作

标题用 deficiency，摘要用 knockdown 与 a lack，`RESULTS` 用 knockdown，讨论用 the absence。四个词在遗传学里的含义不同：deficiency 与 absence 通常指基因敲除或功能完全丧失，knockdown 指表达下调。本文实际做的是 AAV 介导的 shRNA 敲低，测到的残余表达仍有约一半（"reduced by 50%"）。

同一个漂移出现在动词上。Fig. 8 的标题是"Overexpression TET3 in NAc reverses fear memory generalization and anxiety‐like behaviors with increased spine density"，正文对应句是"OE-Tet3 mice showed antifear generalization with the moderate shock"。reverses 预设了一个被逆转的既有状态，而这一组动物从未被敲低。

还有一处命名问题。1,5-isoquinolinediol 在文中被称为"a demethyltransferase inhibitor"与"TET-inhibitor"，Fig. 2K 的图注写"Intraperitoneal injection of TET-inhibitor 1,5-isoquinolinediol"。这个化合物并不特异地作用于 TET 家族，"TET-inhibitor"这个简称把一个广谱工具写成了靶向药物；读者若按此简称去理解 Fig. 2L、2M 的结果，会高估药理特异性。

### 报告规范：ARRIVE 未声明，伦理只有单位名没有批号

`Animals` 写"approved by the Ethics Committee of Sun Yat‐sen University School of Medicine, Sun Yat‐sen University"，没有批准编号，没有批准日期。ARRIVE 指南要求的项目里，本文缺样本量估算依据（每个行为实验 8 至 16 只不等，没有先验计算）、缺排除标准（行为学各测试人数不同、14 天时间点少两只，均无说明）、缺血盲法交代（唯一的盲法线索是电镜测量那句"Two investigators proceeded with all the measurements independently"，这属于独立测量而非盲法判读）。

`AUTHOR CONTRIBUTIONS` 与 `CONFLICT OF INTEREST` 两节写得规范：九位作者的分工具体到"performed the experiments""analyzed the data""conceived and planned the project"，利益冲突为无。这两节是本篇报告质量最好的部分。

### 数据可得性等于没有，测序数据没有登记号

`DATA AVAILABILITY STATEMENT` 只有一句"The data that support the findings of this study are available from the corresponding author upon reasonable request."。这句话在 2022 年的 *Brain pathology* 里已经属于弱声明，而对一篇报告了 RNA-seq（8772 个差异转录本、52 个展示基因、GO 与 KEGG 富集）的论文，它意味着读者永远无法重算这些数字：没有 GEO 或 SRA 编号，没有比对与定量的流程参数，没有差异分析的软件与版本。

支撑材料清单是本篇可复现性的另一个空洞。正文把统计检验的细节推给了"Test details are described in figure captions and Table S3"，把抗体清单推给 Table S1，把引物推给 Table S2，把 TET3 与 NeuN 共标推给 Figure S1，把 shRNA 筛选推给 Figure S2，把热图推给 Figure S3，把 GO 的另一组结果推给 Figure S4、S5，把蛋白验证推给 Figure S6，把突触密度推给 Figure S7，把 CD39 抑制剂后的棘密度推给 Figure S8。也就是说，本文最关键的九项证据全部落在正文之外，而所据文本没有附带这些文件。孤立刻判断，任何一项都无法核对。

### 体例层面的疏漏成串，说明校对没有做过一遍

单位混用：旷场与电镜用微米（"Scale bars = 200 μm"），高架十字写"lifting 4 ft off the ground"，同一篇里英尺与微米并存。体积写法不一致："1 mm3 pieces"与"approximately 1 mm3"共用数字与上标混排，"42.5 μm2"同样如此。

拼写与术语错误至少六处："β‐tublin"应为 β-tubulin；"Illumina Hisqe platform"应为 HiSeq；"ANOVA followed by Turkey test"应为 Tukey；"Neun+ neurons"应为 NeuN；"the open filed test"应为 open field；"Consist with the Golgi‐staining data"应为 Consistent。这些错误分散在方法、结果与图注里，不影响结论，但它们与前述图号错位、参数缺失一起，构成了一个可读的信号：这篇稿件在接收前没有经过一次系统的校读。

行文里还反复出现临床病历式表达"status post"（"Status post 24 h on Day 2"、"status post‐RNA isolation"、"Status post the resection of brain tissues"），在实验报告里读起来突兀，也使时间关系变得含糊。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法据版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段；正文未附审稿历史、评审报告或编辑姓名，*Brain pathology* 采用的是常规匿名评审还是其他模式，在本文文本中查不到交代。是否存在预印本、勘误、更正或版本更新，正文一字未提，也没有指向补充材料的有效链接。可确认的是 DOI 10.1111/bpa.13080、伦理审查单位为中山大学中山医学院（无批号）、以及 Table S1–S3 与 Figure S1–S8 的存在；其余版本信息无法核实。

DeepSeek
