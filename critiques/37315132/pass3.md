# SMYD2 抑制介导的 Ku70 低甲基化削弱非同源末端连接修复并激发抗肿瘤免疫（Science advances，2023）
证据基础：全文（出版社网页全文；DOI: 10.1126/sciadv.ade6624）

## 第三遍：报告规范、可复现性、伦理与写作质量

### 版本与同行评审状态
期刊为 Science advances，按文本头记为 2023 年，DOI 为 10.1126/sciadv.ade6624，文章编号 ade6624 与该刊的稿件编号规则一致。是否预印本：该刊允许作者在投稿前上传 bioRxiv，但本文文本内没有任何预印本声明或预印本编号，是否曾以预印本形式公开无法核实。是否有同行评审标识：文本不附审稿意见、无评审历史链接，也无 Received、Accepted、Published 三个日期，评审形式无法核实。版本信息：仅有年份与 DOI，缺卷、期与文章页码；是否存在勘误或表达关切（expression of concern）无法核实。补充材料在文本中只留下一行 "This PDF file includes:"，其后即进入参考文献，因此正文反复引用的 fig. S1 至 S6 的内容在本文件内无法核查。

### 图注与实验时间线自相矛盾
图 6 的四个子图注给出了互相冲突的给药时间：子图 A 写 "IP injection every other day at a dose of 20 mg/kg from day 4"；子图 B 与 C 写 "collected at day 13 with or without AZ505 from day 5"；子图 D 写 "IP injection of AZ505 every other day at a dose of 10 mg/kg from day 10 and local irradiation at a dose of 6 Gy once at day 10"；子图 F 又写 "IP injection every other day at a dose of 10 mg/kg and local irradiation at a dose of 6 Gy once at day 7. The tumor tissues were collected at day 13."。同一项联合治疗实验，照射日在一处是第 10 天、另一处是第 7 天；给药起始日出现第 4、第 5、第 7、第 10 四种写法。这类不一致直接影响可重复性：读者无法确定该按哪一天开始给药。此外图 5A 与图 6A 的瘤体积曲线没有说明统计方法与误差棒含义。

### 动物实验报告规范缺项
本文未按 ARRIVE 关键条目报告：缺每组动物数、缺随机化方法、缺盲法、缺排除标准、缺人道终点、缺饲养环境细节（除 SPF 与自由饮水进食之外）。伦理声明给出两个主体——上海第一妇婴保健院伦理委员会与同济大学医学院实验动物管理与使用委员会——但没有给出任何批号。品系、周龄、性别、来源写得清楚，这是加分项；但仅凭周龄与性别无法评估动物模型的稳态。

### 数据与材料可用性
文本内没有数据可用性声明，没有原始图像、没有代码、没有质谱数据登记号（本文做了 Ku70 甲基化位点的质谱鉴定，按惯例应存入 ProteomeXchange 或至少在补充材料给出肽段表）。抗体清单非常完整，逐个给出货号（如 SMYD2 A6474、Ku70 A0883、pan-mono/di-methylation ab23366、p-STING-Ser366 50907），shRNA 序列、qPCR 引物、DNA pull-down 寡核苷酸、微照射参数（365 nm、16 Hz、65% 输出）、照射剂量率（4.125 Gy/min）均给出，这是本文可复现性最强的一面。缺的是数据层面的开放。

### 细胞系与试剂规范
方法未写细胞系 STR 鉴定与支原体检测；未写支原体清除记录；未写血清批号；未写 AZ505 的溶解溶剂与配制后稳定性。这些在分子肿瘤学论文里是常规项，缺失会被视为降低可重复性。另一方面，作者报告了阴性结果（敲低 SMYD1、SMYD3、SMYD4、SMYD5 不增加 γ-H2AX 灶与彗星尾），这是一项值得肯定的规范行为——多数论文会省略家族成员的阴性筛选结果。

### 伦理与人体材料
本文用到的人体数据全部来自公共数据库（TCGA、TISIDB、TIMER、cBioPortal、Metascape），文本未说明是否因此获得伦理豁免，也未说明数据使用是否遵循相应数据库的授权条款。动物部分有两个伦理主体但无批号。作为对照，同批次的另两篇 Cell death & disease 论文都给出了完整的伦理编号，本文在此项上偏弱。

### 写作质量：可核查的用词与语法错误
摘要第二句 "Mechanically, in response to DNA damage" 应为 Mechanistically；讨论中 "Ku70 is a bone fide partner" 应为 bona fide；讨论谈合成致死时写 "BRAC1/2"，正确写法为 BRCA1/2；讨论写 "peroxisomes proliferator-activated receptor gamma coactivator 1-alpha"，正确名称为 peroxisome proliferator-activated receptor；结果中 "suppress apoptosis and the continuation of cell proliferate" 动词形式错误。统计一节写 "two-tailed Student's t test" 却未说明何时改用方差分析，读者无法复算。

### 结构与信息密度
结果分六节，对应"表型—相互作用—甲基化位点—通路激活—免疫表型—药理与联合"的递进，节标题即结论，结构清晰，是本文的强项。图 7 为机制示意，位置合理。讨论六段中后两段主要是文献比较与推测，篇幅偏长而数据支撑偏少；相较之下，对 3KR 显性负性效应的自我批评只用了两句，本应展开，因为这是全文最需要澄清的方法学边界。

### 署名、贡献与利益冲突字段
文本提供了完整的作者群与单位信息（同济大学医学院、上海市第一妇幼保健院母胎医学与妇科肿瘤研究所、临床转化研究中心），但科学期刊通常要求的三项声明在文本内都看不到：作者贡献分工、基金来源、竞争性利益。对一项以药物（AZ505 来自 MCE）为工具、并主张成药前景的研究，竞争性利益声明显得格外重要。此外，通讯作者标记与 ORCID 均未出现，读者无法确认责任作者。

### 图与图注的规范性
除时间线冲突外，图注还有两处规范问题。第一，多个子图给出 "percent of parent gates"，但正文与图注都没有交代门控策略（先圈 CD45，再圈 CD8？NK 用什么标记？），流式数据因此不可复核。第二，Figure 5C 与 6C 的免疫组化只写 "representative images" 与"统计阳性细胞百分比"，未说明每张切片计数视野数、计数者是否盲法、抗体稀释度（方法中给的是 1:100，属常规）。图 7 的机制示意图信息准确，与正文一致，这一点没有问题。

### 引用与背景陈述的时效
引言在陈述 DDR 抑制剂与免疫监视的关系时，引用的是 KDM4A、EMSY 两项近例，写法上以"已有研究表明"带过，没有系统检索的痕迹。参考文献 55 条，覆盖到本文投稿前的相关工作。作为机制论文，引言不需要穷尽检索，但当讨论把本文放入 PARP、CHK1、ATM 三条既有范式时，读者需要更明确的对照说明：这三条范式各自的必要性问题是如何被证明的，本文与它们的差距在哪里。这一比较本可以写成一段，实际只用了两句。

DeepSeek
