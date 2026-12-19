# 七氟烷与丙泊酚对腹腔镜手术围术期内源性一氧化氮代谢的影响（*Journal of Healthcare Engineering*，2021）
证据基础：全文（*Journal of Healthcare Engineering*，2021；DOI: 10.1155/2021/6691943，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 全文没有任何一处一氧化氮的测量，题目所问的问题没有被回答

标题是「Effects of Sevoflurane versus Propofol on Endogenous Nitric Oxide Metabolism during Laparoscopic Surgery」，摘要末句是「Conclusion. Sevoflurane compared with propofol has a good effect on endogenous nitrogen oxide metabolism in laparoscopic surgery」，第 3 节与 4.5 节的小标题也都落在「Endogenous Nitric Oxide Metabolism」上。但把全文的检测项目列出来，没有一项与一氧化氮有关：4.1 比较的是「blood glucose of sevoflurane group at 30, 60, and 90 minutes after operation」，4.2 比较的是低血压、呼吸抑制、舌根后坠、注射痛与 PONV 的发生率，4.3 比较的是 VAS 评分与芬太尼累积用量，4.4 比较的是睁眼时间、拔管时间与年龄的关系，4.5 比较的是腹腔镜与开腹两组的手术时间、血红蛋白下降、盆腔与腹主动脉旁淋巴结清扫数。

没有任何一处出现 NO、硝酸盐/亚硝酸盐、亚硝基化产物、NOS 活性、呼出气 NO 或血流介导的血管舒张这类指标。既没有采血时间点与样本处理（血清还是血浆、是否加抑制剂、保存温度），也没有检测平台、试剂盒批号或标准曲线。也就是说，本文的核心变量在方法与结果中都不存在，读者无从判断七氟烷与丙泊酚在这条通路上究竟有无差别。这不是「指标选得不好」，而是所测数据与所答问题之间没有交集；在这种结构下，摘要与结论中「has a good effect on endogenous nitric oxide metabolism」的每一个字都没有对应的观测。

### 至少五套分组并存，彼此不衔接，且全文没有一处报告总样本量

文中的分组依次出现：「group P」「group E」「group EP」（丙泊酚、依托咪酯、依托咪酯复合丙泊酚，见标题为「2.1. Experimental Design of Endogenous Sevoflurane versus Propofol in Laparoscopic Surgery」的一节）；紧接着的「2.2」一节又变成「group P」与「group S」（丙泊酚与七氟烷）；「2.4」一节再变成「group A」「group B」「group C」（丙泊酚靶控、七氟烷吸入、两者复合）；4.5 节则变成「laparoscopic group」与「laparotomy group」；4.3 节又回到「the propofol group」与「the sevoflurane group」。

五套分组来自五项互不相同的比较，却没有一段交代它们之间的关系：是同一批病人的不同亚组，还是五个独立研究被拼在一篇文章里？唯一的样本量陈述出现在标题为「2.3.3. Design of Statistical Methods」的一节：「According to the previous clinical studies, the expected use of propofol compared with sevoflurane in the use of fentanyl has a 20% difference. Based on the test level of 0.05 and assurance of 80% as the standard, 25 patients in each group are required. Therefore, 30 patients in each group are proposed to compensate for the cases that may fall off.」这段功效计算以芬太尼用量为终点（20% 的差异），与一氧化氮无关；而且它只覆盖「2.3」这一套设计，另外四套分组没有样本量、没有纳入排除标准、没有病例来源与时间范围。

### 手术类型与气道管理在同一篇文章里自相矛盾

「2.1.2. Experimental Design of Operation」把手术写得很具体：「The types of gynecological operations by hysteroscopy include endometrial polypectomy, intrauterine adhesions decomposition, IUD removal, submucosal myomectomy, and mediastinal hysterectomy」，并交代了膨宫压力「80–120 mmHg」与灌流液。这是宫腔镜，患者为妇科人群。到了 4.5 节，同一篇文章比较的却是「the average number of pelvic lymph nodes removed in the laparoscopic group was 21.83 ± 11.93, and that in the laparotomy group was 19.16 ± 10.24」，以及「tumor grade」「muscle invasion」这类需要恶性肿瘤分期病案的变量。宫腔镜手术不做盆腔与腹主动脉旁淋巴结清扫，两者的入组人群、麻醉时长、创伤程度完全不同，不可能共用一个统计表。

气道管理同样对不上。「2.1.1. Experimental Design of Anesthesia Process」写「All the three groups were given general anesthesia without tracheal intubation」，即不插管全麻；「2.2.1」写「laryngoscope tracheal intubation was used after administration」；「2.3」写「tracheal intubation, connected with a ventilator to control breathing」。同一项研究不可能既全部不插管又全部插管。这类矛盾在方法段出现，说明方法段不是对同一次研究的记录。

### 统计方法：三个 SPSS 版本、检验与设计不匹配、多重比较未处理

统计软件在全文出现三处且版本不同：「The data were analyzed by SPSS17.0」、「SPSS19.0 statistical software was used」、「SPSS19 statistical software was used for statistical analysis」。三处各自给出的检验也不同：第一处写「One-way ANOVA was used to compare the two groups」（方差分析用于两组比较是错的，两组应直接 t 检验；若是三组则应说明事后检验），第二处只写「analyzed by t-test」，第三处补了 Kolmogorov–Smirnov 正态性检验与独立样本 t 检验。

与数据结构不匹配之处有三。第一，4.1 的血糖在术前与术后 30、60、90 分钟四个时点比较，4.3 的 VAS 在拔管后、PACU、术后 4、12、24、48 小时六个时点比较，这些都是同一患者的重复测量，文章却用 t 检验逐点比较，没有重复测量方差分析，也没有任何多重比较校正：六个时点各做一次检验，族错误率会显著高于 0.05。第二，「P < 0.05 means the difference is statistically significant」之后再没有出现任何具体 P 值以外的量：没有效应量，没有置信区间，没有 F 值与自由度（4.4 的两个 F 范围「F = 1.67 – 2.05」与「F = 0.10∼1.90」都没有对应到具体比较）。第三，4.4 报告的「F = 568.81∼728.63, P < 0.01」用于描述年龄对睁眼与拔管时间的影响，这个量级的 F 值意味着组间方差是误差方差的数百倍，在一项每组数十例的临床研究里几乎不可能出现，除非把年龄当作连续变量做了未说明的回归。

### 表 1 的四个 P 值反推出从 6 例到 44 例不等的样本量

4.5 节给出四组「均值±标准差 对 均值±标准差 加 P 值」的比较，但全文没有写出任何一组的 n。用两组 t 检验的关系式可以反推每个 P 值所隐含的每组例数（以合并标准差近似）：手术时间 168.15±65.6 对 157.13±63.05，P=0.429，反推每组约 42 例；血红蛋白下降 8.97±7.52 对 13.06±11.07，P=0.044，反推每组约 44 例；盆腔淋巴结 21.83±11.93 对 19.16±10.24，P=0.391，反推每组约 26 例；腹主动脉旁淋巴结 3.66±2.23 对 2.66±1.73，P=0.387，反推每组约 6 例。

四行数据来自同一张表、同一批病例，隐含的样本量却相差七倍。作为对照，4.3 节的芬太尼累积用量「364.4 ± 139.1 vs. 529.3 ± 237.9 μg, P=0.002」在每组 30 例时恰好给出 P≈0.002，与「2.3.3」计划入组的 30 例完全吻合——这说明上述反推方法本身是可靠的，也说明 4.5 那张表的 P 值不是在同一套样本量下算出来的。若作者能给出每组的 n，这个问题一句话即可澄清；现在读者只能得到「表格中的显著性无法复核」的结论。

### 表 1 的行标签与正文的分组不一致，表格本身不可读

正文 4.5 节反复写「laparoscopic group」与「laparotomy group」（腹腔镜组与开腹组），而文末附的表格片段行首写的是「Sevoflurane 21.83 ± 11.93 19.16 ± 10.24 0.870 0.391」与「Propofol 3.66 ± 2.23 2.66 ± 1.73 0.915 0.387」，即用七氟烷与丙泊酚去标注腹腔镜与开腹两列的数据。同一段里还并列着「Blood transfusion 1 0」「Pneumothorax 1 0」「Injury caused by puncture 0 0」「Air embolism 0 0」，与正文「in the laparoscopic group, blood transfusion occurred in 1 case, pneumothorax occurred in 1 case」相符，但表没有列名、没有单位、没有统计量说明，读者无法知道「0.870」与「0.915」是 t 值还是 F 值。

这张表同时暴露了另一个问题：本文比较的是两种麻醉药，表却是按两种手术方式排列的。药物分组与手术分组在结果部分被混为一谈，「七氟烷 vs 丙泊酚」这一标题所指的比较，在表格层面变成了「腹腔镜 vs 开腹」。

### 无法核实（需补充材料）

各组的确切例数与病例来源（医院、时间段）；伦理批准号与知情同意；临床试验注册号；一氧化氮的检测方法、样本类型、时间点与试剂来源；五套分组之间的对应关系；宫腔镜与肿瘤手术两类人群如何合并；随机化的具体方法（正文只有「randomly divided into two groups according to the data table」一句）；盲法的实施方式；Figure 1 至 Figure 4 的内容；表 1 的列名与统计量定义；4.4 中两个 F 值范围对应的比较。以上均无法从正文核实。

DeepSeek
