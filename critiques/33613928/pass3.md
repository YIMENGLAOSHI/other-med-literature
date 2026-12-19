# 七氟烷与丙泊酚对腹腔镜手术围术期内源性一氧化氮代谢的影响（*Journal of Healthcare Engineering*，2021）
证据基础：全文（*Journal of Healthcare Engineering*，2021；DOI: 10.1155/2021/6691943，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 节标题与节内容错位，第 3 节讲的是方法，第 4 节才是结果

全文的编号结构是 1 到 5：第 1 节为 Introduction，第 2 节为「Effect of Sevoflurane versus Propofol on the Metabolism of Endogenous Nitric Oxide during Laparoscopic Surgery」，第 3 节为「Comparison of Sevoflurane and Propofol on Endogenous Nitric Oxide Metabolism in Laparoscopic Surgery」，第 4 节为「To Compare the Effect of Propofol on Endogenous Nitric Oxide Metabolism in Laparoscopic Surgery」，第 5 节为 Conclusions。

第 2 节与第 3 节的标题几乎同义，第 4 节的标题以动词不定式开头（To Compare），不像一个名词性小节名。内容上，第 3 节下设「3.1. Experimental Background」「3.2.1. Experimental Research Method」「3.2.2. Case Study Method」「3.2.3. Literature Research Method」「3.3. Experimental Data Collection」，讲的全是研究方法的名称，其中「3.2.2」的描述是「Sevoflurane and propofol are used in several operations of patients, and then observation and interview are carried out in different signs of patients. The treatment results and experimental results are obtained from the feedback of patients.」——把「患者反馈」当作结果来源，却没有说反馈以什么形式记录、由谁记录。第 4 节才进入数据，且「4.2. Experimental Analysis of Propofol in Laparoscopic Surgery」讲的其实是依托咪酯与丙泊酚的不良反应比较，「4.4. Experimental Analysis of Endogenous Nitric Oxide Metabolism in Laparoscopic Surgery」讲的是年龄与拔管时间的关系。四个带「Nitric Oxide」的小节标题之下，没有一个小节报告任何一氧化氮数据。

### 摘要是一整段无结构文字，其中的分组名称在正文里不存在

摘要没有 Background/Methods/Results/Conclusions 的分段，是一整段叙述，末尾插入一个「Conclusion.」。「Through three groups of different conditions, the experimental group, the blind test group, and the control group were studied」一句给出了三个组名：实验组、盲测组、对照组。正文中从未出现「blind test group」这一分组，实际使用的组名是 group P、group E、group EP、group S、group A、group B、group C 与 laparoscopic/laparotomy。摘要与正文的分组对不上，读者无法知道摘要所总结的是哪一套设计。

摘要还写「a variety of research methods were used to study the phenomenon of shock and excessive anesthesia encountered by patients in the treatment process」，但正文没有任何一节涉及休克（shock）或麻醉过深（excessive anesthesia）的监测与发生率。摘要中的这一句在正文里没有对应段落。这类「摘要承诺、正文缺席」的错位共出现三处（休克、盲测组、一氧化氮代谢），使得摘要无法作为全文的准确概括。

### 计量单位与专业术语的书写错误密度过高，已影响可读性

可逐条列举的例子：「end expiratory co230–40 mmhg」把 PetCO2 的缩写与数值挤在一起，单位写成小写 mmhg；「sufentanil (0.5 UG/kg iv)」用 UG 表示 μg；「propofol TCI 2–4 ug/ml」中的 ug 与 μg 混用；「4–8 mg kg−1H−1」用 H 表示小时；「bis 40–60」「maintain bis 40–60」把 BIS 写成小写；「F = 0.10∼1.90」用全角波浪号连接两个 F 值；「mediastinal hysterectomy」中的 mediastinal（纵隔的）用于修饰子宫切除，语义不通，疑为拼写或翻译错误；「The irrigating fluid of hysteroscopy is mediocre isotonic fluid」中的 mediocre（平庸的）显然不是任何一种液体名称；「Wony et al.」出现在文献回顾中，姓氏拼写可疑且无出处可查。

这些错误不是排版层面的小疵：单位错写会让剂量无法复现（0.5 UG/kg 与 0.5 μg/kg 相差三个数量级），术语错写会让手术方式无法识别（纵隔子宫切除在解剖上不存在）。对一项以给药方案为核心的方法学描述来说，这类错误直接切断了复现的可能。

### 文末不是参考文献表，正文也没有编号引用

Introduction 用六处以人名指代的研究支撑论点：「Bagia et al. used a large number of experimental research methods in its research ... and concluded that the use of this drug in laparoscopic surgery can greatly reduce the side effects of patients」「In their study, Hida et al. used the case study method」「Takahashi et al. used a lot of literature research methods in their research」「Kopman and Naguib used a lot of experimental comparison methods」。这六处都没有编号、没有年份、没有期刊，正文中也不存在任何一个上标引用标记。

文末附的三十余行文字是「Mirizzi syndrome: an extra hazard for laparoscopic surgery」「Single-incision laparoscopic surgery (SILS) in complex colorectal surgery」「Electrocardiogram soft computing using hybrid deep learning CNN-ELM」「PpBAC」「Anomaly detection using Rfid-based information management in an Iot context」这类标题的连排，既无作者、无期刊、无年卷页，也与正文论点没有对应关系；其中若干条与腹腔镜麻醉无关（深度学习、物联网、射频识别）。这些更像是出版方页面上的「相关文章」列表被一并抓取，而不是本文的参考文献表。结果是：本文没有任何一条可核查的文献支撑，Introduction 中六项「既往研究」的结论也无从验证。

### 图表全部不可得，表格没有列名

正文四处引用图像：「as shown in Figure 1」（血糖曲线）、「the specific data are shown in Figure 2」（不良反应）、「The specific data are shown in Figure 3」（血流动力学与 VAS）、「(P=0.002, Figure 4)」（芬太尼累积用量）。四张图都没有图注、没有坐标轴说明、没有误差棒定义、没有 n，正文中也不存在图题。读者只能从句子推断图里有什么。

表 1 的情况更差。它在正文中被引用为「See Table 1 for details」，实际出现在文末的是一串没有列名、没有单位、没有表头的数字：「Sevoflurane 21.83 ± 11.93 19.16 ± 10.24 0.870 0.391 Propofol 3.66 ± 2.23 2.66 ± 1.73 0.915 0.387 Blood transfusion 1 0 Pneumothorax 1 0 Injury caused by puncture 0 0 Air embolism 0 0」。行首写的是两种麻醉药，正文说的却是两种手术方式；0.870、0.391、0.915、0.387 四个数字没有标明是 t 值、F 值还是 P 值（正文中 0.391 与 0.387 被当作 P 值使用）。一张连行列含义都无法还原的表，不能承担「基线可比」的论证功能。

### 伦理、注册、资助与数据可得性四项全部缺失或自相否定

全文没有伦理委员会名称与批号，没有知情同意声明，没有临床试验注册号。对于一项对患者实施全麻、采集血样、随访至术后六个月（「MMSE was used before anesthesia, 6 hours after operation, 24 hours after operation, 7 days after operation, 30 days after operation, and 6 months after operation」）的研究，这三项不是可选项。

资助信息完全没有出现。利益冲突只有一句「The authors declare that they have no conflicts of interest.」。作者贡献只有一句「Xiaoqing Zhang contributed equally to this work as co-first author.」，没有说明其具体贡献，也没有列出其他作者的分工。数据可得性声明是「No data were used to support this study.」——这一句与全文的结果段落互斥，已在前两遍讨论，这里只补充一点：它同时使「可复现性」这一维度无从谈起，因为作者明确表示没有可供复现的数据。

另有一段与主题无关的长文值得单列。「2.4.1. Experimental Design before Anesthesia」与「2.4.2. The Experimental Objects and Methods of Operation」两节用近千字逐条抄录 MMSE 的评分细则（定向力 10 分、即刻记忆 3 分、注意与计算 5 分、回忆 3 分、语言 6 分的具体问法），并写「POCD can be considered to have occurred when the score is less than 23」，紧接着又写「19–23 is moderate cognitive impairment, 24–26 is mild cognitive impairment」。以 23 为界的判定与「19–23 属中度损害」的范围在 23 这一点上重叠：23 分既算发生了 POCD，又被归入中度损害区间。文中没有给出任何 MMSE 结果数据，也没有说明这一段与一氧化氮代谢的关系。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，没有页码、没有期刊页眉页脚，因此无法从版式判断这是出版方定稿还是接收后尚未排版的稿件。正文中没有交代期刊采用何种同行评审类型，也没有致谢审稿人的段落，评审方式无法核实。全文未见预印本标识，未见勘误、更正或版本更新的说明；文末没有收稿日期、接受日期或通信作者信息。数据可得性一节写明「No data were used to support this study.」，这与是否存在后续版本无关，但使得版本之间的数据比对无从进行。上述各项均无法核实。

DeepSeek
