# 河北男性工人酒精使用障碍的患病率、危险因素与代谢影响（*Substance Abuse Treatment, Prevention, and Policy*，2025）
证据基础：全文（*Substance Abuse Treatment, Prevention, and Policy*，2025；DOI: 10.1186/s13011-025-00669-3，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 同一段体力活动描述被贴了两次

`## Behavioral and lifestyle assessments` 一节的后半段是「Physical activity was assessed using the short form of the International Physical Activity Questionnaire (IPAQ-SF), which evaluates activity levels over the last 7 days. Total physical activity was calculated in metabolic equivalent of task (MET) minutes per week.」而紧接着的 `## Metabolic and physical assessment` 一节开头，同样两句一字不差地又出现了一遍，之后才转入空腹采血与血压测量的描述。这说明稿件在拼接时把同一段落重复粘贴，且没有人在校对时发现。同类痕迹还有几处：表 1 把「文盲 1 人」写成「1.0(0.3)」，即把计数写成带小数的形式；正文出现「FSG」（应为 FBG，空腹血糖）；`## Statistical analysis` 写「median (interquartil range)」，拼写缺一个 e。这些细节单独看都是小事，但它们共同说明一件事：这篇论文的数值表格与正文之间缺少一遍逐字核对。

### 表 4 没有交代数值是均值还是中位数

表 4 的表头是「Total/average value U P」，列内数值一律写成「21.7(14.0)」「4.9(1.5)」这样的形式。`## Statistical analysis` 说正态分布资料用 mean ± SD、非正态用 median（四分位间距），分别用 t 检验与 Mann-Whitney U 检验比较；表 4 给出的是 U 值与 P 值，说明走的是非参数路径，那么括号里应是四分位间距。但表 1 的年龄写作「31.0(10.0)」，表 4 的 ALT 写作「21.7(14.0)」，两者格式完全一样，读者无法从版式上区分。表 4 的 15 个指标里，AST（P = 0.052）、HDL（P = 0.066）、肌酐（P = 0.074）、收缩压（P = 0.144）、尿素氮（P = 0.517）不显著，正文只挑显著的五项写成一句话，读者若不看表就不知道还有五项没有差异。表格自明性要求列头标明统计量名称、单位与离散度定义，这张表三条都缺。

### 表 5 有一行是不可解释的输出，却没有提示

表 5 的「Type of wine」行：β = −15.932、Wald = 0.000、P = 0.999、OR = 0.000、95% CI 上限栏为空。这是零单元格导致的完全分离，任何一个统计软件都会输出这样的结果，任何一位审稿人也都会要求处理。文中没有表注提示，正文 `## Multivariate analysis on risk factors of male problem drinking` 只说「the preference for moderate-strength liquor were significant risk factors」，对葡萄酒一行完全不提。同一张表还缺三样东西：模型的样本量（是否 665 全部进入）、拟合优度（Hosmer–Lemeshow 或 −2LL）、判别力（AUC）。表注只有「OR: odds ratio; CI: confidence interval」一句，连参照类别都没有在表内标出——读者要从正文的括号里才知道「ref = No smoking」「ref = Once a month」「ref = beer」。

### 摘要与标题承诺了正文没有给出的数字

标题写「Prevalence, risk factors, and metabolic implications」，摘要写「we diagnosed alcohol dependence and abuse in a sample of 665 male workers, categorizing them into a non-problem drinking group (n = 339) and a problem drinking group (n = 326)」。整篇论文没有任何一处给出患病率的点估计与 95% 置信区间，也没有说明这个比例的分母是「饮酒者」而非「男性工人」。摘要同样没有提到「非饮酒者被排除」这一关键设计——排除标准的第一条就是「individuals who consumed alcohol less than once a year (non-drinkers)」。读者若只读摘要，会得到一个「665 名男性工人中近半数患酒精使用障碍」的印象，这个印象与研究的实际抽样框不符。这是摘要与设计之间最需要修正的落差，也是这篇论文最容易被误引的地方。

### 报告规范、流程图与数据可得性

全文未声明遵循 STROBE，也没有提供横断面研究的流程图。筛查 1058 人、最终分析 665 人，中间少了 393 人，这 393 人里女性、非饮酒者、重性精神病、其他物质使用障碍、拒访各多少，正文一个字都没有。对患病率研究而言，这张流程图不是格式要求，而是结论的一部分：分母的构成决定了 326/665 能否被称作患病率。数据可得性写「Data is provided within the manuscript」，而正文里能查到的只有汇总表格；665 人的个体数据、自制问卷、SCID 访谈记录、量表计分脚本都没有公开，也没有存储库链接。第三方无法复算任何一个 OR，也无法核对量表分界值的应用是否正确。

### 注册、伦理与作者贡献

`## Subjects` 与 `## Human ethics and consent to participate` 两处都写明伦理批准单位为河北医科大学第一医院，全部受试者签署书面知情同意，并在中国临床试验注册中心注册（No. ChiCTR-ICC-15007244，注册日期 2015/10/20），注册时间早于 2016 年的数据采集，这一点是规范的。需要提出的是注册号前缀「ICC」属于干预性试验的注册类型，而本文是横断面观察研究，文中没有任何一句说明这一差异，也没有说明注册记录中的研究类型与实际设计是否一致。资助来源列了三项（河北省引进国外智力项目 YZ201801、河北省精神心理疾病临床医学研究中心 199776245D、河北省重点研发计划 21377711D），利益冲突声明为无，作者贡献按角色分工写得具体，这三点在本批篇目中属于较完整的。缩写的首次定义则不全：CESD 在正文写作 CESD，而该量表通行写法是 CES-D；「Highly liquor」「Moderate liquor」不是规范英文，读者难以判断其对应的酒精度区间。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，无法据此确认评审结论。所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，也无法从版式判断文本属于出版方定稿还是接收稿；文本保留了 Springer Nature 的 Publisher's note，可确认已进入正式出版流程。期刊采用何种评审形式（开放评审、单盲或未声明）在正文中没有交代。是否存在预印本、勘误或更正，正文与元数据均未提供，无法核实。

DeepSeek
