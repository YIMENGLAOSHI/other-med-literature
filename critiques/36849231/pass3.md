# 锁定T形钢板内侧开放楔形胫骨高位截骨术后手术部位感染的发生率与危险因素（*International Wound Journal*，2023）
证据基础：全文（*International Wound Journal*，2023；DOI: 10.1111/iwj.14124，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 缩写表本身就是错的

文首 `## Abbreviation` 一节把 CI 释义为"confidential interval"，正确写法应为 confidence interval，正文统计段也同样写成"95% confidential interval"。ASA 被拼成"American Society of Anaesthesiologists"（拼写与通行全称不一致），BMI 释义为"body mass index"却未在该节列出 T 形钢板型号。缩略语表罗列了 LCWHTO、FBG、RBC、WBC、COPD、IKDC 等十余项，但正文对这些词的使用并不统一：`RESULTS` 一节写"morbidity obesity (≥32 kg/m2)"，讨论里又写"morbid obesity patients"。一份把"置信"写成"机密"的缩写表，会让读者对全文数字的校对质量产生合理怀疑。

### 表格引用出现在与内容无关的位置

讨论中讲吸烟机制与本院戒烟政策的那一段，段末突然出现"(Tables 1 and 2)"。这两张表分别是单因素基线与多因素模型，与"戒烟时点"这一句毫无关系；而真正需要指向 Table 1 的 `RESULTS` 一节（"Univariate analyses showed significant difference..."）反而没有标注表号。抽取文本中四张表均以无编号的标题行呈现（"Univariate analysis of baseline characteristics between patients with and without SSI""Independent risk factors identified by multivariate logistic regression analysis for SSI after MOWHTO"等），读者只能凭"Table 1 and Table 2"这一处线索去猜哪张是哪张。

### 表内百分比与所给分母不能相乘回去

除肥胖行之外，Table 1 还有几处需要核对。BMI 一行的均值在两组都是 27.4（27.4 ± 3.5 与 27.4 ± 3.1，P=.936），而"morbidity obesity (BMI ≥32 kg/m2)"却给出 56 例与 6 例，两个数字都无法用该表的任何分母还原。骨移植一行"No 129 (22.0) / Autologous 103 (17.6) / Allogeneic/artificial 354 (60.4)"合计 586，与 SSI 列的"3 (10.0) / 2 (6.7) / 25 (83.3)"合计 30 相符，说明这两列的分母本身是对的——问题集中在肥胖行，而不是整张表。作者若在投稿前做一次行合计校验，这类矛盾本可以在排版前截住。

### 数字与符号的排版损耗

正文与表格中多处上标丢失："BMI ≥32 kg/m2""*109 /L""WBC (*109 /L)""1.4‐10.2"这类区间用连字符而非 en dash。手术时间写作"121.7 ± 60.5"分钟、标准差接近均值的一半，提示分布右偏，但方法里只写了 Shapiro–Wilkes 检验，未说明该变量最终用 t 检验还是 Mann–Whitney。`RESULTS` 一节写"an average of 26.2 (range, 2‐97) for one surgeon"，缺主语（应为每名术者的平均手术量），这类残句在讨论中还有多处，例如"because of asymptomatic conditions (eg, hypertension) existing in a certain proportion of population"。

### 伦理、资助与数据可得性的表述

`ETHICS STATEMENT` 写"The study protocol was approved by the ethics committee of the First Hospital of Hebei Medical University"，而研究对象来自"The First and The Third Hospital of Hebei Medical University"两家医院；第三家医院的伦理审批未提及，这在双中心研究里是一个实质缺口。优点是方法段明确写了伦理委员会"waived the requirement for informed consent due to the use of deidentified data"，这比只写"获得批准"更清楚。资助为河北省医学科学研究课题（20211310），未说明资助方角色。`DATA AVAILABILITY STATEMENT` 写"In accordance with institutional policy for patients' medical records, data used in this study are not open to public, but will be available upon motivated request"，把不可公开归因于机构政策，同时留下一个模糊的申请通道。

### 讨论与本研究的比较全部是跨研究拼贴

讨论首段把 4.2% 放进文献区间"Our observed 4.2% rate of SSI after MOWHTO was within the range of reported rates (0%‐18%) in literature, representing the median level"，随后引"a recent study specifically investigating SSI after MOWHTO that reported a rate of 3.6%"。这两句的比较对象，其随访时长、SSI 定义（是否含浅表、是否限定 30 天）、分母（膝还是人）都不同，文中没有逐项对齐。截骨量那一段同样如此：Nelissen 的"osteotomy size >10 vs ≤10 mm (60% vs 34.5%)"统计的是"complications"总体而非 SSI，Zhao 的"1.7‐fold increased risk"基于 114 例，本文的 OR 2.8 基于 708 膝——三个数字被并排放进同一段，读者会以为它们可以直接互证。

对一篇以"发生率与危险因素"为题的论文，最需要说清的是"我的定义与他们的定义差在哪里"，而不是"我的数字落在他们的区间里"。区间跨度 0%–18% 本身已经说明这些研究不可比，把它当作定位依据，是把异质性当成了背书。

### 结果的呈现顺序与"主要结果"错位

`RESULTS` 开头是样本量与人群构成（"There were 616 patients with 708 procedures... including 138 males and 478 females, with an average of 57.3 ± 8.0 years"），随后才是 SSI 的发生与治疗，接着是单因素，最后是多因素。这个顺序本身合理，但摘要把顺序倒了过来：先给三个独立危险因素，再给 4.2%。对一篇标题即为"Incidence and risk factors"的论文，发生率应当是第一个被交代的结果，且应当同时给出浅表与深部的分子分母（26/708 与 4/708，或 26/30 与 4/30）；摘要只写"30 (4.2%) cases of SSI occurred, with 0.6% rate for deep SSI and 3.6% for superficial"，读者需要自己换算 0.6% 与 3.6% 的分母是 708 还是 30。

同样地，`RESULTS` 里"there were 30 operated knees in 30 patients"这一句把分母藏在"operated knees"里，而后文所有比较都按 30 例患者进行；这一处是全篇单位混乱的源头，却没有一句说明"30 例患者各只有 1 个膝关节发生感染"。

### 无法核实（需补充材料）

STROBE 清单是否随投稿提交；两中心各自的伦理批号；筛查总人数与按五条排除标准逐级剔除人数；"missing data on variables of interest"所指的具体变量与例数；Table 1 肥胖行的原始计数；多因素模型逐步法的每一步记录；27 名术者的手术量与 SSI 对应关系；随访电话的应答率与失访处理；个体水平数据与分析代码——正文与可见材料均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 `peer_reviewed` 字段，所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，故无页码与期刊页眉页脚，无法据版式判定其为定稿还是接收稿。正文未交代期刊的同行评审模式，`AUTHOR CONTRIBUTIONS` 只写各作者分工（"Xiaoguang Yu conceived and designed the study... Wei Dong performed the analyses"），没有审稿流程信息。文本中未见预印本、勘误或更正声明；`CONFLICT OF INTEREST` 写全部作者声明无冲突。是否存在版本更新、补充材料是否公开，在这份 HTML 中无法确认。

DeepSeek
