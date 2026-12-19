# HALP 评分与 III 期肺鳞癌根治性放疗患者预后的相关性（*Journal of Thoracic Disease*，2024）
证据基础：全文（*Journal of Thoracic Disease*，2024；DOI: 10.21037/jtd-24-1513，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 声明了 REMARK，但 REMARK 的关键条目没有落地

Introduction 末句写"We present this article in accordance with the REMARK reporting checklist"，Supplementary 也写"The authors have completed the REMARK reporting checklist"。声明本身值得肯定，可对照 REMARK 的核心条目，至少四项未见执行：标志物的测量与质量控制（血常规的检测平台、批间差、是否同批检测）、界值的预设依据（本文由 X-tile 事后搜索，属探索性，未标注为探索性）、多变量模型的完整设定（只写"with backward selection"，未说明入选与剔除的 P 阈值、事件数、缺失处理）、以及研究流程的逐级例数。Figure 3 题为"Flow diagram"，正文只有一句"A total of 206 patients with stage III LUSC treated with radical radiotherapy were included in this study"，筛查了多少例、因何排除多少例，一个字也没有。流程图若只有终点数字，就失去了 REMARK 要求它的意义。

### 图表标题与统计术语的系统性误用

Table 2、Table 3、Table 4 的表头都用"aHR (95% CI)"，其中 Table 2 明确是单因素分析，aHR（adjusted hazard ratio）在此处是错误标签，应为 crude HR。Table 3 与 Table 4 的标题写作"Multifactorial Cox regression analysis"，规范用语是 multivariable；multifactorial 在中文语境里常与"多因素"混用，但在英文报告中两者含义不同。Figure 4 与 Figure 5 的图注只有"Kaplan-Meier survival analysis curve of overall survival in the HALP subgroups"一句，没有风险人数表、没有 log-rank 的卡方值、没有中位随访时间，也没有说明曲线上的截尾标记如何处理。Figures 1、2 的图注写"The blue line and the grey line indicate the patients' survival conditions in two groups"，没有说明这两条线是 X-tile 自动输出的哪一栏，读者无法从图上读出界值落在何处。

### 数字与单位的书写错误集中在结果段

`Survival analysis` 写"The median follow-up time was 18.5 months, ranging from 2 months to 138 month"，month 未用复数；同一段"two cases were lost to follow-up,"后接大写"The"，标点与大小写均未校对。Methods 把淋巴细胞单位写作"lymphocyte (109/L)"，正确写法是 10⁹/L，全文四处沿用同一错误；血红蛋白写作"hemoglobin count"，计数与浓度混淆。年龄写作"mean age at presentation was 61 years, and the age range at presentation was 28–83 years"，与 Table 1 的分组（≤60 与 >60）不构成同一套描述，读者无法判断中位数落在哪一侧。这些错误本身不改变结论，但出现在一篇声称遵循 REMARK 的论文里，说明终稿未经逐字校对。

### 参考文献与利益冲突声明透出的编辑痕迹

文末 Conflicts of Interest 写"A.O. received honoraria from AstraZeneca, Chugai Pharmaceutical, MSD, Ono Pharmaceutical, and Bristl Meiers Squibb; also received research grants from Chugai Pharmaceutical, Taiho Pharma, Kyowa Kirin, Boehringer Ingelheim, Daiichi Sankyo, Nippon Kayaku, and Lilly."这份清单的厂家构成（中外製薬、大鵬薬品、協和キリン、日本化薬）属于日本市场的典型披露格式，而本文作者群体在文本中没有列出，所研究的又是单中心中国队列。读者无法把"A.O."对应到任何作者，也无法判断这份声明是否属于模板残留或串稿。对一篇需要评估利益冲突的论文，这是必须澄清的一处；此外"Bristl Meiers Squibb"拼写有误（应为 Bristol Myers Squibb）。

### 数据可得性与补充材料的实质性

Data Sharing Statement 一栏在 PMC 文本里只剩"Available at https://jtd.amegroups.com/article/view/10.21037/jtd-24-1513/dss"一行链接，没有任何关于数据内容、共享条件或去标识方式的文字。Supplementary 同样只有三条链接（Reporting Checklist、COI、Data Sharing）。对一项只用到血常规、肝肾功能、分期与生存时间的回顾性研究，个体数据在去标识后完全有条件以表格形式随文发表，或至少给出变量字典；目前既无法核对 206 例的原始分布，也无法复算 X-tile 的切点搜索，第三方只能相信作者给出的六个数字。

### 摘要与正文的三方一致性

摘要有三处与正文不符：一是界值 24.3 与 Discussion 的 23.2；二是"the most important factor"与 Table 3 中 PNI 的 HR 更大；三是摘要完全未提 X-tile 是在本队列内搜索界值这一事实，只写"The optimal cutoff values for continuous variables were determined using X-tile software"，读者会把 24.3 误认为外部既有阈值。摘要也没有给出中位随访时间与失访例数，而这两项是判断生存分析是否成熟的前提。结论段的"This study was the first to investigate the utility of HALP score in predicting the prognosis of patients with stage III LUSC"与 Highlight box 的"This study was the first to examine HALP scores in patients with stage III LUSC"重复出现，属同一"首次"主张的两次加码，而文中并未给出支持"首次"的检索策略或时间范围。

### 无法核实（需补充材料）

REMARK 清单的实际填写内容；Figure 3 流程图的各级例数；X-tile 输出的完整切点信息与 OS/PFS 是否分设界值；血常规检测平台与批间差；多因素模型的入选阈值与事件数；Figure 4、5 的风险人数表；A.O. 对应的作者身份；数据共享的具体内容——正文与可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据无 peer_reviewed 字段；所据文本为 PMC 正文 HTML，无出版方 PDF 的页码与页眉，无法据版式判断其版本状态。与同批其他篇目不同的是，本文文末保留了"## Peer Review File"标题及指向 jtd.amegroups.com 的评审材料链接，说明该刊有公开评审文件的机制，但评审内容本身不在所据文本之内，无法核实其轮次与结论。正文未交代期刊的评审类型（开放评审、单盲或未声明）。全文未见预印本、勘误或更正记录；Supplementary 中的 Reporting Checklist 与 COI 表单同样只有链接。文章是否有后续版本更新，无法核实。

DeepSeek
