# PKM2 聚集驱动衰老过程中的代谢重编程（*Nature Communications*，2024）
证据基础：全文（*Nature Communications*，2024；DOI: 10.1038/s41467-024-50242-y）

## 第二遍：证据强度、偏倚与结论边界

### "溶解聚集体"与"激活酶活"这两个机制从未被分开

论文的核心因果主张是：PKM2 聚集使酶活下降，因此溶解聚集体可以恢复功能并延缓衰老。但作者自己的对照实验给出了一个替代解释。Supplementary Fig. 7i 显示：在没有依托泊苷、因而没有聚集体的非衰老细胞中，"only high concentration of K35 could signiﬁcantly activate PKM2 in non-senescent cells, while K27 could not"。也就是说，K35 本身就能直接提高 PKM2 活性，与聚集体无关。

作者据此写"K35 might own an aggregate-independent activation of PKM2 activity, while K27 might not"，并继续用两者做救援。这就留下一个无法排除的可能：K35 的表型改善部分来自直接激活残余的可溶 PKM2，而不是来自解聚。要把两者分开，需要"只解聚不激活"的化合物、或"能解聚但酶活已失活"的突变体作为对照；文中都没有。K27 相对干净一些，但它只是 K35 的类似物，作用谱未独立刻画。

### 用缺失突变体代表"聚集倾向"，混淆了折叠与聚集

体内因果证据来自 AAV9 递送 Pkm2 的 A2 结构域缺失体。作者把它称为"aggregate-prone Pkm2 mutant"，依据是 Fig. 2g 与 2h：缺失 A1、A2 或 C 结构域的变体在细胞内与体外都形成"abnormal plaque"。这一推理有两个未填的缺口。

其一，删掉一个结构域最直接的后果是蛋白不能正常折叠，而错误折叠本身就是聚集的原因之一；文中没有测这些缺失体的酶活、热稳定性或可溶性比例，无法区分"因为聚集所以致病"与"因为丢失结构域所以既聚集又失去功能"。其二，AAV9 小鼠体内并没有直接证明该突变体形成了聚集体：Fig. 2i 与 2j 测的是握力、转棒与血清 SASP，聚集体形态只在转染细胞（Fig. 2g）与纯化蛋白（Fig. 2h）中看到。于是"体内聚集驱动衰老"这一句，实际是由"体外该突变体聚集"加"体内该突变体表型差"两段拼起来的。

### 敲低实验指向一个更简约的解释

Results 第二节写："we found that PKM2 knockdown increased the staining of SA-β-gal (Supplementary Fig. 1i, j), and upregulated p21 protein level (Supplementary Fig. 1k), which indicated that PKM2 deﬁciency promoted cellular senescence."这条结果与聚集假说相容，但它同时提示：只要是 PKM2 的丙酮酸激酶活性下降——无论是被敲低、被聚集封存，还是被突变失活——就足以推动衰老。

在这个更简约的模型下，"聚集"不是必需的介导环节，而只是导致活性下降的若干途径之一。要支持"聚集本身"的独立作用，需要证明：在酶活被外源补足或下游产物被补充的条件下，聚集仍能独立致病。文中没有做这类解耦实验。讨论中作者用"the active form of PKM2, rather than its abundance, correlates with cellular senescence"来统合文献分歧，这一提法有道理，但它恰好把论点从"聚集"移到了"活性"，与标题的表述不完全一致。

### 多柔比星模型延长寿命，可能读作抗化疗毒性

加速衰老模型用的是多柔比星 10 mg/kg，第 0 天与第 7 天各一次腹腔注射，从第 2 天起隔日灌胃给药。这是"预防性给药"而非"治疗已建立的衰老"：化合物与损伤同时存在，任何减轻多柔比星急性毒性（心肌、肝脏、骨髓）的干预都会延长生存。

本文自己的数据支持这一替代解释：Fig. 6d 显示 K35 与 K27 恢复了多柔比星降低的血清 ALT 与 AST。肝功能改善既可以解释为"抗衰老"，也可以解释为"减轻化疗肝毒性"，而两者在生存曲线上的表现几乎相同。要区分，需要非基因毒性衰老模型（如自然衰老，本文做了，见下）或在损伤消退后再开始给药。自然衰老队列（Fig. 6j）确实存在，这是本文最有价值的一块，但它的效应量较小（P = 0.0153 与 0.0169），且中位生存未报告，单独支撑"抗衰老"仍显单薄。

### 筛选库的限制决定了命中的性质

Methods 交代："The compound library we selected comes from the research group of Dr. Li Ridong, the co-first author of this article… the compounds selected in the ﬁrst round of screening were all PKM2 agonists or PKM inhibitors."这句话说明第一轮筛选的起点被限定为"已经与 PKM2 有相互作用的分子"。

在这一前提下，最终得到的 K35 与 K27 必然是 PKM2 配体，不可能是通过其他通路缓解衰老的分子；筛选能回答的问题是"哪个 PKM2 配体最能解聚"，而不是"是否存在更好的解聚机制"。这是库设计层面的选择偏倚，其后果是把"靶向 PKM2 聚集体是一条可行路径"这一更宽的结论，建立在一个人为收窄的化学空间上。文中没有讨论这一点。

### 与利益冲突声明之间的张力

文末"Competing interests"为"The authors declare no competing interests."，而 Methods 同时写明筛选库来自共同第一作者本人的课题组，且 K35 与 K27 在讨论中被定位为"promising lead compounds"。学术规范上，这不一定构成必须申报的经济利益（取决于是否有专利或转让），但"无利益冲突"的表述与"自建库、自筛、自荐为候选药物"的事实并列时，读者需要更多信息来判断：这些化合物是否已有专利申请、作者课题组是否持有相关知识产权。文中没有提供。

### 本文真正立得住的部分

三条证据链是可靠的：其一，溶酶体免疫沉淀加质谱显示衰老细胞溶酶体中糖酵解酶富集（Fig. 1b–1f），并且 PKM2 而非 PKM1 富集（Supplementary Fig. 1f）；其二，PKM2 聚集体含 GAPDH、ENO1、PFKP 等，且 HK2 不在其中（Fig. 3c, 3e），敲低 PKM2 后 PKM2-GAPDH 聚集体不再形成（Fig. 3h），这组"必要性"实验设计得当；其三，酶活与乳酸产出在多种衰老模型中一致下降（Fig. 4b–4m），且用两种原理不同的方法互相验证（LDH 偶联法与商业试剂盒）。这些属于描述性但扎实的生化结果，不依赖化合物部分。

### 无法核实（需补充材料）

A2 缺失体的酶活、可溶性与体内聚集状态；只解聚不激活的对照化合物；PKM2 活性被外源补足时聚集是否仍致病；多柔比星给药与化合物给药的药代动力学重叠；非基因毒性模型中的独立验证；自然衰老队列的中位生存与死亡原因；筛选库的规模与命中率；化合物专利与知识产权状态。以上均未提供，本批判无法核实。

DeepSeek
