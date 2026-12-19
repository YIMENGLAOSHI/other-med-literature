# 夜班工作对早年经历地震应激成人代谢综合征的影响（*Frontiers in Public Health*，2023）
证据基础：全文（*Frontiers in Public Health*，2023；DOI: 10.3389/fpubh.2023.1139113，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 显著性水平的定义写反了

`## Statistical analyses` 的最后一句是「A two-sided value of p greater than 0.05 was of statistical significance.」按字面读，凡是 p 大于 0.05 的结果都算显著。这与全文的实际判断完全相反：作者把 p = 0.005、0.012、0.015、0.030 当作显著，把 p = 0.210、0.247、0.833 当作不显著。也就是说，正文的做法正确、写出来的规则错误。这类错误在方法学段落里最危险——它是读者判断「作者是否理解自己在做什么」的第一道关口，也是复现者按图索骥时最容易踩空的地方。同一节还有两处小问题：「Multivariate logistic regressions were used to identify factors that influence MetS」没有交代变量筛选方式与进入标准；「The expression of measurement data was made using the mean and standard deviation (SD)」之后跟的是「One-Way-ANOVA」，但没有说明是否检验过正态性与方差齐性。

### 表号引用错位，摘要的比较对象也错位

`## Multivariate logistic regression analysis of MetS risk factors` 之后的正文写「Current smokers showed a higher risk (p = 0.030, OR = 1.520, 95%CI = 1.042, 2.218; Table 2) of MetS」。这个 OR 出自表 3，表 2 是白班与夜班的粗率比较，两者内容完全不同。同一段的另外三句（性别、睡眠不足 7 小时、产前暴露）都正确标注为 Table 3，只有吸烟这一句标错，说明是逐句填写时的手误，而非系统性错误。对一篇只有三张表的短文，这类错位会让读者在核对时反复来回，也说明校样阶段没有做过表号与正文的一一对照。

摘要 Conclusion 的第二句是「Smoking and sleeping less than 7 h have a higher risk of MetS than the control group」。这里的 control group 在本文语境中特指「未经历地震的对照组」（`## Subjects` 明确写「The control/no exposure group includes participants who were born between July 29, 1977 and April 28, 1978」）。但吸烟与睡眠时长的比较是组内的（当前吸烟对从不吸烟、<7 小时对 7 小时），与地震暴露分组无关。把两个不同维度的参照混为一谈，会让只读摘要的人以为吸烟者是与地震对照组相比较。

### 表格自明性不足，三张表各有缺口

表 1 的统计量列头写作「Test value P」，没有区分 χ² 与 F；年龄行用 F，其余分类变量行用 χ²，读者需自行判断。表注只有「Bold values means P < 0.05」，没有说明计数资料用 χ² 还是 Fisher 精确检验、连续资料是否做过方差齐性检验。值得注意的是，年龄行被加粗了——作者自己看见了 P < 0.001，却没有在 `## Limitations` 里提一句年龄，这使加粗本身成了一种自我指认：显著性是知道的，混杂是不处理的。

表 2 的列头是「No MetS MetS χ2 P」，六行分三组排列，但没有给出每组的合计与行百分比的分母；「Day shift 203 (83.9) 39 (16.1)」这样的写法需要读者自己确认 203 + 39 = 242 与表 1 的「Day shift 242 (68.6)」一致。表 2 的表注只有「Bold values means P < 0.05」，没有说明这三次比较是否属于预设的亚组分析、是否做过多重性校正。

表 3 缺参照行（睡眠 7 小时）、缺截距、缺样本量与事件数、缺拟合优度；性别行把 Male 与 Female 并列却只给一组系数；饮酒与睡眠障碍在正文中被声称为自变量，表中却没有对应行。表注只有「Bold values means P < 0.05 or the difference is statistically significant」——后半句是同义反复。

### 术语、拼写与版式暴露了编辑流程的松弛

全文有多处英文表达不成立或拼写错误，逐一列出并非吹毛求疵，因为它们集中出现时反映的是同一件事：稿件在提交前没有经过语言与格式核对。摘要 Methods 写「All subjects work as miners for the Kailuan Mining Group and were born were living in Tangshan」，一句话里出现两个谓语动词，语义无法解析。`## Sleep evaluation` 用小标题写 PSQI，正文却写成「a PQSI score over seven」，同一段前后两个缩写不一致。表 1 的「Alchol use」拼写错误。`## Physical measurements` 写「with an inelastic tape 1measure without compressing the body tissue」，中间混入了一个多余的「1」。引言写「Both genetic and environmental elements such as the in the utero environment」，句子残缺；写「The prevalence of MetS among younger individuals (aged 20–39 years) has recently increased significantly (from 16.2 to 21.3%)—especially among older individuals between 2011 and 2016」，括号内的年龄段与破折号后的限定互相矛盾。讨论写「Another inconsistent found that night shift work, and sleep duration per night and day had no association with the higher odds of having MetS」，主谓不完整，读者无法判断「Another inconsistent」指的是另一项不一致的研究还是另一处不一致的发现。

版式上还有一个可核实的痕迹：`## Statistical analyses` 写「sleep disorder，working shift」，结果正文写「F = 372.696，P<0.001」，讨论写「In our sample，females were less likely」，三处都使用了全角逗号，而其余位置是半角。全角与半角混排通常出现在中文环境下的写作与复制粘贴过程中，说明部分段落是在中文输入法状态下直接写的。

### 讨论内部存在成段的自我重复

`## Introduction` 写「The Dutch Famine Birth Cohort Study found that the children born to women who suffered famine during pregnancy are more likely to have several symptoms of MetS including insulin resistance, dyslipidaemia, obesity, and hypertension.」`## Discussion` 写「The result of this study conforms to the findings of the Dutch Famine Birth Cohort Study, which observed that kids of pregnant women exposed to famine presented with various characteristics of MetS including obesity, dyslipidaemia, hypertension, and insulin resistance.」两句话的内容完全相同，四个症状以不同顺序重排了一遍，后者只是加了一个「conforms」。同类重复还有：引言写「MetS is estimated to affect about 25% of the global population」，讨论没有出现对应重复，但引言的这一段与随后关于美国患病率、中国患病率的段落之间也缺少逻辑过渡，读起来像是从另一篇稿件的引言中截取的片段拼接而成。

`kids` 这个词出现在讨论的学术段落里，与前后的语域不符；同一段还有「Here, we focus on subjects who clearly meet the MetS diagnosis criteria」，而 MetS 判据中的第 2 条（2 小时血糖）在本研究中并未测量，用「clearly meet」形容一个含未测条目的诊断，语气与证据不匹配。

### 报告规范、流程图与样本流

全文没有声明 STROBE 或任何清单。没有流程图。样本流只有一个自然段的文字叙述（928 人符合条件并同意，58 人被排除，870 人纳入分析），其中「Employees of the Kailuan Mining Group were scanned」这一句之前没有任何数字，读者无法计算应答率。排除的三类（10 人缺睡眠与地震暴露数据、17 人母亲孕期有其他应激、31 人拒绝采血）相加正确，但 31 名拒采血者是在完成问卷与 PSQI 之后退出的，其问卷数据已被采集却整体丢弃，作者既没有说明是否做过比较，也没有说明这些人的 MetS 状态能否从病历获得。

缺失数据没有报告：870 人中有多少人在腰围、血压、血脂、血糖的任一项上存在缺失、如何处理，正文一字未提。

### 伦理、资助与数据可得性

这一篇在这些方面是本批中较完整的：`## Ethics statement` 给出了明确的批号「No 2014005」，说明研究经河北医科大学第一医院伦理委员会审查批准，受试者签署书面知情同意；`## Funding` 列出六项资助（河北省科技计划 SG2021189、河北省精神心理疾病临床医学研究中心 199776245D、河北省科技计划 21377711D、河北医科大学临床研究创新团队 2022LCTD-A1、河北省财政厅引进国外智力项目 YZ202204、河北省卫生健康委医学研究课题 20210418），编号齐全；利益冲突声明为无。

不足在数据可得性：声明写「The original contributions presented in the study are included in the article/supplementary material, further inquiries can be directed to the corresponding author」，但 PMC 正文页面没有任何补充材料，正文中也没有个体数据、CTQ 与 LES 的计分规则、班次记录或分析脚本。在核心结论依赖单格比较的情况下，原始数据的不可得使外部复核无从开始。此外，伦理批号 2014005 的年份（2014）与调查期（2014 至 2015 年）吻合，这一点是自洽的，值得指出。

### 无法核实（需补充材料）

STROBE 清单是否使用；被接触与邀请的总人数；各变量缺失比例与处理方式；31 名拒采血者的特征比较；夜班年限与轮转方式；交互项检验与多重性校正；CTQ 与 LES 的分布及为何未进入模型；母亲孕期疾病的核实方式；MetS 判据第 2 条（2 小时血糖）的实际执行情况；表 3 中饮酒与睡眠障碍的行；模型的截距、事件数与拟合优度；补充材料是否存在。以上均无法从正文核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，无法据此确认评审结论。所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码，也没有期刊页眉页脚，无法从版式判断这是出版方定稿还是接收稿；文本保留了 Frontiers 的 Publisher's note，可确认已进入正式出版流程。正文末尾没有「PEER REVIEW」小节，也没有评审历史链接，期刊采用何种评审形式（开放评审、单盲或未声明）在正文中没有交代，无法核实。是否存在预印本、勘误、更正或版本更新，正文与元数据均未提供，无法核实。

DeepSeek
