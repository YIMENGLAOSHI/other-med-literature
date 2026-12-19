# TRIM28 在肿瘤细胞中转录后调控癌睾抗原 MAGEC2 的表达（*BMC Cancer*，2018）
证据基础：全文（*BMC Cancer*，2018；DOI: 10.1186/s12885-018-4844-1）

## 第三遍：写作、报告规范与可复现性

### 26/53 写成 42.4%，一处可以当场算出来的算术错误

Results 写 "MAGEC2 was detectable in 26/53 (42.4%) cases"。26 除以 53 等于 49.1%，不是 42.4%；42.4% 对应的分子约为 22.5，无法由整数例数得到。这个百分数是后文"26 例阳性样本内做相关"的唯一入口，也是读者判断该癌种阳性率的第一手数字。同类问题还有摘要中 "p = 0.0011" 与正文完全一致的重复引用，却始终没有给出样本量。数字层面的这类偏差不会被同行评审常规拦下，但会直接影响读者对该队列规模的估计。同一段还写 TRIM28 "was observed in almost all tumor samples"，也没有给确切的例数，"almost all" 在 53 例的队列里可能是 50 例，也可能是 53 例，而这决定了后续相关分析中 TRIM28 变量的实际变异范围。若 53 例中有 52 例 TRIM28 阳性，那么这个变量几乎是常数，与之相关的任何系数都缺乏解释空间。

### 抗体表与正文对 TRIM28 来源的记载不一致

Antibodies 一节列出两个 TRIM28 抗体："anti-TRIM28 (#4124, CST, USA; MB0014, Bioworld)"；而 Immunohistochemistry 一节只写 "Sections were incubated with anti-MAGEC2 or anti-TRIM28 antibodies (CST)"，未说明用的是哪一个、稀释比多少、两种抗体是否在不同实验类型中分工。免疫印迹部分（Fig. 1–5）也没有标注每条膜用的是哪个克隆。抗 MAGEC2 抗体则只以 "provided by Prof. Boquan Jin" 与 ref 33 交代，没有货号、没有批号、没有验证图。抗体是本文全部结论的读出装置，其身份与批间一致性应当逐图交代。更值得注意的是 anti-MAGEC2 的来源被处理成一句致谢式的说明，而它是本文最关键的试剂：MAGEC2 与 MAGEC1、MAGEC3 在序列上高度相似，若单抗有交叉反应，Fig. 2c 与 2d 的"家族特异性"整组结论都要重估。作者可用的证据其实已有：MAGEC2 敲除细胞（ref 36）在敲除前后的印迹就是最直接的抗体特异性证明，本文没有把它放进 Fig. 1 或补充图。

### 内参与拼写的不统一，直接影响跨图比较

Fig. 2 用 GAPDH 作为内参，Additional file 4 的 Figure S4 改用 β-actin，Fig. 1 的图注则完全未提内参。跨图的相对量因此不能在同一个标尺上比较，而作者恰恰用"Fig. 2a 与 Fig. 2b 的下降幅度"来支持"两种细胞一致"。拼写层面有三处可核：讨论中 "whether TRIM28 expression is regulated by MACEC2 expression"（应为 MAGEC2）、Methods 中 "All siRNA oligonulciotides were purchased from Ribobio"（应为 oligonucleotides）、显微成像设备写作 "Olymus CX31 digital microscope"（应为 Olympus）。这些不影响结论，但说明校样环节的核对强度有限。另有一处溶剂信息的不一致：Fig. 5a 与 5c 的图注把对照写作 "vehicle (DMSO)"，而正文从未说明 MG132、PS-341 与氯喹的储备液用什么溶剂配制、终浓度下 DMSO 占比多少，读者无法判断"vehicle"是否与药物组完全匹配。方法里同时给出 MG132 与氯喹均为 20 μM，却把两者归入"PBS 对照"的处理语境，溶剂与稀释步骤仍缺一环。

### 数据可得性停在"向通讯作者索取"

Availability of data and materials 全文一句："The datasets used during the current study are available from the corresponding author on reasonable request." 对一篇以免疫印迹为主要证据的文章，最需要公开的是未裁剪的原始膜图、每次重复的条带定量值、以及 53 例的 H-score 原始评分表。三者都没有随文提供，也没有存放在任何公共仓库。四个补充图只有 JPG 缩略图（连同文件大小一起标注，如 "JPG 59 kb"），没有原始数据文件。读者若想复核 Fig. 2a 中"dramatic decrease"的幅度，只能依赖作者的口头答复。BMC 系列在 2018 年已鼓励将印迹原图作为补充材料，本文没有采用这一选项。同样是 BMC Cancer，同期不少论文把未裁剪膜图作为 Additional file 提交，本文的四个补充文件全部是数据图，没有一张原始膜。

### 图注对关键时间线的交代不完整

Fig. 3a 的图注给了 "TRIM28 specific siRNAs or control (si-NC) were transfected into A549 cells for 12 h, followed by adding 5-aza (10 μM) for 4 days"，但未说明总培养时长、5-aza 是否换液补加、以及收样时是否复测 TRIM28 敲低效率。Fig. 5a 与 5c 的时间线同样只有"转染 24 h 后加药"，没有给转染效率与细胞密度。图注的职责是让读者不看正文也能重做该面板，这几处都还差一步。相对较好的是 Fig. 4a 给了放大倍数与标尺（"Scale (left, 200×), 50 μm; Scale (right, 400×), 20 μm"），这是本文图注里最规范的一条。Fig. 1a 与 1b 的图注写了上样量与 "1 × 108" 细胞数，却没有交代裂解缓冲液的体积与抗体的用量，按图注无法直接照做。方法一节给了 IP 缓冲液的完整配方（50 mM Tris-HCl pH 7.5、150 mM NaCl、1 mM EDTA、0.5% NP-40），这部分是合格的。显微成像只给了显微镜型号，没有给相机的曝光与白平衡设置，而 Fig. 4a 的"阳性 vs 阴性"判定依赖染色深浅的目视比较。

### 伦理、知情同意与作者贡献的表述基本齐备

Ethics approval 一节写 "All the samples were collected with patient's informed consent after approval from the Ethics Review Committee of Peking University of Health Science Center"，并另注 "No ethics approval was required for the use of human cell lines in this study"；Consent for publication 与 Competing interests 都有明确声明；Author contributions 逐一列出构思、实验、分析、写作的分工，且标明前三位作者同等贡献。相对欠缺的是细胞鉴定：Methods 只说 "routinely checked for mycoplasma contamination"，没有 STR 图谱、没有传代代数上限，而 A375、Hs 695 T、AsPC1、A549 四株细胞承担了全部结论。此外，编号为 "3111C0001CCC000214" 与 "3111C0001CCC000002" 的两株细胞来自国家细胞资源共享平台，货号写法与该平台的目录格式一致，可以核对；Hs 695 T 来自商业供应商 Cobioer（CBP60320），却没有任何鉴定记录。伦理侧另有一处小瑕疵：样本取自北京大学人民医院行肝切除的患者，批准机构写的是北京大学医学部伦理委员会，两个机构的对应关系未加说明。

### 45 条参考文献完整，但正文的引用密度前后不均

References 从 1 到 45，格式统一、卷期页码齐全，所据文本中可读，这是本批次中少数可以直接核对文献表的一篇。分布上却不均衡：Background 用了 ref 1–32 共三十余条，Results 一节几乎没有引用，Discussion 用 ref 39–45 收束。结果是"哪些结果属于本文新发现、哪些属于对既有结论的复述"这一界线，主要靠作者的行文语气而不是引用位置来划分。例如 "TRIM28, as a RING domain protein, has been reported to act as an E3 ubiquitin ligase" 有引用，而紧接其后的机制推断没有。文献表的可读性本身值得肯定：所据文本中 45 条全部带有卷期页码与 DOI 的前置信息格式（BMC 惯例为作者、题名、刊名、年、卷、页），这在四篇里是唯一可以直接逐条核对的。真正缺的是一次系统的"本文结果 vs 已发表结果"对照表。

### 无法核实（需补充材料）

26/53 与 42.4% 之间差值的来源；两种 TRIM28 抗体在各图中的分工与稀释比；抗 MAGEC2 单抗的批号与特异性验证；免疫印迹的原始膜图与条带定量表；53 例 H-score 的逐例评分；实时 PCR 的引物效率与 Ct 值；细胞系的 STR 图谱与传代代数；5-aza 处理第 4 天时 TRIM28 的残余表达——所据文本与四个补充图均未提供，本批判无法核实。

## 版本与同行评审状态

元数据没有 peer_reviewed 字段，本文是否经过同行评审不能当作来自元数据的事实。所据文本是出版方 PDF 的抽取形态，保留了期刊版式痕迹（页眉 "Song et al. BMC Cancer (2018) 18:971"、页码 "Page 2 of 10" 至 "Page 10 of 10"、页脚 CC BY 4.0 声明），结构为：摘要（含 Background/Methods/Results/Conclusions 四段式）、Background、Methods（含 Statistical analyses）、Results 五个小节、Discussion、Conclusions、Additional files 四项、Funding、Availability of data and materials、Authors' contributions、Ethics approval and consent to participate、Consent for publication、Competing interests、Publisher's Note、45 条参考文献。可确认的稿件信息只有时间线 "Received: 9 February 2018 Accepted: 21 September 2018"，从投稿到接受约七个半月，但文本中没有 "Reviewed by"、没有评审人姓名、没有评审报告、也没有 "Peer review information" 之类的栏目。BMC 系列在 2018 年尚未普遍随文公开评审历史，因此评审形式（单盲、双盲或开放评审）无法确认；文中也没有预印本平台标识，也没有勘误、更正或撤稿声明。是否存在预印本版本或后续更正，本批判无法确认。

DeepSeek
