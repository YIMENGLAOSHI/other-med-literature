# FAT3 罕见变异可能是非综合征性唇腭裂的风险贡献因素（*Human Genomics*，2026）
证据基础：全文（*Human Genomics*，2026；DOI: 10.1186/s40246-026-00956-5）

## 第一遍：研究方法与统计

### 八个 de novo 变异没有对照频率，也没有期望值

全文的核心遗传学主张是"214 例散发 NSOFC 先证者中检出 8 个 FAT3 的 de novo 低频错义变异"。但这个数字从头到尾没有被放进任何一个可检验的框架：没有对照队列的 de novo 率，没有用 denovolyzeR 一类工具按基因长度与覆盖度计算期望 de novo 数，也没有 case–control 负荷检验（burden test）。FAT3 的编码序列长 13 kb 以上、蛋白 4,557 个氨基酸、26 个外显子——在这样的基因里，214 个三联体中出现个位数 de novo 错义变异，本身就在期望范围内。不给出期望值，"8 个"这个数字既不能被读成富集，也不能被读成阴性。

### "全部位于钙黏蛋白结构域"几乎是必然的

作者反复强调八个变异"all located within the extracellular cadherin domains"。按文中自己的描述，FAT3 胞外区含 33 个钙黏蛋白重复、4 个 EGF 样结构域与 1 个层粘连蛋白 G 样结构域，钙黏蛋白重复占胞外序列的绝大部分。在这种情况下，"变异落在钙黏蛋白结构域"不是发现，而是基因结构的算术结果；要做成证据，必须给出"每千个氨基酸的变异密度在钙黏蛋白域内与域外的比较"，文中没有。

### 变异筛选在多候选之间做了取舍，取舍规则不可复核

Results 承认"Additional FAT3 coding variants were also observed in the cohort but were not prioritized … such as higher East Asian allele frequency or discordant in silico predictions"，并把这八例先证者中"other rare, potentially damaging coding/splice-region variants"放进 Additional file 1。这意味着每个先证者身上可能同时存在若干个候选变异，最终把 FAT3 挑出来，依据的是频率阈值加"in silico 预测一致"。全文没有 ACMG/AMP 分级，没有 CADD、REVEL、SIFT、PolyPhen 的具体分值，也没有说明八个变异各自的致病性证据等级。对一份以"possible contributors"为结论的论文，这一层恰恰是读者最需要的。

### 两个测序平台的数据如何合并没有交代

WES 一部分在 BGISEQ-500 完成，一部分在 Illumina PE150 完成；比对用 BWA-MEM，去重对 Cohort 1 用 Picard、对 Cohort 2 用 Sambamba，变异检出用 GATK 与 SAMtools 双管。这些细节写得比一般论文细，但缺少最关键的两句：两个平台的样本各多少例、两套流程检出的变异是否做过一致性比较（例如同一批样本双平台测序的重叠率）。若两平台的覆盖均匀性与假阳性率不同，八例 de novo 的分布可能反映的是平台而非生物学。

### 动物实验没有任何样本量、重复次数与统计

Methods 与 Results 通篇找不到一个 n：40 ng MO1 注射了多少枚胚胎、每个标志基因做了几批、β-catenin 免疫印迹用了多少枚胚胎的裂解液、Alcian blue 染色比较了多少只蝌蚪，均未报告。全文也没有统计学小节，没有检验方法，没有 P 值。以"左侧注射对照 MO、右侧注射 fat3 MO"的自身对照设计而言，这是可以量化的（配对比较），却没有做任何计数与统计，全部以"reduced""decreased""pronounced"这类定性词呈现。

### 结论层级缺少一个关键的功能实验

八个变异全部是杂合错义，作者在讨论中正确地指出其效应可能是单倍剂量不足而非完全失功能；但所有功能实验用的都是吗啉代敲低，把蛋白量压到很低。也就是说，实验模拟的是"蛋白少"，而人类变异可能是"蛋白在、但功能受损"。要在两者之间搭桥，最低限度是把八个变异中的若干个做成表达构建，在细胞或胚胎里检测其亚细胞定位、与配体的结合或对 β-catenin 的影响；文中没有做任何一个变异的功能验证。

DeepSeek
