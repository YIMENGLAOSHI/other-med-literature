# 建立 MAGEC2 敲除细胞系并研究其在肿瘤细胞中的功能（Cancer Science，年份未标注）
证据基础：全文（Cancer Science，年份未标注；DOI: 10.1111/cas.13082）

## 第三遍：数字、图注与可复现性

### 同一批数据在摘要与结果里差五个
摘要写"a total 224 (61.6% upregulated and 38.4% downregulated) proteins"，结果写"A total of 229 proteins were finally screened as differentially expressed, with 141 (61.6%) upregulated and 88 (38.4%) downregulated"。141/229=61.6%，88/229=38.4%，百分比与 229 自洽；摘要的 224 与之不符，是 229 的录入错误。讨论又写"of which 229 were significantly differentially regulated"，说明 229 才是真实值。同一篇里另有一处类似：Results 写"A total of nine different indels were detected"，Fig 1c 的图注写"The sequences of 11 mutant alleles"。是九个突变等位基因分布在十一个测序等位中，还是两处各说一套，正文没有解释。

### 摘要的拼写与术语
摘要两处把 knockout 写成"knockcout"（"MAGEC2-knockcout"）。讨论中"transfection of MAGEC2 siRNA in 375 cells"缺了" A"，变成"375 细胞"。引言把 MAGEC2 归入"type I melanoma-associated antigen family"，随后又把整个家族缩写为"MAGE-I"，同一概念三种写法（MAGE-I、MAGE-I protein family、type I MAA）交替出现。

### 图注里出现了正文没有的蛋白
Fig 6 的图注写"(b–f) Relative protein level of pY-STAT3/GAPDH was quantified by ImageJ software"。可 Fig 6b 到 6f 展示的是 cleaved PARP、cleaved caspase-3 与凋亡比例，全文没有任何一处检测 pY-STAT3，结果叙述里也没有 STAT3。这句图注应是从另一篇稿件带入的残留，它使读者无法确认该组图到底量化了什么。

### 数据可得性没有任何声明
全文没有 Data availability 一节，也没有 GEO/ProteomeXchange 登录号。iTRAQ 的原始谱图、Scaffold 的定量矩阵、七株克隆的测序峰图都不在正文，只在"Table S3""Table S4"两张补充表里。对一份以定量蛋白组为核心的文章，原始质谱数据的缺失意味着 229 个差异蛋白无法被任何人重算。

### 伦理与资助的缺失与在场
动物部分写"approved by the Institutional Animal Care and Use Committee of Peking University Health Science Center"，无批号；无人体样本，因此不涉及知情同意。全文未见资助声明（只有一句"The authors have no conflict of interest"），也未见作者贡献段落。Cancer Science 在本文发表年代已要求资助披露，缺失可能来自抽取，但无法核实。按 ARRIVE 的关键项，随机化、分组盲法、样本量依据、humane endpoint 四项在移植实验中都没有报告；细胞系也没有 STR 认证与支原体检测记录。

### 方法学报告的完整度
做得好的地方应当点出：sgRNA 序列、引物、shRNA 靶序列全部给出；TA 克隆的等位基因测序给了每个克隆的读数（"6–15 amplicons"）；iTRAQ 的标记方案、色谱梯度、质谱参数、数据库版本（SwissProt_2015_04，20 205 条）与检索容差都写全了，这在 2016 年前后的蛋白组学论文里属于较细的一档。缺的是定量部分的软件参数（Scaffold 的归一化与检验设置）与差异蛋白清单的可复算性。

### 版本与同行评审状态
所据文本为 PMC 全文 HTML，保留 Wiley 的"Disclosure Statement"与"Supporting information"栏目，正文含图 1–7 与补充图 S1/S2、表 S1–S4，属正式发表版。文本中没有卷期页码与出版年，故年份标为"年份未标注"。没有随文公开的评审意见、作者回复或编辑决定；该刊是否提供透明评审记录，无法从文本确认。是否有预印本、发表后有无更正或撤稿，同样无法核实。

DeepSeek
