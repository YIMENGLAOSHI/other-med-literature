# 糖皮质激素治疗对低血压心力衰竭住院患者指南导向药物治疗滴定的影响（*International Journal of General Medicine*，2021）
证据基础：全文（*International Journal of General Medicine*，2021；DOI: 10.2147/IJGM.S341153，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 基线表把均值、中位数与置信区间混在同一行

Table 1 的年龄写作"52.00 (38.25–65)"——中位数与四分位；同一变量的分层结果却写"50.40 ± 16.92"与"56.36 ± 16.43"——均值与标准差。收缩压一行写"94.49 (93.09–95.89)"，括号里是均值的 95% 置信区间；舒张压写"60.66 (59.29–62.02)"，同样是置信区间；而心率写"74.5 (71.6–77.4)"，也是置信区间。同一张表里，年龄用四分位、血压用心率的置信区间、其余变量用均值±标准差，却没有一行说明括号里到底是什么。

更麻烦的是正文与表格对不上：`Results` 写"the systolic blood pressure was 94.71 ± 8.35 mmHg"，Table 1 写 94.49（93.09–95.89）。两个数都不大，但一个是均值±标准差，一个是均值与置信区间，读者无法判断哪一个是分组的、哪一个是全队列的。

### 图注里同一个符号被定义了两次，含义不同

Figure 1 与 Figure 2 的图注都写"#Compared with baseline, P < 0.05; $Compared with the 7th day, P < 0.05; *Compared with the 14th day, P < 0.05"，而 Figure 2 的图注里"$"又被定义为"Compared with the 2nd day"。也就是说，同一个"$"在同一篇论文的两张图里指两个不同的比较对象。

更根本的问题是，Figure 2 的图注与 Figure 1 的图注几乎逐字相同（连符号定义与句序都一样），只在末尾换了指标名称。两个图分别展示的是不同指标（心功能相关指标与实验室指标），图注却共用一套没有区分时间点的符号说明。读者若只看图注，无法知道某个"#"是与第 7 天还是与基线比较。

### 摘要与方法对同一组基线值给出两个数

摘要写"the mean arterial blood pressure increased from 74.06 ± 7.81 to 78.85 ± 7.91 mmHg"，正文写"the average heart rate decreased by 6 beat per minute (bpm) (0.5–16 bpm)"，即由 74.5 降至 68。方法段则写"the systolic blood pressure was 94.71 ± 8.35 mmHg, the diastolic blood pressure was 60.66 ± 8.35 mmHg"——收缩压与舒张压用了完全相同的标准差 8.35，这在生理数据里几乎不可能，提示其中一个是复制粘贴的结果。

同一段还写"the mean LVEF was 28.92 ± 8.06%"，第 28 天为"33.86 ± 8.76%"，而摘要只写"LVEF was improved"未给数值。摘要与正文在"给药前后差值的表述"上采用了不同口径（一个是"下降 6 次/分（0.5–16）"，一个是"从 74.5 降至 68"），读者需要自己确认两者是否一致。

### 伦理批准机构与作者单位之间的关系没有交代

`Ethics` 段写"The hospital medical ethics committee approved the study protocol, and written informed consent was obtained from each patient"，`Patients and methods` 又写患者"admitted to our institute"，而伦理批准被具体写作某医科大学第一医院的伦理委员会。本文的通讯作者单位与批准机构是否为同一家、若不同则样本来源与批准机构如何对应，文中没有一句说明。

对回顾性研究，知情同意的取得方式同样需要说明：是住院期间签署、还是出院后补签、是否有患者已死亡而由家属代签。144 例中有 10 例住院死亡，这部分人的"书面知情同意"如何取得，正文未提。

### 讨论的标题结构与内容不匹配

`Discussion` 以"Glucocorticoids could improve the inotropic function of the heart"这样的标题式句子开篇，随后展开的是血压、心率、LVEF、利尿反应四组数据；接着写"Glucocorticoids could improve the tolerance of up‐titration of GDMT"，展开的是剂量中位数；再往下写"The safety of glucocorticoid treatment in patients with HF"，而这一部分的全部内容是"the incidence of severe adverse events associated with glucocorticoid treatment is low"一句判断。

三段之间没有对"正性肌力"与"耐受滴定"这两个机制做区分：前者是心肌收缩力的改变，后者是血压维持下的剂量递增，两者可以独立发生。把四组数据都归到"正性肌力"名下，使讨论的因果层次变得模糊。

### 结果段把四组数据的因果关系写成了同一件事

`Results` 在描述四个时间点的变化时，反复用"improved significantly"连接不同指标：利尿反应改善、血压改善、心率改善、LVEF 改善、剂量改善。五个"改善"并列，读起来像一条因果链（利尿→血压→耐受滴定→剂量上升），但文中没有任何中介分析或路径分析支持这一顺序。

更实际的是，五项指标的变化幅度与临床意义并不对等：LVEF 从 28.92% 升至 33.86% 是五个月的绝对提升，仍在 35% 以下；卡托普利等效剂量中位数从 0 升至 12.5 mg/d，离任何目标剂量都很远。把这些并列称为"改善"，会让读者高估治疗强度。

### 无法核实（需补充材料）

STROBE 清单是否随投稿提交；筛查与排除人数；靶剂量数值；激素种类、剂量与减量方案；等效剂量换算系数；收缩压与舒张压标准差相同是否为录入错误；Figure 1 与 Figure 2 的符号定义；10 例死亡患者的知情同意方式；伦理批号；资助来源、作者贡献与数据可得性——正文与可见材料均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 `peer_reviewed` 记录；所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为定稿还是接收稿。正文未交代期刊采用何种同行评审模式，也没有致谢审稿人的段落；`Disclosure` 只有利益冲突一句。文本中未见预印本编号、勘误或更正说明；这是一篇 2021 年的单中心回顾性研究，若出版方后续就更正过基线数据或图注，在这份 HTML 中无法体现，只能记为无法核实。

DeepSeek
