# 急性心肌缺血触发的心律失常并非由心室肌溶血磷脂蓄积介导（*Scientific reports*，2024）
证据基础：全文（*Scientific reports*，2024；DOI: 10.1038/s41598-024-57047-5，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要与结果对同一个关键结果给了两个 P 值

摘要把四小时缺血的结果写成"LPLs accumulation was observed in long-lasting myocardial ischemia, e.g., 4 h (fold change = 1.20, P = 0.0012)"。结果节的对应句是"the LPLs level in ischemia group surpassed that in the sham group (fold change = 1.20, P = 0.0078, Fig. 2C middle and Supplementary Table S3)"。两处倍数相同、样本相同，P 值差了六倍多。0.0012 这个数字在本文另有所属：Fig. 3C 的 caspase3 在 4 h 缺血时的 P 值正是 0.0012，摘要同一段的下一句就写"when caspase3 activity was elevated (P = 0.0012)"。最可能的解释是摘要在复制时误取了 caspase3 的 P 值。这是全文唯一一处"摘要与正文对同一结果给出不同统计量"的硬矛盾，而它落在本文最核心的因果推论（蓄积与细胞死亡同期而不同期于心律失常）上。

### 方法节的要素缺口：麻醉、性别、随机与终点

"Establishment of drug-simulated SUD models in rat"写"Sprague–Dawley rats aged 7 weeks (body weight 184–219 g)"，此后通篇没有交代动物性别。心律失常与脂质代谢都有明确的性别差异，单性别或混合性别都会影响结论，而文中连用了哪一类都没写。麻醉只给剂量"pentobarbital sodium solution (0.04 g/kg)"，未写浓度与体积、未写补充麻醉的规则，也未写在手术过程中如何确认麻醉深度。分组方式没有写明是否随机，样本量的确定没有依据，处死标准（除"cervical dislocation"与"asystole"之外，是否设 humane endpoint）也没有说明。文中声明"All animal studies reported were performed in accordance with ARRIVE guidelines"，但 ARRIVE 2.0 要求的随机化、盲法、样本量估算、纳入排除标准与 humane endpoint 五项，在正文中都找不到对应句。

### 图注承担的统计信息不完整且前后不一

Fig. 1 图注写"N = 10 in each of the groups *P = 0.000026, &P = 0.000003, #P ≤ 0.000001"，而 Fig. 2 的图注写"n = 5"、"n = 4–7 in each group"、"n = 7"。也就是说，脂质组学鉴定用了每组 10 只，而同一批模型的定量比较只用了每组 5 只，两处数字没有一句衔接。Fig. 2 的四个面板通篇没有写用了什么检验（只在 Fig. 3 的图注里出现"ANOVA test was used in (A–C)"），误差棒的定义（SD、SEM 还是 IQR）也没给。Fig. 3 写 ANOVA 适用于三个面板，但未说明事后检验方法；三组比较若用单因素方差分析而不做事后校正，P=0.38 这个"阴性"结果的解读方式就无从判断。图注中还出现"Isch-left left ventricular ischemia""d day, w week, m minute, h hour"这类单位缩写说明，却遗漏了最关键的"n"与"检验"。

### 语言质量：多处错误落在关键术语上

摘要首句与图注里的"Shot-lasting electric shock"显然是"Short-lasting"之误，"Token together"应为"Taken together"，"mimicing"应为"mimicking"，"Row data collecting"应为"Raw data collecting"，"imageological examinations"不是通行英文（影像学检查应为 imaging），"myocardia"被当作单数使用（"ventricular myocardia were separated"）而同一句又出现"was isolated"。标题与摘要中的"Lysophosphoglycerides"与正文的"LPLs"混用，而在讨论中作者自己指出"technically it should be LPCs"——既然知道术语不准确，标题仍沿用。这类错误的密度使读者难以判断哪些是笔误、哪些是概念混用，例如"LPLs accumulation do not confer arrhythmogenesis"一句中主谓不一致，读起来既可以理解为"蓄积不导致"，也可以理解为"蓄积不被导致"。

### 补充材料不可得，数据可得性只有一句话

正文的定量结果几乎全部挂在补充材料上：LPLs 的时间过程在"Supplementary Table S1、S2、S3"，全部 LPL 离子清单在"Supplementary Appendix sheet 1、2、3"，模型验证在"Supplementary Fig. S1、S6"，差异离子在"Supplementary Fig. S4、S5"。这些文件在 PMC 正文 HTML 中只以一句"The online version contains supplementary material available at 10.1038/s41598-024-57047-5"指代，实际不可读。数据可得性写"The datasets used and analyzed during the current study are available from the corresponding author on a reasonable request"，对一篇脂质组学论文，最需要公开的是峰面积矩阵与鉴定参数（LipidSearch v4.1 的 scoring 阈值、adduct 设定），目前一件都没有。

### 方法与结果之间的交叉引用错位

结果写"As shown in Fig. 2C left and Supplementary Table S3"与"Fig. 2C middle and Supplementary Table S3"、"Fig. 2C right and Supplementary Table S3"，同一张图被切成三块指代，而图注里只用了"(A)、(B)、(C)、(D)"四个面板，没有 left/middle/right 的标注。读者按图注去找"C 的中间"只能靠猜。同类错位还有"an example of electrocardiogram was referred in Supplementary Fig. S1"，而 Fig. 2 的心电分型（Rec 1、Rec 2、VT、AVB、VF）在正文中没有任何一句对应描述，图注只用缩写列出。

### 伦理、资助与归属

这一部分完成度较高。动物实验写明经中山大学实验动物管理委员会批准（SYSU-IACUC-2020-B0081），人类标本写明经家属知情同意并获中山医学院医学伦理委员会批准（Zhongshan Medicine Medical Ethics [2020] No. 050），遵循赫尔辛基宣言；资助列出三项（国家自然科学基金 81920108021、广州市科技项目 202201011792、公安部法医病理重点实验室开放基金 GAFYBL202202）；作者贡献与共同第一作者标注清楚，利益冲突为无。可以补充的只有两点：人类标本的取材是否涉及尸体解剖的伦理边界说明（文中只写了家属同意），以及死后间隔的分布未在正文给出（只在 Fig. 3A 的分组里体现）。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段；正文未附审稿历史、编辑姓名或评审报告，Scientific Reports 采用何种评审模式在文本中无法确认——文中只有"Publisher's note"一段出版商中立声明。是否存在预印本、勘误或更正，正文未提及。可确认的是 DOI 10.1038/s41598-024-57047-5 与"These authors contributed equally: Jiawei Liu, Tingting Mai and Han Ren"这一署名说明；其余版本信息无法核实。

DeepSeek
