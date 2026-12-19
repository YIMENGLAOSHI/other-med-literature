# 脑膜炎致病真菌生殖灵活性的转录调控基础（*Nature Communications*，2022）
证据基础：全文（*Nature Communications*，2022；DOI: 10.1038/s41467-022-35549-y）

## 第二遍：证据强度与结论边界

### 小标题断言"是组分"，正文只说"可能是"

Fig. 4 的小节标题写作 "Fmp1 serves as a previously unidentified component of the Cryptococcus mating MAPK pathway"，正文却用 "likely serves as a component"。支撑这一断言的是三类证据：fmp1Δ 的表型与 ste11α、ste7、cpk1 突变体相似；fmp1Δ 与 cpk1Δ 在两性交配条件下的差异基因重叠超过 91%；纯化的 MBP-Fmp1(735–1690) 能拉下 Cpk1-FLAG。三者都是相关性或体外结合。真正能判定"同一通路"的实验没有做：fmp1Δ cpk1Δ 双突变的上下位关系、交配诱导后 Cpk1 的磷酸化水平、Fmp1 是否被 Cpk1 磷酸化、体内共沉淀。通路归属在遗传学里由顺序与依赖性决定，不由调控子重叠百分比决定；两个转录因子调控同一批基因，同样可以是平行而非串联。

### 跨门保守性只落在一张子囊壳照片上

Fmp1 的同源基因在 C. deneoformans、C. neoformans 与 N. crassa 中各敲一个，前三者的结论建立在融合频率的定量上，N. crassa 只有 "the formation of perithecia" 的形态照片（Fig. 4d），图注写"三次独立实验、结果相似"，但没有子囊壳计数、没有杂交可育性（子囊孢子活力）数据、没有回补。以单一保藏库突变体、单一交配组合、单一形态指标支撑"homologs are critically involved in opposite-sex mating in evolutionarily remote fungi"，证据面明显窄于措辞。系统发生上同源与功能上同源是两个命题，后者需要跨物种的功能互补实验，例如用 C. deneoformans 的 FMP1 回补 N. crassa 突变体。

### 过表达"足以"是药理结论，不是生理结论

Pum1 被定为"终端激活因子"，核心依据是诱导过表达后在抑性条件下也能出现细胞变大与二倍体群体（Fig. 6c、6d）。这里有两处越界。其一，CTR4 系统靠 BCS 螯合铜来开启，铜稳态本身影响金属酶、呼吸与细胞周期，文中没有"仅加 BCS 的空载体"对照来排除诱导条件自身的效应。其二，过表达把蛋白量推到远超生理区间，"足以"只能说明该蛋白位于通路的执行端，不能说明在野生型细胞里它就是限速步骤。作者用一个"二倍体细胞体积更大导致 Pum1 浓度稀释"的假说来解释二倍体中无反应，但全文没有测过单细胞水平的 Pum1 蛋白浓度，这个解释停留在文字层面；CUA1 剂量、染色质状态、细胞体积以外的差异同样能解释同一现象。

### 零事件加小样本，推不出"完全阻断"

Fig. 7b 的图注写 "over 10 blastospores dissected from different unisexual hyphae"，随后正文用 "almost completely abolish" 描述 cua1Δ 的二倍体产出。若某株 10 个孢子中 0 个为二倍体，按二项分布其真实比例的 95% 上限约 26%；Fig. 5a 每株 40 个孢子、0 个二倍体时上限约 7%。在这个精度下，"完全丧失"与"降到 20% 以下"不可区分。pum1Δ、cqs2Δ 的"strictly required"同理。对以"是否有二倍体"为终点的实验，报告阳性数与总数之外，还应给出比例区间，否则"有/无"的二分会被误读为定量结论。

### "近期演化"测的是基因年龄，不是功能年龄

Discussion 把 Qsp1-Cqs2-Pum1-Cua1 称为 "a recently evolved regulatory cascade"，依据是 CUA1 的同源物几乎只见于隐球菌科、Qsp1 系统的分布与之重合，而 Pum1 及其 RNA 结合基序在全真菌界保守。这是系统发生分布的证据，回答的是"这些基因何时出现在基因组里"。功能何时被征用是另一个问题：同一套基因可以在很晚才被接入减数分裂前的倍性调控，也可能古老而广泛存在、在其他谱系中丢失。判定"近期创新"通常需要祖先状态重建、共线性或分化时间估计，文中用的是基于 109 个基因组的 phylostratigraphy 分层，给出的是相对年代排序。作者在正文里用了 "likely"，但摘要写成 "supporting that this reproductive process is a recent evolutionary innovation"，强度被抬高了一档。

### 小鼠里的"无差异"被当作特异性证据

Supplementary Fig. S7 报告 cua1Δ 与 pum1Δ 在 27 种体外与体内条件下 "wild-type-like growth"，据此论证两个基因只作用于单性自体二倍化。这是一组阴性结果：每组三只小鼠的脑载量、单一时间点、无统计比较。以这个样本量，中度减毒（例如载量下降一半）很可能检不出。阴性结果只能说明"未观察到差异"，而"特异性"这一正面主张需要等效性检验或至少给出效应的置信区间。

### 标题里的"灵活性"从未被测量

题目与摘要的关键词是 reproductive flexibility，Discussion 也反复用它解释生态意义。全文没有任何适应度测量：没有两性生殖与单性生殖在同一条件下的产出比较，没有竞争实验，没有宿主内或环境胁迫下的传代优势数据。"灵活性"是从"存在两条通路"这一事实反推出来的解释框架，而非被检验的变量。由此延伸的"helped them to become successful global fungal pathogens"属于推测，与本文数据之间隔着一层未被操作的生态学。

### 菌株代表性限制外推

全部缺失株建在 XL280α 上，该株因 RIC8 G1958T 而单性生殖格外旺盛。作者用 JEC21α 重复了 CQS2 与 PUM1 的过表达，处理得比多数同类研究细致，但缺失表型没有在第二株背景中重现。因此"该级联在 C. deneoformans 不同分离株中保守"目前只对过表达成立，对"必需性"仍是一株一结论。

DeepSeek
