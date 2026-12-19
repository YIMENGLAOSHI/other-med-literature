# 石家庄市颗粒物短期暴露与精神障碍住院的生态学相关（*Scientific Reports*，2023）
证据基础：全文（*Scientific Reports*，2023；DOI: 10.1038/s41598-023-37279-7，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 全文没有一个文内引用标记，参考文献只有题名

`## Introduction` 写"It had been found that air pollution can exacerbate symptoms of Alzheimer's disease, schizophrenia, psychiatric emergencies, or increase emergency hospital admissions in Spain, Japan, Italy, etc."、"A total of 20,000 residents in 25 regions in China were surveyed from 2010 to 2014"、"In a review, Omar also described increasing evidence that proinflammatory mediators and reactive oxygen species can affect the health of the central nervous system"，这些句子都指向具体文献，但正文任何位置都没有出现编号或作者-年份。文末参考文献共 26 条，只有题名，没有作者、期刊、年份、卷页，也没有 DOI。Discussion 中"Song et al."、"Carugno et al."、"House et al."这类人名叙述与参考文献列表无法对应。时间序列研究需要把结果与他城、他国的同类研究逐项对齐（窗口、单位、模型、结局定义），引用系统缺失使这一对齐无法进行。

### 表 1 的行名把"均值"写成了"例数"

Table 1 的四个小标题依次是"Sex distribution of daily admissions (n)"、"Age distribution of daily admissions (year)"、"Air pollutant concentration (μg/m3)"、"Meteorological measures"，随后又出现"No. of daily admissions for mental disorders (n) 6.69"。标着"Male 2.21 6.19 0 0 0 2 75"的那一行里，2.21 与 6.19 显然是均值与标准差，不是例数；列头虽未写出，但同一行同时放了均值、标准差、最小值与三个分位数，读者需要自己推断哪一列是什么。表头缺失列名是这份表最基础的缺陷：全文的日均值 6.69、亚型日均值、性别与年龄构成都从这张表读出，而表的列含义只能靠猜。表注中的"aalso include other primary psychotic disorders"、"balso include and fear-related disorders"两处上标与文字粘连、并有缺词，说明表格在排版前未校对。

### 单位与缩写在小节之间不一致

`## Single-pollutant model analysis` 写"The excess risk (ER) value of admission for mental disorders was 1.18% for every 10g/m3 increase in PM2.5 concentration"，单位写成"10g/m3"，漏掉了微克符号；同一段落在讨论中又写成"every 10 μg/m3 increase"。Fig. 2 与 Fig. 3 的图注写"per 10 μg/m3 increase in PM2.5 concentration"，是完整的。`## Statistical analyses` 定义"Excess risk (ER)=(OR–1)×100%"，但同一段的模型是一个对数线性模型，其系数给出的是率比而非比值比，ER 也通常写作 (RR−1)×100%。方法中还说"β represents the log-related rate ... associated with a unit increase of PM pollutants"，即模型系数对应每 1 μg/m3，而全文结果统一报告每 10 μg/m3，两者之间的换算步骤没有出现。这些单位与定义的不一致，使读者无法自己从模型参数复算任何一个 ER。

### 主结果所在的滞后窗口在正文里没有图号

`## Single-pollutant model analysis` 报告 PM2.5 的累积效应"was greatest at lag01"，对应的应是 Fig. 2A，但正文只写"Figure 2A depicted the lag–response relationships"；PM10 的"peak of the cumulative effect ... at lag05"对应 Fig. 3A。Fig. 4 与 Fig. 5 的图注写"The exposure-response relationship curves for the lag01 day concentrations of PM2.5"与"for the lag05 day concentrations of PM10"，但正文描述这两张图时写"as shown in Figs. 4 and 5"，没有说明哪一幅对应哪种污染物。对一篇结论完全依赖"哪个窗口效应最大"的论文，主结果图与窗口的对应关系应当逐幅写清。

### 摘要的关键定义缺失，且用词不符合时间序列惯例

摘要是单段文本，没有交代滞后窗口的定义（lag01 是当日与前一日的两日滑动平均，还是第 0 至 1 天的累积），却在结果句里直接使用"at lag01"与"at lag05"。摘要写"The significant short-time effects of PM2.5 on overall MDs at lag01 and PM10 at lag05 are observed"，"short-time"应为"short-term"；"PM 10"在同一段中带空格；"PM2.5 and PM10can be associated"缺空格。摘要也没有给出研究地点之外的人群规模、两家医院的性质或 ICD-10 结局的构成，而"10,709 cases"这个数字在没有分母的情况下无法解读。

### 补充材料在正文中无法获取

`## Data description` 写"And the distribution of PM10, SO2, CO, NO2, O3 is displayed in Supplementary Figs. 1 to 5, respectively."，`## Statistical analyses` 提到的暴露—反应曲线有正文图，但两种污染物的滞后图（Fig. 2 与 Fig. 3 的六个分图）在 PMC 文本中只剩图注，没有可读的数值。正文 Table 2 与 Table 4 里的所有估计都只有 ER 与 95% CI，没有给出模型系数、标准误或离散参数，第三方无法重算。对一篇全部结论都是"某个滞后窗口的 ER 显著"的论文，至少应在补充材料中提供完整的滞后—反应矩阵（每个窗口 × 每个结局）。

### 伦理表述把诊疗同意写成了研究同意

`## Data collection` 写"This study was performed in accordance with the tenets of the Declaration of Helsinki and was approved by the ethics committee of the First Hospital of Hebei Medical University"，`## Ethics approval and consent to participate` 又写"All participants provided written informed consent before admission."这句话描述的是入院时的诊疗知情同意，不是对本次回顾性病历数据分析的知情同意。两项内容被混在一句里，读者无法判断伦理委员会是否批准了知情同意豁免。同时，伦理批件没有编号与日期，而本文使用了 6 年、上万例可识别到入院日期的病历数据。

### 资助与作者贡献写得清楚，数据可得性写得空泛

`## Funding` 列出四项经费与编号（199477138G、H2022206544、LS202009、SG2021189），并说明项目性质，这一节是规范的。`## Author contributions` 按 CRediT 分类逐人列出，也规范。问题在 `## Data availability`："The datasets generated and analyzed during the current study are available from the corresponding author on reasonable request."本文的分析完全由公开的空气质量数据、气象数据与院内入院计数构成，其可共享性主要受病历隐私限制；但模型代码、平滑自由度设定、滞后矩阵这些不含隐私的内容完全可以公开。以"向通讯作者索取"作为唯一途径，与本文"用三种窗口比较"的方法学卖点不相称。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，故无页码与期刊页眉页脚，无法据版式判断是出版方定稿还是接收稿。正文未交代同行评审类型，*Scientific Reports* 通常随文发布评审记录，但本文文本中没有相应链接或声明，评审方式无法核实。全文未见预印本、勘误、更正或版本更新说明。Table 2 中 PM10 在 df=5 一行的置信区间与点估计不自洽，究竟源于排版、抽取还是原始稿件，仅凭 HTML 无法判断，需比对出版方 PDF 与任何已发布的更正。

DeepSeek
