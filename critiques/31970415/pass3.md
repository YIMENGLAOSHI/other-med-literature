# SIRT6 协同 CHD4 促进染色质松弛与 DNA 修复（*Nucleic Acids Research*，2020）
证据基础：全文（*Nucleic Acids Research*，2020；DOI: 10.1093/nar/gkaa006）

## 第三遍：写作、报告规范与可复现性

### 误差棒在同一篇里有两套定义，图注却从不说明为何切换

Fig. 2F、3B、5C、5E、6A、6B、7B、7C 的图注写 "The data represent the means ± SEM"，而 Fig. 4A–E、5G、6F 写 "means ± s.d."，Fig. 7 的克隆形成又回到 SEM。同一批 n = 3 的数据，用 SEM 与用 s.d. 画出的误差棒相差 1.73 倍，读者比较不同面板的离散程度时会得出错误印象，也无法判断这些误差棒的 n 是三次独立实验还是三张玻片。更基础的问题是 Fig. 1A–1I 全部没有 n、没有重复次数、没有定量方法：这是一组决定"相互作用存在"的免疫共沉淀与 pull-down，却只给了一张代表性印迹。图注体例在同一篇文章内不统一，属于报告规范层面的硬伤。P 值的报告也只有星号一档，没有精确值、没有效应量（如 HR 效率的绝对百分点差），"P < 0.001" 与 "P = 0.049" 在读者眼里因此没有区别。

### 数据可得性、利益冲突、作者贡献与参考文献整块缺席

所据文本从 "## ABSTRACT" 一直到 "[ACKNOWLEDGEMENTS]"，正文引用编号排到 (77)，其后没有任何参考文献条目，也没有 Data availability、Competing interests、Author contributions、Funding 四类声明。对一篇以结构域定位与突变体救援为主线的论文，参考文献不是装饰：Discussion 里"CHD4 在 SIRT6 上游与否"的争论、"SNF2H 与 CHD4 分工"的既有报道，全部依赖编号引用，而这些编号在本批判所据文本中无法落地。同理，质粒与细胞系的转赠虽在致谢中写明赠予者姓名，却没有 RRID 或保藏编号，第三方无法据此索取同一批材料。致谢还暴露了另一处缺口：全文感谢了四位材料赠予者与一位英文润色者（"Dr. Jessica Tamanini (Shenzhen University) for proofreading the manuscript"），却没有出现任何基金编号，而这项横跨六株细胞、两批报告细胞与大量 ChIP 的工作不可能没有资助；资助信息缺失时，利益冲突声明更不该一并缺席。

### 细胞与试剂的溯源信息不足以复现

Methods 的 "Cells and reagents" 写六株细胞 "were obtained from ATCC (American Type Culture Collection)"，没有货号、没有 STR 鉴定、没有支原体检测周期，也没有传代上限；DR-U2OS 与 EJ5-U2OS 只写 "gifts from Dr. Xingzhi Xu"，AO3_1 只写 "provided by Dr. Qinong Ye"，报告基因细胞最怕的就是克隆漂移，而这里连筛选抗生素与报告基因拷贝数都没交代。抗体表列了货号（如 "CHD4 (ab72418)"）但没有 RRID；siRNA 只给序列，全文找不到任何一张敲低效率的定量图，Methods 也没有写转染试剂与 siRNA 终浓度。全文不涉及患者材料与动物，因此没有伦理审批与知情同意方面的表述义务，这一点无可指摘；但可复现性也就几乎全部压在材料溯源上，而溯源信息恰好是最薄的一环。

### 拼写、缩写与术语的错漏集中在关键处

正文出现 "SIRT6-depdendent CHD4 recruitment"、"∼20% HCT116 cells exhibite low levels of γH2AX foci"、Fig. 7B 图注 "The numbers of PRA (B) ... foci per cell were quantified"（RPA 误作 PRA，而 RPA 是全篇的修复蛋白读数之一）、ATM 抑制剂在同一篇里既写 "KU55933" 又写 "Ku55933"、Fig. 2A 图注写 "40 μM VP16 /10 μM cisplatin"（多余空格）。术语层面，SIRT6 片段在 Fig. 1H 被定义为 "ΔC, 1–271 aa" 与 "ΔN, 35–355 aa"，而 Fig. 3D、4F、7G 中的 "SIRT6-Core" 从未在 Methods 定义其边界；读者无法确认 Core 与 ΔC 是否同一构造。还有一处措辞落差：摘要称 SIRT6 为 "the histone deacetylase SIRT6"，Result 小标题也写 "SIRT6 enzymatic activity"，但全文没有任何去乙酰化酶活测定，"酶活"二字完全由 H133Y 这一个点突变承担；文字把遗传学替代说成了生化功能，读者容易略过这一层。同类问题还有 "H3K9Ac" 与 "H3K9ac" 两种写法混用（Fig. 3C 图注用前一种，正文后一种），检索与机器抽取时会被当成两个不同的修饰名。

### 图表与补充材料的对应关系断裂

正文反复引用 "Supplementary Figure S1–S7"，而所据文本的补充材料只有一个 "[SUPPLEMENTARY]" 占位符，八张主图的图注中多处关键结论都寄存于补充图（如 HP1 敲低救援 HR 的 S5G、S5H，乙酰模拟 H3K9Q 的 S4G）。讨论中有两处以 "data not shown" 承担论证：同步后的高焦点细胞比例（"∼5–10% cells"）与"多种癌组织中 FHL1 类"以外的对照数据。Fig. 4G 的印迹（各突变体表达量）在正文只有一句 "The intensity of each lane was consecutively quantified using Quantity One software"，没有数值、没有统计，而它恰好是判断"救援失败是否因为突变体不表达"的唯一依据。Fig. 8 是机制示意图，图注用四个句子描述 G1 与 G2 两条分支，没有任何定量或误差，却与结果图共用同一编号序列，读目录时容易被当成有数据支撑的一图。

### 讨论承担了本该由方法学交代的辩护

Discussion 中有一整段（"Analysis of compacted DSB repair using γH2AX enumeration is best carried out in hTERT immortalized cells ... in our hands ... data not shown"）是在为 A549 血清饥饿与 RO-3306 同步的合理性辩护，并连引 (70)–(75) 六篇文献。这类内容属于对审稿意见的回应，放进讨论会稀释论证主线，也让读者误以为相关问题已由数据解决。另一处是摘要连用 "we report ... identify a novel function" 与 "This newly identified novel molecular mechanism"，同一段两次说"新"，而"新"的判据（与 SIRT6–SNF2H 那篇的分工）实际靠引用 (41) 界定，未在正文展开比较。这段辩护加上前后四次自引，占了讨论近三分之一的篇幅，读者拿到的是辩护词，而不是可核对的对照数据。标题用 "coordinates with"，是一个中性、留有余地的动词，而摘要与讨论多次改写成 "recruits CHD4"、"SIRT6 is upstream of CHD4"，recruit 在语义上强于 coordinate；同一份工作出现了两个强度的表述，引用者通常只会引到更强的那个。

### 无法核实（需补充材料）

Fig. 1 各面板的重复次数与定量；"SIRT6-Core" 的氨基酸边界；各 siRNA/shRNA 的敲低效率；细胞系鉴定与支原体检测；抗体 RRID；Supplementary Figure S1–S7 的实体内容；讨论中两处 "data not shown" 的原始数据；参考文献表与 Data availability、利益冲突、作者贡献声明——所据文本均无，本批判无法核实。

## 版本与同行评审状态

元数据没有 peer_reviewed 字段，因此本批判不把"已通过同行评审"当作来自元数据的事实。所据文本是 XML 抽取形态：结构上含 ABSTRACT、INTRODUCTION、MATERIALS AND METHODS（分十五个小节）、RESULTS（六个小节）、DISCUSSION、Supplementary Material 与 ACKNOWLEDGEMENTS，段末保留了 "[FIG] Figure 1." 这类抽取标记，说明它来自出版商或 PMC 的结构化全文，而非 PDF 转文本。但两处缺口说明抽取不完整：参考文献表为空（编号已到 77），补充材料只剩 "[SUPPLEMENTARY]" 占位。文本内没有收稿/接受日期、没有评审人致谢、没有 "Peer review information" 一节，因此本文采用何种评审形式（单盲、双盲或公开评审）无法确认；是否存在预印本、勘误或版本更新，文本内亦无线索，同样无法确认。就期刊属性而言，*Nucleic Acids Research* 为同行评审期刊，这一点属于期刊层面的事实，不能替代对本文具体评审过程的核实。

DeepSeek
