# 老年精神分裂症患者事件相关电位 P300 的临床特征及危险因素（*Brain and Behavior*，2023）
证据基础：全文（*Brain and Behavior*，2023；DOI: 10.1002/brb3.2966，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要与表 3、表 4 是两套互不相干的回归结果

摘要 Results 的后半段列出四个单因素 OR：既往暴力史 0.022（95% CI 0.007–0.067），妄想被害 0.118（0.043–1.763），P300 潜伏期 1.289（1.142–1.673），P300 波幅 0.049（0.021–0.067）。表 3 的对应四行是 0.609（0.452–0.887）、0.118（0.043–1.763）、3.201（1.342–9.673）、0.739（0.601–0.967）。四项里有三项的数值完全不同，只有妄想被害一项的 OR 与区间一致，而它的 P 值在摘要写 .037、在表里写 < .001。

多因素部分同样对不上。摘要写「delusion of persecution, P300 latency, and P300 amplitude were associated with severe violence」并给出 2.211（0.061–4.067，P < .001）、2.006（1.421–2.721，P = .017）、0.067（0.037–0.276，P < .001）；表 4 给出的是 0.412（0.231–0.742，P = .004）、1.206（1.041–1.621，P = .007）、0.367（0.217–0.709，P = .001）。摘要的妄想被害 OR 是 2.211，表里是 0.412，一个是危险因素、一个是保护因素，方向相反；摘要该行的置信区间 0.061–4.067 包含 1，却标注 P < .001，这在任何检验下都不可能同时成立。

这不是排版误差能解释的偏差——12 个数字里有 10 个不同，且方向有正有负。合理的推断是摘要来自一份早期分析、表格来自另一份分析，或者两者分别由不同的人在不同时点填写，最终没有合并。无论原因是什么，读者拿到的是两个互斥的结果集，而论文本身没有提供判断哪一个为真的任何线索（无补充材料、无代码、无原始输出）。

### 引用系统整体失效，正文与文献表无法对应

全文的引文一律写成「(Mccutcheon et al.,)」「(Zhang et al.,)」「(Bochkarev et al.,)」「(Wu,)」这样的形式：没有年份，没有编号，也没有在正文中出现任何数字标记。参考文献表共 24 条，同样没有编号，只有题名，没有期刊名、卷、页与年份。这使得任何一句引文都无法定位到具体文献：文中「Zhang et al.」至少出现三次，分别用于中国精神障碍患病人数、暴力行为定义、以及「患者可能撒谎以争取出院」这一说法，读者无法判断是三篇不同的 Zhang 还是同一篇被重复引用。同理，「Bochkarev et al.」既被用于「攻击组认知损害更重」，又被用于「暴力最突出的表现是 P300 潜伏期延长」。

更具体的一处错配：讨论在解释 BVC 阈值时写「Jeon et al. pointed out that BVC > 2 was more appropriate ... while Lockertsen et al. believed that BVC > 4 was more appropriate」。文献表里与 Jeon 可能对应的条目是「Meta-analysis of P300 and schizophrenia: Patients, paradigms, and practical implications」，这是一篇 P300 的元分析，不可能给出 BVC 的临床阈值。BVC 相关条目在文献表中只有「Short‐term risk assessments in an acute psychiatric inpatient setting: A re‐examination of the Broset Violence Checklist」与「Validity and reliability of the Chinese‐Version of the Brset Violence Checklist」两条，前者对应 Lockertsen 的可能性较大，后者对应正文中的「(Wu,)」。也就是说，支撑分组阈值选择的两个关键引文中，有一个指向了主题无关的文献。

### BVC 的量表描述自相矛盾，分组工具的属性没有交代

`## Subjects` 对 BVC 的描述是「There are six items in this checklist, which would be labeled as 0 or 1 point of each item」，即每项 0 或 1 分、总分 0–6。`## Assessment of BVC` 一节却写「The scale assigns 0 to 1 point to each item according to the existence of the six previously discovered behaviors, and the maximum score of each item is 6 points」——「每项最高 6 分」与「每项 0 或 1 分」直接冲突，若按前者，总分上限应是 36。同一节列出的六个条目是「chaos, provocation, noise, verbal threat, wounding behavior, and destructive behavior」，其中 chaos 与 noise 作为行为条目在语义上难以操作化（是环境嘈杂还是患者制造噪声？），wounding behavior 与 destructive behavior 的界限也不清楚。分组工具的条目定义直接决定 BVC 3–6 分意味着什么，而本文没有给出任何一个条目的操作定义、评定者一致性（kappa）或中文版信效度数据。

BVC 的另一项属性也没有交代：这个工具的设计用途是评估「未来 24 小时」的短期暴力风险，而本文用它给患者贴上一个贯穿整个分析的组别标签，并把该标签当作结局去做回归。一个 24 小时窗口的观察工具能否支撑「严重暴力」这一结局的定义，需要作者说明，文中没有。

### 没有任何报告规范声明，也没有预测模型该有的验证步骤

全文找不到 STROBE、TRIPOD 或任何清单声明。对一篇以「独立危险因素」与「可用于预测」为核心主张的论文，TRIPOD 要求的最低项包括：建模样本与验证样本的区分、事件数与参数比、缺失数据处理、模型完整方程、校准与判别指标、乐观度校正。本文一项都没有：没有报告事件数，没有给出完整回归方程（只有 β 与 OR），没有校准曲线，没有 ROC 曲线下面积，没有内部验证（bootstrap 或交叉验证），没有缺失数据说明。论文也没有流程图，没有说明 2020 至 2021 年间该院老年精神分裂症住院患者的总数、连续入组还是方便抽样、拒访人数。

同一层面还缺一项对「老年」这一人群界定：表 1 的病程为 14.23 ± 3.09 年，与年龄 67.92 岁相减可算出平均起病年龄约 54 岁，即绝大多数是早发精神分裂症进入老年期，而非晚发型。这两类患者在症状结构、认知轨迹与用药史上差别很大，本文没有区分，也没有报告起病年龄。纳入标准只写年龄 60–86 岁，而三组的实际全距上限分别是 75、79、84 岁，没有一组触及 86 岁，说明连纳入标准里的年龄上限都没有被真实执行过。

### 表格与图注的自明性

表 1 的列头是「F/χ2 value」与「p」，但婚姻状况行写成「0.526 2.971」，把两个统计量对调；年龄行写 F = 0.096、P = .909，与三个均值相差近 4 岁、每组标准差 8.7 岁的描述不相容；自愿住院行写「13 (28.43)」，而 13 除以 102 得 12.75%；既往暴力史行写「54 (52.943)」，小数位比其他所有单元格多一位。表注只有「p < .05 was considered as statistically significant」与两行上标说明，没有交代各组 n 的来源、没有交代计数资料用的是 χ² 还是 Fisher 精确检验（`## Statistical analyses` 两种都列了，但表中未标注哪一行用了哪一种），也没有交代连续性校正是否使用。「In work」一行（24/45/70 人，χ² = 1.446，P = .485）没有定义在业与退休的划分依据，而这一变量在老年人群中与家庭支持、经济状况直接相关，被列入表 1 却未进入任何模型。

表 2 的表注只有「p < .05 when compared with the low-risk group」，上标只标在高危组，中危组无上标。正文声称「no difference」的两对比较（高对中、中对低）在表中没有任何统计量，读者无法核对这两个阴性结论。表 3 与表 4 的表注完全相同，都只写「p < .05 was considered as statistically significant」与「CI, confidence interval」，没有交代因变量的编码、参照类别（连续变量以何为单位变化：潜伏期每 1 ms 还是每 10 ms）、样本量与事件数。OR 的可解释性完全依赖这三项，缺一项就无法理解数值大小。

### 伦理、知情同意、数据可得性与资助

`## METHODS AND MATERIALS` 写「The study followed the tenets of the Declaration of Helsinki and was approved by the Ethics Committee of the First Hospital of Hebei Medical University」，无批号。纳入标准第 5 条写「informed consent signed by family members of patients」，即由家属代签，但正文没有说明患者本人的知情同意或 assent 如何取得——对一群能够完成 odd‐ball 任务、能理解指导语并配合五次脑电检查的患者，完全绕过本人同意需要说明理由。同时，纳入标准要求入组前两周停用抗精神病药与镇静药，这一处置对老年患者具有实质风险，伦理审查如何评估该风险，正文没有交代。

数据可得性写「The data sets generated and analyzed during the current study are available from the corresponding author on reasonable request」，在摘要与表格互相矛盾的前提下，这句话实际上把所有核对责任推给了作者本人：外部读者无法自行判断 138 与 308、摘要 OR 与表格 OR 之间哪一套是原始结果。资助信息写「No funding was received for this study」，利益冲突声明为无，这两项是清楚的。作者贡献按六人分工写得分明（三人负责设计与撰稿、三人负责实验与数据分析），但没有指定数据保管人或通讯责任人。

### 无法核实（需补充材料）

138 与 308 哪个是真实样本量，以及被排除者的数量与原因；摘要与表格两套回归结果以何者为准；BVC 每项分值与总分上限；BVC 评定者间一致性；「severe violence」的操作定义、观察期与数据来源；因变量的编码方向与参照类别；连续变量进入模型时的单位；事件数与参数比；模型的校准与判别指标；缺失数据；连续入组与否；起病年龄与早发/晚发分型；停药两周的实际执行与伦理审查意见；伦理批号；患者本人知情同意的取得方式；BVC 阈值敏感性分析。以上均无法从正文核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，但正文末尾保留了「PEER REVIEW」小节，写明「The peer review history for this article is available at https://publons.com/publon/10.1002/brb3.2966」，可确认该刊对本文执行了可公开追溯的评审流程，评审历史本身存放在 Publons，不在 PMC 正文中，因此具体评审意见与轮次无法从所据文本核实。所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，没有页码与期刊页眉页脚，无法从版式判断这是出版方定稿还是接收稿。期刊的评审形式在正文中没有文字说明（仅以链接形式给出），是否开放评审需以该链接内容为准。是否存在预印本、勘误、更正或版本更新，正文与元数据均未提供，无法核实。

DeepSeek
