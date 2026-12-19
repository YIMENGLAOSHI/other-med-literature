# 七氟烷与丙泊酚对腹腔镜手术围术期内源性一氧化氮代谢的影响（*Journal of Healthcare Engineering*，2021）
证据基础：全文（*Journal of Healthcare Engineering*，2021；DOI: 10.1155/2021/6691943，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 「提高 8%」这一核心量化结论在全文没有来源

标题为「3.3. Experimental Data Collection」的一节写：「Get the patient's physical signs 30 minutes to 90 minutes before surgery, use sevoflurane and propofol to treat patients between 20–40 years old, and patients after use can improve the success rate of surgery by more than 8%.」第 5 节结论又写：「the therapeutic effect of sevoflurane compared with propofol on endogenous nitric oxide metabolism in laparoscopic surgery is about 8% higher than that of propofol.」

两处 8% 都没有给出计算过程：没有定义「success rate of surgery」由哪些指标构成，没有给出两组的成功率数值，也没有给出这个百分比的置信区间。第三处的表述在语义上还是回环的——「七氟烷与丙泊酚相比……比丙泊酚高 8%」，比较的另一端就是丙泊酚本身，句子没有说清是七氟烷相对丙泊酚高 8%，还是某一项代谢指标高 8%。更根本的是，被比较的对象「对内源性一氧化氮代谢的治疗效果」在全文没有测量（见第一遍），所以这 8% 既不是实测差值，也不是模型估计值，它只是结论段里的一个形容词的数字版本。

摘要的策略与此一致：通篇用「good effect」「fairly reliable and effective」「very beneficial to the operation」「can have a good impact」这类评价词代替结果，唯一的量化表述就是那个 8%。当一篇文章的核心结论只由评价词与一个无来源的百分比构成时，它提供的不是证据，而是主张。

### 声称双盲，但两种药物的给药途径使患者设盲不可能成立

摘要写「patients were asked to use sevoflurane and propofol to conduct double-blind experiments on their own drug effects」，标题为「2.4.1. Experimental Design before Anesthesia」的一节写「The patients and the doctors who scored were not clear about the group they belonged to」。

这两句话都描述不了实际操作。七氟烷经挥发罐吸入，丙泊酚经静脉靶控输注，给药途径本身就把分组暴露给患者与实施麻醉的医师；在 P、E、EP 三组的设计里，暴露更彻底——三组的差异之一正是注射痛的发生率（「the incidence of hypotension, respiratory depression, tongue base retroversion, and injection pain in groups E and EP was lower than that in group P」），而注射痛只能由清醒或半清醒的患者即时报告，报告者必然知道自己接受了静脉注射。因此「双盲」最多只能对某一位 MMSE 评分者成立，而文中连这位评分者是谁、如何做到不知情都没有交代。

这是一处会直接影响结论强度的自陈：如果评分者设盲不成立，4.3 的 VAS（患者自报）与 4.4 的睁眼、拔管时间（由医护人员记录）都处于开放状态，两组之间的差异无法排除期望效应与记录偏倚。而文章在摘要中把「double-blind」当作方法学优点写出，等于把一个未执行的设计写成了已执行。

### 「nitrogen oxide」与「nitric oxide」在文中指两个不同的分子

标题、第 3 节标题与 4.5 节标题一律写「nitric oxide」（一氧化氮，NO），摘要的结果段与结论段则写「nitrogen oxide」与「endogenous nitrogen oxide metabolism」。在麻醉学语境里，与七氟烷、丙泊酚并列讨论的「nitrogen oxide」通常指向氧化亚氮（nitrous oxide，N2O），那是另一种吸入麻醉气体；而 nitric oxide 是内皮衍生的信号分子。两者在化学上、在临床用法上都不同。

文章没有在任何一处说明这两个词是同义使用还是有意区分。这直接决定读者能否知道研究的是哪一个对象：若指 NO，则「内源性代谢」应落在 L-精氨酸-NOS 通路或硝酸盐/亚硝酸盐水平上；若指 N2O，则「内源性」一说本身不成立，因为 N2O 是外源给予的气体。文中两种写法交替出现而无一处界定，使得标题所承诺的变量在概念层面就没有被固定下来。

### 作者自己声明「本研究没有使用数据」

文末的 Data Availability 一节只有一句：「No data were used to support this study.」

这是一句罕见的、也是决定性的自陈。它与全文所有以「The blood glucose of sevoflurane group at 30, 60, and 90 minutes after operation was significantly different from that before operation (P < 0.05)」「the cumulative requirement of fentanyl at 24 hours after operation (364.4 ± 139.1 vs. 529.3 ± 237.9 μg, P=0.002)」形式给出的结果直接冲突：要么这些数字来自某项研究的数据，那么声明是错的；要么确实没有数据，那么这些数字没有来源。无论取哪一种解释，引用者都无法把这些结果当作可核查的观测。

与这句声明并列的还有作者贡献一节：「Xiaoqing Zhang contributed equally to this work as co-first author.」句中「equally ... as co-first author」意味着至少存在两位同等贡献的第一作者，但全文只出现这一位，也没有通讯作者、单位与分工；元数据记录的作者是另一位。作者身份与贡献声明在文本内部就无法自洽。对一项涉及患者麻醉与围术期结局的研究来说，这已经不是格式问题。

### 没有对照组、没有随机化的可执行描述、没有终点层级

文中的「对照」只有药物之间的互为参照，没有安慰剂组、没有空白对照、没有历史对照。随机化只有一句「The patients were randomly divided into two groups according to the data table」，既没有说随机数字由谁生成、如何隐藏分配，也没有说是否分层（年龄、体重、手术类型都会显著影响麻醉药用量）。4.4 节反过来把年龄当作分层变量分析（「In each group, with the increase of age, the time of eye opening and extubation gradually prolonged」），说明年龄是一个已知的强影响因素，却没有进入随机化或校正。

终点层级也不清楚。一篇文章只能有一个主要终点，本文的候选终点至少有六个：血糖、低血压/呼吸抑制等不良反应发生率、VAS 与芬太尼用量、睁眼与拔管时间、淋巴结清扫数、手术时间。每一节各自报告一个「有统计学差异」的次要终点，没有任何一处说明哪个是预先设定的主要终点。这种结构容易产生选择性报告：差异不显著的比较被以「There was no significant difference」一句带过（如 4.2 中「no significant difference in bradycardia, myoclonus, and postoperative dysphoria among the three groups」），而显著的那些被单独成节。

### 结论的外推范围大于数据范围

第 5 节把结论写成「the use of sevoflurane and propofol in laparoscopic surgery is helpful for doctors to grasp the patient's physical signs」，对象是「腹腔镜手术」这一整类操作。但正文涉及的人群至少包括三类：宫腔镜下的妇科手术（「endometrial polypectomy, intrauterine adhesions decomposition, IUD removal, submucosal myomectomy」）、需要盆腔与腹主动脉旁淋巴结清扫的恶性肿瘤根治术（4.5 节）、以及「20–40 岁」的年轻患者（3.3 节）。这三类人在气腹时间、体位、失血量与合并症上差别极大，而文章的结论没有对任何一类作限定。

「20–40 岁」这一限定还与 4.4 节冲突：该节按年龄分组比较睁眼与拔管时间，并得出「with the increase of age, the time of eye opening and extubation gradually prolonged」，若全部病例都在 20–40 岁之间，年龄梯度的跨度不足以产生「F = 568.81∼728.63」这样量级的组间差异。这两处描述指向的不是同一批病人。

### 无法核实（需补充材料）

8% 的计算依据与「success rate of surgery」的定义；随机化的具体实施；盲法的对象与范围；伦理批号、知情同意与试验注册；病例来源、时间段与纳入排除标准；各组的 n；一氧化氮（或氧化亚氮）的检测方法与时间点；Figure 1 至 Figure 4 的内容；表 1 的列名与统计量；作者列表与贡献分工；本文与 Introduction 中提到的 Bagia、Chambers、Hida、Takahashi、Kopman 与 Naguib 等研究的具体关系。以上均无法从正文核实。

DeepSeek
