# 母婴剥夺经表观遗传编程第二击应激诱导的 Reelin 表达增强成年大鼠情境恐惧记忆（*The International Journal of Neuropsychopharmacology*，2018）
证据基础：全文（*The International Journal of Neuropsychopharmacology*，2018；DOI: 10.1093/ijnp/pyy078，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 没有 ARRIVE，也没有任何随机化、盲法与样本量依据

文章按 Background、Methods、Results、Discussion 的传统格式写成，方法齐全（Animals、MD Procedure、CFC Procedure、Cannula Implantation、Drugs、Intra‑CA1 Infusion、CA1 分离、qPCR、甲基化检测、免疫印迹、Golgi‑Cox、电生理、统计），但通读不见 ARRIVE 或任何报告清单的声明。随机化只出现一次（幼仔分配），且是"窝内分配"；行为评分、免疫印迹定量、树突棘计数是否盲法未写；样本量只有 "n=7–10 per group"、"4 to 5 slices obtained from 4 rats" 这类事后计数，没有先验估算。电量、给药、切片选择这些最容易引入偏倚的环节，全部缺少盲法交代。

### 图注与正文的显著性标注互相矛盾

Figure 2B 图注写 "\*\*P < .01 compared with the MRC+CFC group"，正文写 "t(15)=3.00, P < .05"；Figure 3B 图注写 "\*P < .05, \*\*P < .01, \*\*\*P < .001"，正文对 DNMT1 报 "t(6)=5.82, P < .05"。t=5.82、df=6 对应的是远小于 .05 的 p 值，图注与正文却给出不同的档位。Figure 5B 图注写 "\*\*\*P < .001 compared with the MRC, MD, or MRC+CFC group"，而正文中 MRC 与 MRC+CFC 的比较为 "Tukey‑t(280)=1.68, P=.63"——同一张图里既有一个三星比较，又有一组不显著的组间对比，图注未说明三星对应哪一对。读者无法从图注重建比较矩阵。

### 补充图不可见，而它们是排除混杂的关键

正文引用了 supplementary Figure 1A–G（体重、前肢抓握反射、旷场总距离与中央区比例、高架十字迷宫的开臂/闭臂进入与停留、缩足阈值），用来支持 "MD treatment had no obvious effect on somatic development, locomotion, habituation, thigmotaxis, anxiety‑like behavior, or nociception in adulthood"。这七张图是本研究的阴性对照，也是"冻结差异不是运动或痛觉差异"的唯一证据。正文末尾只有 "Supplementary data are available at International Journal of Neuropsychopharmacology online" 一句，图本身不在本批判所据文本中，因此这组关键排除性证据无法核对。

### 刺激参数在两处描述不一致

"Electrophysiological Recordings" 一段写 "LTP was induced with high‑frequency stimulation (HFS; 100 pulses at 100 Hz, 4 trains with 20‑second intertrain intervals)"，Figure 5A 图注写 "Arrow indicates 4× high‑frequency stimulation (HFS) (100 Hz, 1 second with 20‑second intervals)"，两者可勉强对应（100 个脉冲在 100 Hz 下即 1 s），但图注把 train 与 second 混用。LTP 的量化时间窗也不一致：方法写 "the average slope of the recordings over the last 30 minutes (90 sweeps)"，Figure 5B 图注写 "150–180 min after HFS vs baseline"，方法中没有任何一句说明记录持续到刺激后 180 min。对一项以 LTP 幅度为核心结局的研究，量化窗必须可复现，否则 123% 与 199% 这类数字无法与其他实验室比较。

### 摘要覆盖的范围大于实际做过的实验

摘要 Methods 写 "Long‑term potentiation, dendritic spine density, DNA methyltransferase mRNA, Reelin gene methylation, and Reelin protein expression in the hippocampal CA1 were measured"，Results 写 "maternal deprivation decreased DNA methyltransferase mRNA and Reelin gene methylation in the hippocampal CA1 on postnatal days 22 and 90"。实际 DNMT mRNA 只在 PND 22 测（"RNA extraction was conducted on CA1 tissue from rats that were killed on PND 22"），PND 90 没有 DNMT 数据。摘要把两个时点并置，读者会以为 DNMT 的下降持续到成年。同样，摘要说 "Zebularine pretreatment led to an enhancement of contextual fear memory"，未提这些动物全部是 MRC 鼠，读者自然会把药理学结果理解为在 MD 模型上的干预。

### 术语、单位与句式

缩写首次出现基本都有展开（ELS、MD、MRC、CFC、LTP、DNMT、fEPSP），这一点合格。但仍有几处影响阅读准确性：药物浓度以 ng/mL 与 μg/mL 给出，而脑内微量注射通常应以每侧质量或摩尔浓度表述，读者无法把 600 ng/mL 换算成注射到 CA1 的实际剂量；"methylation index (%)" 从未给公式，只在 Figure 3A 图注写 "Primer sets ... were designed to amplify the target region within a CpG island located in the Reelin gene"，未说明该 CpG 岛含多少个可测位点；"LSD‑t(13)"、"Tukey‑t(280)" 把事后检验的统计量与检验名混写，读者无法判断自由度归属。句式上，讨论多处把假说写成事实（"there might be a DNA demethylase regulated by MD in the hippocampal CA1" 之后直接列举 MBD2 与 Gadd45b 两条候选），而这两者在本文中均未测量，属于超出数据的延伸。

### 结构上的重复与遗漏

"Supplementary Material" 标题在正文中出现两次，一次在结论之后、一次在 "Funding" 之后；"Statement of Interest" 只有 "None" 一词，未说明是否与制药企业存在关系。方法部分没有独立的"实验设计"或"分组"小节，读者需要从 MD Procedure、CFC Procedure、Intra‑CA1 Infusion 三处拼出总共几个组、每组多少只动物；这直接导致前述 n 与自由度难以核对。讨论对同一结论（"Reelin 低甲基化导致恐惧记忆增强"）在四段内重复表述三次，而对与自身前作方向相反这一最需要讨论的分歧只给了一句推测。

### 数据可得性与伦理表述

可复现性方面有加分项：Reelin 非甲基化与甲基化两套引物序列完整给出（含 5′→3′ 序列）、抗体货号（MAB5364）与稀释比、Golgi 试剂盒型号（GMS80020.2. vA）、电生理 ACSF 离子浓度逐项列出、切片厚度与刺激电极位置均有交代。不足之处：Reelin 甲基化只报 "methylation index (%)"，未给计算公式与所覆盖 CpG 位点数；Figure 3A 图注只说 "All base pair (bp) annotations are relative to the start of the promoter"，没有给出区域坐标；无数据可得性声明、无原始数据或代码；伦理只写 "approved by the Institutional Animal Care and Use Committee of the Zhongshan School of Medicine, Sun Yat‑sen University"，无批号；资助给了三个国家自然科学基金编号（81273350、81471829、81530061），"Statement of Interest" 写 "None"，但没有作者贡献说明。

## 版本与同行评审状态

本文在元数据中没有 peer_reviewed 记录，无法据此确认是否经过同行评审。所据文本为 PMC 正文 HTML，而非出版方 PDF 排版版，因此没有页码与期刊页眉页脚，也无法由版式判断其为出版方定稿还是接收稿。正文未交代期刊采用开放评审、单盲还是其他形式，也未提及预印本。全文未见勘误、更正或版本更新说明；是否存在后续更正或补充材料修订，本批判无法核实。补充图不在文本内，无法通过版本信息确认其内容。

DeepSeek
