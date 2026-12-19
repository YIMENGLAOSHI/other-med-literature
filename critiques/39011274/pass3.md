# 性别偏倚拷贝数变异的识别与分析（Health Data Science，年份未标注）
证据基础：全文（Health Data Science，年份未标注；DOI: 10.34133/hds.0121）

## 第三遍：报告规范、文字与可复现

### 摘要与讨论对同一个数字给出两种口径
摘要写"the average of over 68% of genes have a linear relationship with CNAs"，结果写"An average 68% of genes present significantly disrupted expression due to CNAs"，讨论却写"more than 60% of genes on these regions are significantly influenced by the CNAs"。三个表述对应同一个统计量，一个是"超过 68%"，一个是"68%"，一个是"超过 60%"。读者无法判断到底是 68% 这个点估计，还是一个下界。同类问题还有"14%"：摘要、结果、讨论都写 14%，但都未给置信区间或癌种间的分布范围（实际从 0% 到 93%）。

### 语言与术语的粗糙处
摘要第一句写"from the The Cancer Genome Atlas Program database"，"the"重复。全文多处把 amplification 的动词写成"amplificated"（"81% of sex-biased CNA regions show amplificated copy number"），这个词在英文中不存在，应为 amplified。引言有"It is still a demand for in-depth scrutinizing…"这类非英语搭配，讨论有"beyond doubt"这种在学术写作中过强的短语。另有一处把 glioblastoma multiforme 列出后未给缩写，而后文的癌种表中不再出现该名称，读者需自行对应。

### 图表报告的一致性
Fig 1A 的图注写"Significance labels are incorporated with the adjusted P threshold of 0.05 (Wilcoxon's test, * FDR < 0.05 …)"，把 Wilcoxon 的 P 与 BH 调整后的 FDR 并列，读者须自行理解星号对应的是调整后值，这一点写得不够干净。Fig 4C 的图注有一句"Only the more significant HRs between male and female cohorts were selected to represent this region's HR"——把"挑选更显著的一侧"明写在图注里，等于承认图的呈现方式带选择性，但正文没有相应提示。这是本文报告规范上最需要改的一处：要么两侧都画，要么在图注中说明未选中的一侧数值。

### 方法与代码的可复现程度
做得好的部分：R 与关键包的版本给了（R 4.3.1、TCGAbiolinks 2.25.3、survival 3.5-5），GISTIC 的参考基因组矩阵文件名精确到日期（hg38.UCSC.add_miR.160920.refgene.mat），CNGPLD 的两个阈值（FDR<0.05、|Ldiff|>0.1）写清了，WEAT 的网址也给了。缺的部分：CNGPLD 的具体调用参数（窗口、核函数、迭代次数）未给；没有分析代码；中间结果表（区域坐标、每个区域的基因列表、每个基因的回归系数）只在补充表里，正文没有说明表的行列含义。对于一项完全基于公共数据的计算研究，代码缺失使"同流程复跑 MSK"这一验证无法被第三方检验。

### 伦理、资助与声明
本文全部使用公开去标识数据，Methods 有一句"This study used the TCGA database, which is publicly available"，这在原则上足够，但没有明确说明是否经过所在机构伦理审查豁免。文本中未见资助声明、利益冲突声明与作者贡献段落——AAAS 系期刊通常要求这三项，缺失可能来自抽取，无法核实。若确实缺失，应补齐。

### 与报告规范的对应
这类研究不属于 CONSORT/STROBE 的典型对象，但属于"基于登记/公共数据的观察性计算研究"，可参照 STROBE 的条目报告样本流入（本文给了 5947 例与筛选规则，做得不错）与缺失数据处理（TCGA 的性别字段缺失被剔除，其他协变量的缺失未报告）。预测/预后标志部分若参照 TRIPOD，则需报告标志的测量方法、切点与验证队列的表现指标（C-index、校准），本文一项都没有。

### 版本与同行评审状态
所据文本为 PMC 全文 HTML，含 Health Data Science 的 Background/Methods/Results/Conclusions 结构化摘要与 Supplementary Materials 链接，属正式发表版。文本中没有卷期页码与出版年，故年份标为"年份未标注"。没有随文公开的评审意见、作者回复或编辑决定；该刊是否提供透明评审记录，无法从文本确认。是否有预印本、发表后有无更正或撤稿，同样无法核实。可以确认的是补充材料编号完整（Tables S1–S9、Figs S1–S6），属终稿形态。

DeepSeek
