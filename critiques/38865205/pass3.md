# 模拟尼帕病毒生命周期的新型转录复制competent病毒样颗粒系统（*Emerging Microbes & Infections*，2024）
证据基础：全文（*Emerging Microbes & Infections*，2024；DOI: 10.1080/22221751.2024.2356144，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 上标丢失使几处关键数值无法判读

正文写"The number of viral RNA copies in lung decreased from 102.70 ± 0.36 copies/20 ng RNA at 1 d postinfection to 101.95 ± 0.11 copies/20 ng RNA at 3 days postinfection"。如果这是"102.70 与 101.95 个拷贝"，那么 3 天时剩下不足 2 个拷贝、却仍有 ±0.11 的标准误，在数学上说不通；合理的读法是 10^2.70 与 10^1.95（即约 501 与 89 拷贝）。同一节还有"no syncytium and only very weak reporter signal were detected in control cells (RLU ≈ 102)"，这里的"102"同样应当是 10^2。这类上标丢失在 PDF 转文本时常见，但本文至少有四处受影响，而它们都是用来论证"载量下降 5 倍以上""对照信号极低"的关键数字。读者无法从文本判断该按哪种读法理解，这属于报告层面的实质缺陷。

### 图注只给"N = 3"，不说是一次实验的三个复孔还是三次独立实验

Fig 2C、Fig 5、Fig 6、Fig 7 的图注统一以"N = 3. Error bars indicate SEM. ... Significance assessed by student's t-test"结尾。N = 3 在细胞实验里可能指同一块板上的三个复孔（技术重复），也可能指三次不同日期的独立实验（生物学重复）；两者的统计含义完全不同，前者不能用于推断重复性。本文没有任何一处说明这一点，也没有在方法里写"each experiment was repeated three times"或类似表述。对一篇以"系统可靠"为核心卖点的文章，这处模糊直接削弱了"stable""reliable"这两个词。

### 动物实验缺 ARRIVE 要求的多项内容

`Hamster experiments` 一节给出了品系、性别、周龄、供应商、每组的 12 只、接种剂量与途径、以及"serially euthanized with isoflurane vapour"。缺的是：动物如何分配到两组（是否随机、用什么方法）、观察者是否知道分组（盲法）、有无预设的排除标准与安乐死终点（"clinical symptoms"具体指什么、达到什么程度终止）、以及样本量 12 只的依据。`Ethical statement` 给出了批准机构与编号（Animal Care and Welfare Committee of Institute of Zoology, Guangdong Academy of Science，GIZ20240313），这一点是规范的；但伦理批准不能替代实验设计的报告。

### 摘要的三处表述与正文有细微出入

摘要写"trVLP-NiV lacking N, P, and L genes"，而 Fig 1A 的描述是"the coding sequence (CDS) of N gene was substituted by that of RLuc gene, and P and L genes were excised"——N 并非"缺失"，而是编码区被报告基因替换、UTR 保留。这个区别在方法学上有意义（UTR 参与复制与包装信号），摘要的写法会让读者以为 N 的 UTR 也一并删除。摘要还写"stable genetic characteristics"与"favourable safety profile"，而正文对应的证据分别是 5 代与 Sanger 共识序列、以及一组只与 DMEM 比较的仓鼠实验（见第二遍）。第三处是摘要的"identified tunicamycin as a potential anti-NiV compound"，正文给出的 IC50/CC50 是 1.02 与 107.00 μg/mL，但初筛只在单个浓度、单个孔里完成，摘要没有体现这一层。

### 数据可得性完全缺席，质粒与序列没有公开渠道

全文没有 Data Availability 段落。本文的核心材料是四套质粒（pNiV-MG-RLuc、pCAGGS-NiV-N/P/L）与一株 P5 传代后的 MG 序列，这些都是其他实验室复现该系统所必需的；文中只给出参考基因组编号 AY029767 与补充表 1 的引物，没有任何质粒提交（如 Addgene）或测序数据的登录号。对一篇明确以"convenient and versatile molecular tool"自我定位的文章，工具本身不可获得，会直接影响其被采用的程度。

### 拼写、命名与体例的若干具体问题

可以逐处指出的有：引言写"including viral like-particles (VLP)"，规范写法是 virus-like particles；方法里 qPCR 引物被命名为"qPCR-NiV lader-F and qPCR-NiV lader-R"，"lader"应为"leader"；HTS 一节写"To tested if the HTS assay could be reliably used for antiviral drug screens"，应为"To test"；同一句"Z'-score value between 0.5 and 1 indicate"应为 indicates；正文写"Mab against GP of Ebola virus"，缩写大小写与前文的"mAb"不一致；"ThermoFisher"与"Thermo Fisher"、"Graphpad"与"GraphPad"在文中交替出现；讨论里"such as Influenza viruses, Measles virus, Sendai virus..."的大写不统一。这些单条都不影响数据，但它们集中在方法与结果段落，会让复现者每读一段停一次。

### 图注独立成段、结果没有小节标题，读者难以分辨哪句是数据

`Results` 之后紧跟的是 Fig 1 的完整图注（"Design of trVLP-NiV minigenome and recovery of trVLP-NiV. (A) Schematic representation ... Scale bar, 100 nm."），其后才是结果叙述；同样的结构在 Fig 2 至 Fig 7 之前各重复一次。也就是说，七张图的图注都是独立的段落，与结果文字交替出现，而结果部分本身没有任何 `###` 级小节标题。这种排法带来两个后果。其一，读者在浏览时会先读到一串"A) ... B) ... C) ..."的面板说明，再读到与之一一对应的正文，来回比对的成本很高。其二，由于没有小节标题，七组实验之间的逻辑递进（先是救活、再是传代、再是稳定性、再是体内、再是突变、再是药物）只能靠读者的记忆串起来。Fig 1 的图注里还有一句"All plasmids were transfected into 293 T cells and MVA-T7-infected 293 T cells"，把同一件事用"and"并列了两次，读者无法判断究竟是"转染到 293T 与 MVA 感染的 293T 两种细胞里"还是"转染到已被 MVA 感染的 293T 里"——而这正是救活实验的关键一步。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录；所据文本为 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为出版方定稿还是接收稿。正文未交代期刊采用的同行评审类型，文本中也没有审稿意见、作者答复或编辑决定记录。文中未见预印本、勘误、更正或版本更新的声明，是否存在这些记录无法核实。可确认的是：`Ethical statement` 给出动物伦理批准编号 GIZ20240313 与批准机构，`Author Contribution` 写明 Yulong Wang 与 Linjin Fan 为共同第一作者，`Disclosure statement` 声明无利益冲突，但资助信息与数据可得性声明在本次抽取的正文中均未出现。

DeepSeek
