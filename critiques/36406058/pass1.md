# 2022 年多国猴痘疫情的生物学特征与生物安全防控策略（*Biosafety and health*，2022）
证据基础：全文（*Biosafety and health*，2022；DOI: 10.1016/j.bsheal.2022.11.001，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 全文没有一节交代证据是怎么找来的

这是一篇以"提出防控策略"为目标的综述，但通篇没有检索数据库、没有检索式、没有起止时间、没有纳入与排除标准，也没有任何筛选流程。读者只能从参考文献表反推作者读过什么，而那份表与正文之间没有编号对应（详见第三遍）。于是"我们分析了 2022 年多国猴痘疫情的病原学"这句话无法被检验：哪些结论来自原始研究、哪些来自当时的疫情通报、哪些是作者推断，全部混在同一段叙述里。对综述而言，方法节的缺失不是格式问题，它使后面每一条策略建议都失去了"基于多少证据、证据质量如何"的锚。

### 同一组疫情数据用了三个截面日期

摘要把时间点写成"There were more than 16 thousand reported cases as of July 23rd"与"more than 53 thousand cases as of September 1st"；正文"Epidemic development"一节写"as of September 2nd ... 53,027 confirmed cases and 15 deaths"；Fig. 5 的图注又写数据"as of September 2nd, 2022"。三个日期给出两个总数（53 thousand 与 53,027），差一天、差 27 例，本身无害；问题在于后文所有比例都挂在这个未统一的基数上：十大国家的"85.4%"、死亡 15 例对应的粗病死率、以及"period of August presented a threefold-larger growth rate and saw an increase to >30,000 cases"。读者无法知道 85.4% 的分母是 53,000 还是 53,027，也无法知道"三倍增长"是病例数的三倍还是增长率的三倍——若是前者，10,000 到 30,000 只是增加了两倍。

### 基本再生数的口径在三处不一致

Table 2 给 MPXV 的 R0 为"0.6–1.0"，VARV 为"5.0–7.0"；正文重复同一区间并写"the R0 of VARV reaches 5–7"；而 Fig. 3 的图注写"The primary case reproduction number (R0) is presumed to be 5."。一张示意图假设 R0=5，正文却说 MPXV 的 R0 上限是 1.0，两者相差五倍。更根本的是，全文没有交代这些 R0 的估计来源、人群、时间窗与模型——R0 是随接触率与干预强度变化的量，把 2022 年 MSM 人群中的传播、非洲地方性流行区的地方性传播、以及天花的历史估计并排放进一张表，需要一个"同一可比口径"的说明，而文中没有。Table 2 的 SARS-CoV-2 一栏还写着"Original strain is between 1.4 and 3.9; Delta strain is 5.1; Omicron BA.1 is 9.5; BA.2 is 13.3, and B.A. 4/5 is much higher (18 is not a correct estimation)"，括号里那句是作者与自己引文的争论，被直接留在了表格单元格里。

### 病死率的分母一个也没有给

正文给的数字是"the average CFR of MPXV was approximately 8.7%"、"The CFR of Clade I/CB clade and Clade II/WA clade are 10.6% and 3.6%, respectively"、"In the first half of 2022, five monkeypox deaths were reported ... with a CFR of approximately 0.03%"、"the lower overall CFR (≈1%) in African youth"。四个数各有四个不同的分母（历史非洲监测、分支合并、2022 年上半年全球、非洲青年），文中一个都没写。若用 5 例死亡除以当时通报的"more than 16 thousand"，得 0.03%；但同一篇文章随后给出 53,027 例与 15 例死亡，比值是 0.028%，两个 0.03% 来自两套完全不同的分子与分母，作者却当作同一个"2022 年疫情病死率"在叙述。读者若把 0.03% 与前面的 8.7% 并读，会以为同一种疾病在两个时期相差近三百倍，而文中没有任何一句解释这个落差来自人群、分支还是分母口径。

### 风险分组与生物安全级别的关系自相矛盾

"Biosafety requirements"一节先写"MPXV has been assigned to be a Risk Group 4 (RG4) etiologic agent because that MPXV can pose a high individual risk of aerosol-transmitted laboratory infections and life-threatening disease"，紧接着写"MPXV should be conducted in biosafety level 3 and animal biosafety level (BSL-3/ABSL-3) 3 laboratories but not in biosafety level 4"，然后又写"other pathogens assigned to RG4, such as VARV, are required to conduct in BSL-4/ABSL-4 laboratories"。三段连读会产生一个无法回避的疑问：同为 RG4，为什么 MPXV 只需 BSL-3 而 VARV 需要 BSL-4？按作者自己引用的 WHO《实验室生物安全手册》框架，风险分组与生物安全级别是两套并列的分级，其对应关系需要逐条说明；文中给出的唯一理由是"not in BSL-4"，没有解释，也没有引用任何分级文件的具体条款。这一节是全文与期刊定位最相关的一节，恰恰也是自相矛盾最明显的一节。

### 两张对比表的列设计使数据无法互证

Table 1 把 VARV、MPXV、VACV 并排，列为"OPXVs / Structure / Genomes / Antigenicity / Resistance / References"，其中 VARV 一行写"encodes ≥ 65 proteins"，MPXV 一行写"encodes > 200 proteins"，而两者基因组分别是"≈ 186 kb"与"≈ 197 kb"。同一篇文章又说"the CRS of these two viruses are nearly identical"，在基因组长度相差 6%、编码区几乎相同的前提下，蛋白数从 65 跳到 200 以上，需要至少一句解释（可变区基因、注释口径或假基因），文中没有。Table 2 把"Host tropism / Transmission route / R0"三列并排，宿主一列在 MPXV 与 SARS-CoV-2 两行都写着"Broder"——应为 Broad，一个形容词被当成了一项数据填进单元格，而 VARV 一行写"Narrow (humans are the sole host)"。表的结构因此没有起到比较作用，只是把三段互不衔接的描述排在同一行里。

### 无法核实（需补充材料）

Table 1 各行数据的原始出处（"References"列无编号）；Table 2 中每个 R0 值的估计研究与人群；85.4%、15 例死亡、53,027 例的抓取时点与去重规则；"1,592 条 GISAID 序列、其中 1,453 条与本轮疫情相关"的检索条件；各分支 CFR 的病例定义与随访完整度。以上为核对本文所有定量陈述所必需，正文与图注中均不提供，本批判无法核实。

DeepSeek
