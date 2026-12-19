# KLF4 通过抑制上皮–间质转化减轻肺纤维化（*Scientific Reports*，2017）
证据基础：全文（*Scientific Reports*，2017；DOI: 10.1038/s41598-017-14602-7）

## 第三遍：写作、报告规范与可复现性

### 标题里的基因名拼错了

标题写作 "Krüpple-like-factor 4 Attenuates Lung Fibrosis via Inhibiting Epithelial-mesenchymal Transition"，KLF 家族的正确拼写是 Krüppel（源自果蝇 Kruppel 基因），多一个 p 属于拼写错误，而它出现在标题——全文被检索与引用的入口。正文同类问题还有 "IPF diagnoses was dignosed by pulmonologists"（主谓不一致加拼写错误）、"bleomcyin-induced pulmonary fibrosis"、"up-regulation of fibronection was inhibited"（fibronectin）。这些错误不影响数据解释，但一篇讨论转录因子命名的论文在标题里把该因子名字拼错，会让检索与引用出现系统性偏差。此外，标题用 "Krüpple-like-factor 4"，摘要用 "Krüpple-like-factor 4 (KLF4)"，正文一律用 KLF4，连字符与大小写也不统一；按基因名检索时，拼错的形式几乎不可见，这对一篇以该转录因子为主角的论文是可核查的实质损失。这属于可以在校样阶段一次性修正的问题，但出现在标题上，代价被放大。

### 出版日期在文本中是占位符

所据文本的页眉写 "Received: 18 October 2016 / Accepted: 26 September 2017 / Published: xx xx xxxx"，在线发表日期为占位符而非真实日期。这说明抽取自的 PDF 可能是排版前的接收稿，或出版方元数据在生成 PDF 时未被填入。这一细节对版本判定很重要：若文本来自接收稿，图注与正文可能在最终版有所调整，本批判所见的页码、图号与数字未必与正式版本逐字一致。读者引用时应以 DOI 对应的正式版本为准，而不是以本文的日期行作为版本依据。另一处相关的省略是：全文没有版本号或校样标记，也没有 corrected proof 字样，读者无法从文本内部判断所见是否为最终版。

### 试剂与抗体只写到厂商，无货号

Materials 一节写 "Antibodies against E-cadherin, α-SMA, fibronectin, KLF4 and β-actin were from Santa-Cruz Biotechnology"、"Antibodies against Dvl-2 were from Cell Signaling Technology"、"Antibodies against phosphorylated Smad2/3 were from Bioworld Technology"，全部没有货号、克隆号与稀释比。KLF4 抗体的特异性在本文没有任何敲低或过表达样品的验证图，而它是 Fig. 1 与 Fig. 4 中所有定位与定量结论的读数工具。羟脯氨酸试剂盒只写 "Jiancheng, Nanjing, China"，腺病毒只写 "constructed as previously described34,35"，这两项都直接影响结果的可复现性。更值得注意的是，KLF4 抗体在不同批次间的差异很大，用于免疫组化时核内信号与非特异胞质信号容易混淆；Fig. 1A 与 Fig. 4A 都依赖这张染色判定"核内为主"，却没有阳性对照组织或转染细胞的验证，而这类验证成本很低。作者若补一张 KLF4 敲低细胞的染色阴性图，就能同时解决抗体特异性与亚细胞定位两个问题。

### 统计报告只有星号，且未说明检验的单双侧与前提

图注的统计描述统一为 "***P < 0.001 by t-test" 或 "*P < 0.05 and **P < 0.01 by t-test"，没有精确 P 值、没有自由度、没有效应量与置信区间，也没有说明 t 检验是单尾还是双尾、是否做过方差齐性检验。Methods 补了一句 "Multi-group comparisons were analyzed using Student's t-test or one-way ANOVA"，但"或"字把选择权留给了作者，读者无法知道哪张图用了哪一种。当一组数据同时被用于多张图的比较时，这种模糊会让累计的 I 类错误无法估计。还有一处细节：正文报告 P 值时有时写 "P < 0.001"，有时只给星号，两套体系在同一篇文章里并存，想做事后合并分析的读者无法提取数据。通行要求是给出每组 n、中心值与离散度、检验名称与精确 P 值，本文只做到前两项。

### 全文没有数据可得性声明

Scientific Reports 在 2017 年已要求作者提供 Data availability 声明，本文没有这一节：没有原始图像、没有定量表格、没有公共仓储编号，也没有"向作者索取"的说明。Fig. 2G、Fig. 4E、Fig. 5C、Fig. 6A–D 的免疫印迹都以"代表性结果"呈现，背后各泳道的灰度值无处可查。对于以图像定量为主要证据的论文，缺这一节意味着第三方无法复算任何一个柱状图。作者在 Acknowledgements 中列出四项基金编号，说明研究有稳定经费支持，数据共享的障碍主要不是成本而是习惯；最直接的影响是无法核对 Fig. 1C 的 IRS 评分与 Fig. 2E 的 Ashcroft 评分是否来自同一批切片。这一点与全文其他部分的信息密度形成明显反差。

### 伦理与动物报告的规范层级偏低

人体部分写 "The study protocol was approved by the Ethics Committee of Peking University First Hospital and informed written consents were obtained from all participants involved in this study"，有伦理委员会与知情同意，但没有批准编号，也没有说明样本为存档蜡块还是新鲜取材。动物部分写 "conformed to the Guide for the Care and Use of Laboratory Animals (NIH Publication no. 85-23, revised 1996)"，引用的是 1996 年修订版；同段写 "approved by the Animal Research Committee of Peking University First Hospital"，有委员会名称，但无批号。全文没有按 ARRIVE 报告随机化、盲法、样本量、排除标准与 humane endpoint。此外，Methods 只写 "Five patients with IPF were included in this study and 5 cancer adjacent normal lung tissues were included as control"，没有说明对照是同一患者的癌旁还是不同患者，也没有说明两组是否同期采集、石蜡块保存年限是否相当，而保存年限会显著影响抗原修复与染色强度。此外，动物实验的给药与取材由谁执行、组织学读片是否与分组信息隔离，均未交代。

### 图注里"三次独立实验"与"每组五个样本"并置

Fig. 3 图注同时写 "Representative image of three independent experiments were shown" 与 "The values were expressed as mean ± SD from five samples in each group were shown"，Fig. 4、Fig. 5、Fig. 6 则统一写 "Data shown are representative of three independent experiments"，不给 n。体内图与体外图使用了不同的重复计数体系，却没有在任何一处说明"三次独立实验"是三次独立细胞培养还是同批细胞的三次处理，也没有说明五个样本是五只动物还是五张切片。读者无法据此判断每个柱子的误差来源。更麻烦的是，Fig. 2 图注写 "Representative images were from five mice per group"，而 Methods 写 "5–7 mice per group"，两个区间不一致，读者无法确定 Fig. 2E 的五个点是否就是全部动物。若把"三次独立实验"读成三次独立原代培养，n 应为 3 而非 5；若读成同批细胞的五次处理，n 应为 5 而非 3，两种读法给出的自由度不同。

### 无法核实（需补充材料）

正式版本的在线发表日期与图注是否与所据文本一致；抗体货号、克隆号与稀释比；KLF4 抗体的特异性验证图；腺病毒构建的原始方法文献；羟脯氨酸标准曲线与批间变异；"三次独立实验"与"五个样本"的确切含义；伦理批准编号；原始免疫印迹与定量表——以上均无法从所据文本核实。

## 版本与同行评审状态

元数据没有 peer_reviewed 字段，本批判不把"已通过同行评审"视为事实。所据文本为出版方 PDF 的文本抽取，含收稿与接收日期、作者单位、Author Contributions、Acknowledgements、Competing Interests 与开放获取声明，结构上是完整论文；但页眉的 "Published: xx xx xxxx" 是占位符，提示该 PDF 可能由接收稿生成，或出版元数据未写入，因此无法确认其与最终版本逐字一致。文本内没有评审人姓名、评审报告链接或 "Peer review information" 小节，该刊 2017 年通常不公开评审报告，评审是否发生、几人参与、是否有统计审稿人，均无法确认。文末写 "Some of the results of this study have been previously reported in the form of an abstract26"，指向 2015 年 ATS 会议摘要，说明部分结果先以会议摘要形式公开；这是否构成预印本意义上的先行公开，无法确认。全文未提及勘误或更正记录。

DeepSeek
