# MicroRNA-874 通过靶向癌睾丸抗原 HCA587/MAGE-C2 发挥抑癌作用（*Journal of Cancer*，2016）
证据基础：全文（*Journal of Cancer*，2016；DOI: 10.7150/jca.13674）

## 第三遍：写作、报告规范与可复现性

### 荧光素酶的时间点在方法与图注之间不一致

Methods 的 "3'-UTR luciferase plasmid construct and analysis" 写 "HEK293T cells were co-transfected with the constructed vector and miR-874 mimic. After 36 h of transfection, the firefly and Renilla dual-luciferase testing system were used"，而 Fig. 1E 的图注写 "At 48 h post-transfection, Renilla luciferase activity was measured"。36 与 48 小时相差一天，对瞬时转染的报告基因实验来说正好跨越表达峰值，读数差异不可忽略。两个数字必有一处是笔误，读者无法判断实际执行的是哪一个；同一节的细胞接种量、质粒用量与 mimic 浓度也都没有给出。这类"同一操作两个时间"的矛盾通常意味着两段文字分别来自不同版本的稿件，读者无法判断哪个是实际执行的；对报告基因实验而言，48 小时读数已越过瞬时转染的表达高峰，若实际按 48 小时做的，则两种载体之间的差异可能被稀释，结论方向也会受影响。

### microRNA 检测的关键试剂参数全缺

Methods 只有一句 "All the primers used for testing miR-874 expression were designed and synthesized by Ribobio Company"，既没有引物序列、没有内参 U6 的引物信息，也没有逆转录试剂盒型号与 stem-loop 引物的设计细节。qPCR 只写 "real-time quantitative PCR was performed on ECO real-time polymerase chain reaction instruments (Illumina, USA)" 与 "2μg RNA was reverse transcribed"，缺扩增效率、熔解曲线与 Ct 值范围。对一篇以"某 miRNA 在肿瘤中下调"为核心人群证据的论文，这一节的信息量不足以让任何实验室重复出同一批数字。stem-loop RT-qPCR 的可靠性高度依赖引物设计与内参选择，Ribobio 的商业引物虽然可用，但不给序列意味着读者无法核对是否扩增了成熟体而非前体，也无法在别的平台上重建同一检测。对一个以"下调"为唯一人群证据的结论，这等于把最关键的一步留在了黑箱里。

### 术语与语法错误落在关键判断上

Results 写 "we first predicated the putative target sites of miRNAs in 3'-UTR"，predicated 应为 predicted；细胞实验多处写 "miR-874 mimic-transduced A375 cells"，而实际方法是脂质体转染（transfected），transduced 通常指病毒转导；讨论写 "the expression of miR-874 in HCA587-positive samples is decreased than that in HCA587–negative groups"，缺 "lower ... than" 的比较结构。这些措辞问题在方法学上也有后果：读者会以为用过病毒载体，或以为做过预测之外的实验验证。语言层面的问题在一篇不到八页的文章里出现三次以上，通常反映的是定稿前缺少一次通读；对方法学描述而言，"转染"与"转导"混用会让读者误判是否存在整合型载体带来的持续表达，而这直接关系到实验窗与效应强度的解释。同类问题还有"miR-874 mimic"与"miR-874"在句中交替使用，读者有时无法判断指的是外源模拟物还是内源 miRNA。

### 图注不标 n，统计符号却给到三级

Fig. 1、Fig. 2、Fig. 3、Fig. 4 的图注统一写 "mean ± S.D.; * p < 0.05; ** p < 0.01; *** p < 0.001"，全篇没有一处标出 n 是多少、是生物学重复还是复孔。Fig. 2A 把 42 对样本画成配对连线，图注只写 "Expression levels of miR-874 in 42 HCC and corresponding adjacent normal tissues were measured by stem-loop quantitative RT-PCR"，未说明连线代表同一个体、也未说明检验是否配对。统计符号的精细与样本信息的粗疏形成反差，读者能看出"显著"，却看不出"基于多少样本显著"。这种写法在 miRNA 领域相当普遍，但代价是可复现性：读者若按图注去重建统计，会发现既不知道每组的观测数，也不知道误差线对应的是批间还是孔间离散。对 Fig. 2 这类配对图，还缺一句"连线代表同一患者"，否则读者可能把连线误读为时间序列。

### 细胞身份与伦理信息缺失

Methods 写 "Human embryo kidney cell (HEK293T), human hepatocellular carcinoma cell (HLE) and human melanoma cell A375 were maintained in DMEM medium (ATCC, USA) with 10% fetal bovine serum"，只有来源机构，没有货号、代次、STR 鉴定与支原体检测。组织标本来自 "the PLA General Hospital"，伦理表述为 "The study protocol was performed strictly according to the regulation of Peking University Health Science Center"，没有伦理批号、没有知情同意的具体形式（书面？口头？），也没有说明标本采集时间跨度。对一篇涉及人体组织的论文，这几项属于最低报告要求。细胞身份尤其要紧：HLE 与 A375 都是使用数十年的老系，跨实验室的遗传漂移与错误鉴定并不罕见，缺少 STR 与支原体记录，读者无法确认本文所用细胞与公共数据中的同名细胞是否一致。伦理方面，"strictly according to the regulation"不是批准文号，无法用于追溯。

### 数据可得性与图像证据

全文没有 Data availability 声明，也没有说明原始数据是否可索取；补充材料仅以 "Figures S1-S2. http://www.jcancer.org/v07p0656s1.pdf" 一行链接给出。Western blot 全部只给裁剪后的代表性条带（Fig. 1B、1C、4D、S2A），没有未裁剪原图；定量只在 Fig. 1B 右侧给了一组柱状图，其余 blot 未见灰度统计。Fig. 4C 的增殖曲线用"细胞计数"而非 MTS，与 Fig. 3A、3B 的读数方式不同，文中未说明为何更换方法。细胞计数比 MTS 更直接，但也更依赖操作者判断与视野选择；若两套读数混用于同一结论，读者需要知道各自的重复数与一致性。缺少数据可得性声明则使这些问题无法通过索取原始数据来澄清，补充材料只有两页图，连 Western 的重复次数都无从核对，遑论灰度统计。缺少数据可得性声明则使这些问题无法通过索取原始数据来澄清，补充材料只有两页图，连 Western 的重复次数都无从核对。

### 无法核实（需补充材料）

荧光素酶实验的实际读数时间（36 h 还是 48 h）；miR-874 与 U6 的引物序列、扩增效率与 Ct 范围；各图 n 的定义与数值；细胞系货号、代次、STR 与支原体检测；伦理批号与知情同意形式；未裁剪 Western 原图；补充材料 Fig. S1、S2 的实体内容；评审记录——以上均无法核实。

## 版本与同行评审状态

元数据没有 peer_reviewed 字段，本批判不把"已经同行评审"当作来自元数据的事实。所据文本是出版方 PDF 的抽取形态：页眉保留 "Journal of Cancer 2016, Vol. 7" 与页码 656–663，首页有 Ivyspring 版权声明与 "2016; 7(6): 656-663. doi: 10.7150/jca.13674"，正文含摘要、Introduction、Materials and methods、Results、Discussion、Supplementary materials、Acknowledgements、Competing Interest 与 35 条参考文献，结构完整；但双栏排版使图注与正文交错，个别图表编号（如 "Fig.4C and 4E"）与正文紧贴，抽取后需靠上下文判断归属。文本给出 "Received: 2015.08.27; Accepted: 2016.02.11; Published: 2016.03.20" 三个日期，说明经过编辑流程；但没有编辑姓名、评审人致谢或评审报告，评审形式与深度无法确认。是否存在预印本、勘误或版本更新，文本未提及，无法确认。就期刊层面可说的是：本文属于作者付费的开放获取出版物，正文未附任何评审痕迹，读者对评审严格程度的判断只能依赖期刊声誉，而这一点无法从文本内部核实。

DeepSeek
