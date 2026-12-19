# 全表观基因组分析识别出痴呆风险的 DNA 甲基化特征（*Alzheimer's & dementia*，2020）
证据基础：全文（*Alzheimer's & dementia*，2020；DOI: 10.1002/dad2.12078，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 两处关键论证依赖"unpublished data"

正文两次以"unpublished data, Clarke et al."作为证据。第一次在讨论："Strikingly, the most significant CpG in our analysis of CAIDE1 was also the most significant CpG in a recent Generation Scotland: Scottish Family Health Study (GS:SFHS) alcohol consumption EWAS (unpublished data, Clarke et al.)"。第二次在 `Assessment of the involvement of alcohol consumption` 一节："an EWAS meta‐analysis of self‐reported alcohol consumption in our methylation sample identified 5599 DMPs at a suggestive threshold of P ≤ 1 × 10−5 (unpublished data, Clarke et al.); of these, 49 show a significant association with CAIDE1 with a consistent direction of effect. This overlap is highly significant (P < 2 × 10−16)."

这两处承担的都是实质论证：一处用于说明"最显著的位点同时也是酒精位点"，一处用于给出重叠的显著性。前者被写进讨论的因果解释（"the risk factors contributing to the CAIDE1 score and alcohol consumption might confer risk for dementia via independent effects on common pathways"），后者是一个 P < 2×10⁻¹⁶ 的富集结论。两项都指向未发表的内部数据，读者既无法核对 5599 个位点的名单，也无法知道那次 EWAS 的模型与阈值是否与本文可比。

引用未发表数据本身不违规，但把它放在论证链的关键位置、且不提供任何可核对的补充表，代价由读者承担。

### 参与者特征全部不在正文，`Table S3` 是唯一入口

`RESULTS` 的第一个小节标题是"Epigenome‐wide asssociation study sample demographics"，其下只有一句"Participant numbers and sample demographic information are shown in Table S3."

于是正文没有一张表、一段文字交代这批人是谁：年龄分布、性别比例、吸烟比例、BMI、教育年限、以及四个风险评分各自的均值与范围。这对于一个以"风险评分"为暴露的研究是致命的：读者无法判断 CAIDE1 的分布是否与原始 CAIDE 队列可比（CAIDE 的适用范围是 39–64 岁，本文纳入的窗口是否正好落在这个区间），也无法判断 Li 与 Reitz 评分在 ≥60 与 ≥65 岁人群中的实际人数——而这正是作者用来解释阴性结果的理由（"the samples available for the late‐life dementia risk scores were relatively small"）。

同样缺席的是流程图。GS:SFHS 的 ≈24,000 名参与者如何缩到 5190 与 4583 的初始甲基化样本、再缩到 5087 与 4450、再按年龄窗口切分出各个评分的分析集，这条链条上有五六次筛选，一次都没有被画出来或写出来。

### 数字、符号与拼写错误贯穿全文，且集中在最需要精确的位置

P 值的科学计数在正文中反复丢失上标："The significance threshold in the discovery sample was P ≤ 3.6 × 10−8"、"P ≤ 5 × 10−8/49"、"P ≤ 1.26 × 10−5 (0.05/3980 traits assessed)"。印刷版里这些应当是 10⁻⁸ 与 10⁻⁵，读者需要自己还原，稍有疏忽就会把阈值读成 3.6×10⁻⁴ 之类。

小数点前的零被省略："P ≤.05"、"Bonferroni‐adjusted P ≤.05"、"r = −.018, P = .326"。这在部分期刊是可接受的体例，但本文同时使用"P ≤ 3.6 × 10−8"与"P ≤.05"两种写法，同一段里前后不统一。

错字至少有五处："Epigenome‐wide asssociation study"（三个 s）、"minutes. PKEGG = 3.51 × 10−3"（应为 min. P KEGG）、"an area under the curve of 0.77 (95% confidernce interval 0.71 to 0.83)"、"an important conceptual issue ... is that that the pathogenesis of dementia"（重复 that）、以及 `RESEARCH IN CONTEXT` 一节被插在 `Participants` 与 `Calculation of dementia risk scores` 之间的版式错位。

这些错误分散在标题、脚注与关键数字旁，与本文整体的高信息密度形成反差：读者在追一条 P 值时被迫同时处理排版噪声。

### 表格的列名没有定义，方向列的含义不明

Table 1 与 Table 3 的列头分别是"Effect"与"Direction effect"。前者只写"Effect"，脚注只解释了"BP, base position; Chr., chromosome; SE, standard error"，没有说 Effect 是 M 值尺度的回归系数还是标准化系数，也没有给单位。表内的值（0.0568、−0.0986、0.026）在 M 值尺度上是合理的，但读者只能靠猜。

Table 3 的"Direction effect"列用"–"与"++"标记。同一个位点在同一张表里既有系数（−0.0766）又有方向列（–），两处信息重复；而"++"这种双字符标记在文中没有任何定义（是指两个独立样本同向，还是指效应为正？）。若它表示"发现集与复现集方向一致"，这恰恰是读者最需要知道的信息，应当写进脚注。

### 摘要用了一个四字开头的约数范围，正文有六个精确人数

摘要的 `Methods` 段写"assessed in discovery and replication samples (n = ~400 to ~5000) from Generation Scotland"。正文给出的数至少六个：发现集初始 5190、复现集初始 4583、质控后 5087 与 4450、meta 分析涉及的位点统一在 772,453 个位点上，以及晚发风险评分各自小得多的子集（作者只说"relatively small"）。

"n = ~400 to ~5000"这个写法同时用了波浪号与两个约数，既不能对应任何一个具体的分析，也没有说明这个区间的下端是哪一个表型。对一篇以样本量为主要卖点的论文（"the largest single-cohort methylation samples collected to date"），摘要里把人数写成区间，而正文里连一张人口学表都没有，这是全套文本中最不协调的一处。

摘要还有一处与正文不平行：摘要的 `Results` 写"AD genetic risk and two dementia risk scores were associated with differential methylation"，正文里 CAIDE1 的 227 个位点在调整 BMI 后只剩 11 个。摘要的后一句补了"Loci associated with dementia risk scores were enriched for those previously associated with body mass index and alcohol consumption"，这句是对的，但它把"BMI 驱动"放在了富集层面，而不是放在效应归属层面。读者从摘要拿走的是"痴呆风险评分与甲基化相关"，而正文实际支持的是"与 BMI 相关的甲基化被同一批评分再次捕获"。

### 可复现性：没有数据可得性声明，没有致谢，没有资助声明

全文在结论之后直接进入 `CONFLICTS OF INTEREST`，然后是 `Supporting information`（一个没有内容的标题）与 `REFERENCES`。没有数据可得性声明，没有致谢，没有资助声明。

对一篇基于 Generation Scotland 两批甲基化数据、产出六组 EWAS 与 meta 分析的研究，这意味着：位点层面的汇总统计（68 个 GRS DMP、227 个 CAIDE1 DMP、57 个 DMR、meQTL 结果）没有可访问的存放位置说明；GS:SFHS 的受控访问流程没有在本篇交代（同一课题组的其它论文有交代，但读者不应被要求跨论文拼合）。

伦理一节反倒写得完整：`Participants` 给出"NHS Tayside Committee on Medical Research Ethics ... (05/S1401/89)"与"Research Tissue Bank Status (15/ES/0040)"，并说明参与者提供了"broad and enduring written informed consent"。`CONFLICTS OF INTEREST` 也具体到人名与项目（"Andrew M. McIntosh has received grant support from Pfizer, Eli Lilly, Janssen, and The Sackler Trust ... has also received speaker's fees from Janssen and Illumina"）。这两节是本篇报告质量最高的部分。

文中没有声明遵循 STROBE 或任何观察性研究报告清单。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法据版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段；正文未附审稿历史、评审报告或编辑姓名，*Alzheimer's & dementia* 采用何种评审模式在本文中没有交代。是否存在预印本、勘误、更正或版本更新，正文一字未提。可确认的是 DOI 10.1002/dad2.12078、伦理批号 05/S1401/89 与 15/ES/0040、以及 `Table S1–S16`、`Figure S1` 与 `Supplementary Methods` 这套补充材料的存在；数据可得性与资助信息在本文文本中缺席，无法核实。

DeepSeek
