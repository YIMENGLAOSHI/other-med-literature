# 老年激素受体阳性/HER2 阴性乳腺癌的辅助化疗与生存结局：基于 SEER 的倾向评分匹配队列研究（*BMJ Open*，2024）
证据基础：全文（*BMJ Open*，2024；DOI: 10.1136/bmjopen-2023-080245，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要把 PSM 写成了"分组"的手段

摘要的 Setting and participants 写"Due to clinicopathological characteristic imbalances between patients with BC aged 65–79 years and those aged ≥80 years, PSM was used to categorise the population into two groups for analysis: the 65–79 years age group (n=38 128) and the ≥80 years age group (n=7 634)"。

这句话把两件事混成一件：年龄分组是按年龄划分的，PSM 是组内再按"是否化疗"匹配的。作者写成"PSM 用来把人群分成两个年龄组"，并且把匹配前的 38,128 与 7,634 当作匹配后的数字呈现。读者会以为这两个数是匹配结果，实际是匹配前的全部队列。

同一摘要的 Methods 又写"PSM was employed to balance ... between patients who received ACT and those who did not"，与前一句自相矛盾。摘要是一篇论文被读得最多的部分，这一处需要整段重写。

### 婚姻状况的百分比在正文与表格里不同

`Results` 的基线描述写"a relatively low proportion with marital partners (54.1% vs 32.3%)"，Table 1 的两行却是"Married 21,626 (56.7)"与"Married 2,590 (33.9)"。54.1% 与 56.7%、32.3% 与 33.9% 各自相差 2 个百分点以上，不是四舍五入能解释的。

同一段的其余百分比与表格一致（Grade III/IV 17.1% 与 19.1%、T3 1.9% 与 2.9%、N2 3.2% 与 3.9%、放疗 63.2% 与 40.3%），说明表格本身基本可信，问题出在婚姻状况这一句。读者若只看正文，会得到一组与表格不符的基线比例。

### 表格的年龄行与队列定义对不上

Table 1 的年龄分层只有两行："20–49"与"50–59"。而全文的队列是"aged over 65"（65–79 与 ≥80 两组）。一张基线表把 65 岁以上队列的年龄写作 20–49 与 50–59，说明这张表很可能来自另一个分析或模板，未按本文队列重做。

这一点不只是排版问题：年龄是本文的核心分层变量，若基线表的年龄行不可信，读者会连带怀疑 T 分期、N 分期与分级的分布是否也来自同一张旧表。Table 2 与 Table 3 的样本量与百分比可以对上（30,218+7,910=38,128；7,347+287=7,634），说明这两张表的计数是重做过的，问题集中在 Table 1。

### 术语与句法层面的错误

`Discussion` 的局限段写"First, this was a regression study"，应为 retrospective study；"regression"在统计语境中指回归分析，用在这里会让读者误解研究设计。同一段写"The effect of selection bias could not be excluded entirely"，但前一句刚说 PSM 已消除混杂，两句之间缺少过渡。

摘要的 Results 段写"For patients aged 65–79 years, ACT was associated with better OS (p<0.001, HR=0.80, 95% CI 0.73 to 0.88) and did not show a significant benefit in CSS (p=0.09, HR=1.13, 95% CI 0.98 to 1.31)"；80 岁以上组写"For patients aged ≥80 years, ACT did not demonstrate a significant advantage in OS (p=0.79, HR=1.04, 95% CI 0.79 to 1.36) and CSS (p=0.09, HR=1.46, 95% CI 0.69 to 2.26)"。两个年龄组的 CSS 都恰好是 p=0.09，而 HR 分别为 1.13 与 1.46、置信区间宽度相差近三倍——同一个 P 值配两个差异如此大的估计，需要核对是否有一处抄错。

### 数据可得性与报告规范

`Data availability statement` 写"Data are available in a public, open access repository"，但 SEER 数据需要申请并签署使用协议，并非开放获取；文中给出的是 SEER 数据库编号（15031），而不是数据存放地址或分析代码。对一篇以"可复现"为卖点的注册数据库研究，这一句话既不准确，也不足以让他人复算。

文章声明遵循 STROBE（`Strengths and limitations` 中提及报告规范），但没有流程图：从 SEER 中按七个纳入条件与若干排除条件筛选的过程，只以一句"Of 45 762 older patients... 38 128 ... and 7 634..."呈现，中间每一步剩下多少例没有交代。

### 讨论对"为什么"的回答停留在文献综述层面

讨论用四段解释为何老年患者化疗获益有限：肿瘤生物学更惰性、合并症更多、治疗耐受更差、内分泌治疗竞争。四段都以"studies have shown"起句，引用他文，没有一段回到本文数据。

本文手上其实有一些可用的线索：65–79 岁组的化疗比例 20.7%，≥80 岁组 3.8%，两组的分级、T、N 分布也不同（Table 1 显示 ≥80 岁组 T3/T4 与 N2/N3 比例更高）。若把化疗比例与分期交叉，就能看出"哪些患者被选中化疗"，这一分析比再引一篇文献更有价值。

### 表格的列数在每个终点点上都不同，读者需要自行对齐

Table 1 的列依次是变量、M 组人数与百分比、ACT 组人数与百分比、P 值，共四列；Table 2 与 Table 3 在此基础上又插入匹配前后的两组列，变成六列，且表头用"Before PSM / After PSM"两行合并。这种合并表头在 HTML 转换中容易错位，而正文引用的数字（如 87.3%、93.4%）没有标注它取自哪一列。

对一篇以"匹配前后对比"为核心论证的研究，表格的列必须让读者一眼看出"这个数是匹配前还是匹配后"。本文的呈现方式要求读者逐列推断，而正文又没有给出任何列标签。

### 无法核实（需补充材料）

Table 1 的年龄两行为何是 20–49 与 50–59；婚姻状况 54.1%/32.3% 与 56.7%/33.9% 哪个为真；两个年龄组 CSS 的 P 值同为 0.09 是否为抄录错误；STROBE 流程图；SEER 申请编号与实际数据存放方式；分析代码；匹配前后各变量的 SMD——正文与可见材料均未提供，本批判无法核实。

## 版本与同行评审状态

这份文本保留了期刊的评审属性：文末 `Provenance and peer review` 写"Not commissioned; externally peer reviewed"，可确认本文经过外部同行评审且非约稿。所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为定稿还是接收稿。

`BMJ Open` 通常在文末公开同行评审历史，但这份 HTML 中没有审稿意见或作者回复的链接与内容，无法判断审稿人是否提出过 PSM 协变量、暴露定义或 Table 1 年龄行的问题。文本中未见预印本编号、勘误或更正声明；`Funding` 为河北省"100 Foreign Experts Plan"（编号 2022001），未说明资助方角色。

DeepSeek
