# 大气一氧化碳与精神及行为障碍住院量的关系：石家庄纵向研究（*Frontiers in Psychology*，2025）
证据基础：全文（*Frontiers in Psychology*，2025；DOI: 10.3389/fpsyg.2025.1573556，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 一氧化碳被反复称作「颗粒物」

统计方法段落里两次出现同一种错误：一次是「The time series regression method was used to study the acute impact of particulate matter (i.e., CO)」，一次是模型说明中的「associated with a unit increase in particulate matter pollutants」。CO 是气态污染物，PM2.5 与 PM10 才是颗粒物。这不是同义词替换的问题——表 2 的双污染物模型恰恰把 CO 与 PM2.5、PM10 并列，说明作者清楚两者不同；而正文结论段落又写「providing epidemiological perspectives for the future delineation of the causal relationship between particulate matter pollution and mental and behavioral disorders」，把整篇论文的对象换成了颗粒物。读者若从结论段取用本文，会把一项关于 CO 的分析当成关于 PM 的分析。同类问题还有「The effect of MAKP3 treatment on CO-inflicted mice」中的 MAKP3、以及「mice were humanly sacrificed」，前者是基因名拼错，后者是 humanely 的拼写错误。

### 表 5 的百分比无法由表内数字复算

表 5 报告 Y 迷宫四组的「Spontaneous alternation behavior (%)」为 67.95、67.65、41.38、61.83。用同一张表给出的「Number of alternating entries」除以「Total number of arm entries」，对照组应为 13.6/24.4，约 55.7%，而不是 67.95%；CO 组 8/19.5 约 41.0%，与 41.38 接近；CO+PD98059 组 17/30.75 约 55.3%，与 61.83 相差六个百分点。也就是说，至少有两组的百分比与同表的分量对不上，而正文用这些百分比得出「CO 组显著下降、PD98059 使其回升」的结论。表 5 还同时列出「Number of alternating entries」「Number of entries」「Total number of arm entries」三列，其中后两者在对照组是 22.4 与 24.4，含义重叠而未加区分。对一张承载主要行为学结论的表，分量与合计必须自洽，否则读者无法判断显著性来自交替行为还是来自活动量。

### 表 2 的表头与增量单位都缺定义

表 2 标题为「Analysis of CO robustness using two-pollutant model」，表头是「Two-pollutant models ER (95%CI)」。ER 在全文中从未定义（摘要与结果用的是 association、OR，方法段用的是 change rate），读者无法判断 1.694 是超额风险、比值比还是每单位浓度的变化率；增量单位也没有在表注中给出。五行的排列同样没有说明：为什么只做 CO 与单一污染物的两两组合，为什么不做 CO+PM2.5+NO2 的多污染物模型，为什么选择这五种共污染物。表格自明性的最低要求是让读者脱离正文也能读懂每一列的含义与单位，这张表做不到。

### 图注不交代 n、误差与检验，正文与图的分工失衡

图 6 的图注只有一句「Blood MAPK3 transcript levels in patients with depression were determined using real-time PCR (p < 0.05)」，没有给出抑郁患者与健康对照各多少人、误差棒代表标准差还是标准误、用的是哪种非参数检验。图 1 至图 5 的图注同样只有一句标题式描述，既没有说明纵轴是相对风险、变化率还是入院例数，也没有说明曲线周围的带状区域是否为 95% 置信区间。相对地，正文把大量亚组结论写成「more significant」「significantly associated」，却不给出任何点估计——图承担了全部信息，图注又不承担解释义务，这种分工使读者无法独立复核任何一条亚组结论。

### 没有报告规范声明，也没有暴露与结局的数据流转说明

全文未声明遵循 STROBE 或任何时间序列环境流行病学的报告清单。这类研究报告至少需要交代：研究日数与缺失日、监测站点的选取与日均值的计算规则（几个站点、算术平均还是中位数）、结局的定义与去重规则、模型自由度的敏感性分析、滞后结构的选择依据。本文对这些内容或只字未提，或一句带过。`## Abbreviations` 一节只列了 CO、MT、RH、GAM、df、CI 六个缩写，而正文大量使用的 OR、ER、SPT、OFT、BDNF、DMSO、ICD、IRB 均未列入。数据可得性写「The raw data supporting the conclusions of this article will be made available by the authors, without undue reservation」，既无存储库、无访问条件、也无分析代码；软件层面给出了 R 3.3.3 与 MGCV 包，这是全文可复现性最好的部分，但没有代码仍然无法复算任何一个系数。

### 伦理与声明的空档

人体部分写明「IRB approval number: 20190592」并说明回顾性匿名资料豁免知情同意，这一段是完整的。动物部分只写「The animal study was approved by First Hospital of Hebei Medical University」，没有任何动物伦理批号，与人体部分的写法形成明显落差。作者贡献声明列了九人，其中多数人的角色同时包含「Writing – original draft」与「Writing – review & editing」，分工高度重叠；全文未见资助声明，也未见数据收集者与数据分析者之间的分工说明。文末保留了「The author(s) declare that no Gen AI was used in the creation of this manuscript」的生成式人工智能声明，这一点在同类论文中并不常见，可视为正面项。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，无法据以确认评审结论。所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，也无法从版式判断文本属于出版方定稿还是接收稿；文本保留了 Frontiers 的 Publisher's note 与 Generative AI statement，可确认已进入正式出版流程。期刊采用何种评审形式（开放评审、单盲或未声明）在正文中没有交代。是否存在预印本、勘误或更正，正文与元数据均未提供，无法核实。

DeepSeek
