# ABCC4 变异修饰中国南方人群川崎病易感性（*Disease Markers*，2018）
证据基础：全文（*Disease Markers*，2018；DOI: 10.1155/2018/8638096，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 候选基因关联能支撑的最高层级只是"值得复检"

本文的实测内容是 775 例与 774 例的六个位点基因型频率，加一张分层表。这类设计能回答的问题只有一个：在特定人群中，某个位点的基因型频率在病例与对照之间是否存在差异。它不能回答"该基因是否参与川崎病的发病"，也不能回答"该位点能否用于风险预测"。作者在讨论里写「These data suggest that ABCC4 may affect immune activation and the vascular response to injury observed in KD pathogenesis」，在结论写「Increasing our knowledge of this gene's function in KD may provide valuable insights into its role in the disease pathogenesis」——前一句是从频率差异跳到发病机制，后一句更谨慎。问题在于摘要的语气取自前一种：它把两个 OR 与一个合并 OR 并列，读起来像三项已经确立的发现。以 OR 1.30（1.05–1.60）与 0.74（0.59–0.92）这样的效应量，即使关联为真，也远不足以构成预测工具；作者没有计算人群归因分数、没有报告 ROC/AUC、没有在独立样本中重复，因此"标志物"这一层从未被触及。

### 与欧洲数据的"一致"被强调，"不一致"被一句话带过

讨论用一整段对照 Khor 等人的家系连锁研究：「Khor et al. observed that the rs7986087 T variant genotype significantly increased KD susceptibility in a European population. Notably, in our study, we observed similar results in Southern Chinese children. In contrast, we found that rs868853 T variant genotypes decreased KD susceptibility in Southern Chinese children, unlike the research of Khor et al., in which no associations with KD susceptibility were found」。这段处理在方法上不成立：Khor 的研究是家系连锁/传递不平衡设计，本文是无关个体病例对照，两种设计的效应量不可直接比较，一个"方向相同"不构成重复验证，一个"方向不同"也不构成人群特异性。作者随后写「These findings suggest that rs868853 T variant genotypes may be more race-specific at the genetic level」，把设计差异导致的不一致归因于种族，而没有任何群体遗传学证据（没有 Fst、没有两地等位基因频率对比、没有单倍型背景比较）。同一位点在另一人群"无关联"、在本研究"有关联"，最简约的解释仍是统计波动——尤其当本研究的关联只在把 CC 与 CT 合并后才出现、参照格仅 18 人时。

### 机制链条的每一环都来自他人文献，本文一环未测

讨论用两段篇幅铺陈 ABCC4 的生物学：它是 MRP4，在脑、肺、肾、前列腺、肝与血小板中表达，介导 PGE1/PGE2 的外排，「to inhibit the anti-inflammatory effect of nonsteroidal agents in vitro」，还参与 PMEA 与 PMEG 等核苷酸类似物的外排。这些内容全部有文献出处，但没有一项是本文的测量结果：本文没有测 ABCC4 的 mRNA 或蛋白表达，没有测血浆 PGE2，没有测血小板功能，也没有测任何药物浓度。作者在引言里还写「ABCC4 is a potential pharmacologic target for cardiovascular disease, via its vasodilator and antiplatelet effects」，把 ABCC4 与阿司匹林反应联系起来——但本文的病例与对照都没有阿司匹林用药数据，没有 IVIG 反应分层，也没有冠脉随访。一个与药物转运、前列腺素外排有关的基因，在一项不含任何药物暴露与药效数据的关联研究里被讨论成药理学靶点，中间缺的不是一层证据，而是整条链。

### 女性亚组的结果被用来解释性别比例，这是循环论证

分层表里最醒目的数字是女性亚组的 adjusted OR=2.69（1.43–5.03，P=0.0021），而男性亚组是 1.31（0.84–2.06，P=0.2378）。作者的解读是：「We hypothesized that ABCC4 SNPs may be associated with the male-to-female ratio in KD. Females carrying 5-6 risk-associated genotypes had significantly more susceptibility to KD than males, suggesting that ABCC4 gene polymorphisms may modify the risk of males suffering from KD」。这段话包含两处推理问题。其一，"女性中 OR 更大"与"该基因影响男女比例"是两件事：前者是效应修饰（基因型 × 性别的交互），后者是群体层面的性别比偏移，要论证后者需要比较病例组与对照组的性别比是否随基因型分布而变，本文没有做交互检验（没有报告基因型 × 性别的交互项 P），也没有给出按性别分层的基因型频率。其二，"女性携带者更易感，说明该基因修饰男性患病风险"这句话在逻辑上不通：若女性的 OR 更大，被修饰的是女性而非男性。此外，女性亚组的病例数只有 251 例、对照 249 例，其中携带 5–6 个风险基因型的仅 37 例与 15 例，OR 2.69 的置信区间跨越 1.43 到 5.03，宽度是点估计的两倍。

### 对照来自健康体检儿童，且 CAL 的判定方式不透明

对照的选取是「774 age- and gender-matched healthy controls were randomly selected from children undergoing a physical examination during the same period」。体检儿童是一个便利样本：他们与因发热就诊的川崎病患儿在就诊路径、社会经济背景与暴露史上都可能不同，而川崎病的病因学假设中恰有感染与环境暴露一条。作者在局限性里只提到"未能收集饮食与环境暴露"，没有提到对照来源本身带来的选择偏倚。CAL 一侧同样不透明：「According to the Japanese Kawasaki Disease Research Committee, CAA and CAL were defined by absolute diameters or z-scores as previously described」——"or"意味着两种判定可以混用，而绝对内径与 z 评分在不同体表面积儿童中会给出不同的分类；没有说明每位患儿用了哪一种、切点是多少、由几位超声医师判读、是否盲法。Table 1 把 CAA（103 例）、CAL（187 例）、NCAL（485 例）三档并列相加等于 775，说明 CAA 被当作与 CAL 互斥的一档，而临床上 CAA 通常是 CAL 的子集；这一分类口径直接决定 Table 3 中三个冠脉亚组的 OR。

### 无法核实（需补充材料）

基因型 × 性别的交互项检验；按性别分层的基因型频率与 KD 性别比；ABCC4 的 mRNA 或蛋白表达；血浆 PGE2 浓度；血小板功能试验；阿司匹林剂量、依从性与血药浓度；IVIG 反应分层；冠脉随访与事件；CAL/CAA 判定所用的具体切点、判读者与盲法；对照与病例的就诊路径差异；独立样本的重复验证；人群归因分数与判别性能。以上正文与表格均未提供，本批判无法核实。

DeepSeek
