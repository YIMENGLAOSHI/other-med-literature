# 机器学习精确预测相分离关键残基（*Nature Communications*，2024）
证据基础：全文（*Nature Communications*，2024；DOI: 10.1038/s41467-024-46901-9）

## 第二遍：证据强度与结论边界

### 疾病注释既是输入特征，又是被"发现"的关联

特征清单里有一条明确的"Protein annotation information"：从 HuVarBase 取 774,863 个变异（其中 702,048 个致病、72,815 个中性）、从 PhosphoSitePlus 取磷酸化/乙酰化/泛素化/甲基化的位点频次、从 PAXdb 取丰度、从 ProteinHistorian 取蛋白年龄，再加 HIPPIE 网络的度、介数、聚类系数、邻居平均度。随后 Fig. 5a 报告"cancer 与 Mendelian disease 相关蛋白的 PSPHunter 分数更高"，Fig. 5c 报告 79.5% 的相分离蛋白与疾病相关。问题在于：高突变负荷、高 PTM 密度、高网络连接度本身就是疾病相关蛋白的典型特征，而这些量已经在输入里。疾病关联因此部分是被写进模型的，把它作为独立发现来陈述，需要至少一个把这些特征剔除后的敏感性模型。

### 分数的变化量没有刻度，模型间比较也没有共享的量纲

全文的因果链是"ΔPSPHunter 分数越大 → 对相分离影响越大"。这个映射依赖一个未标定的假设：分数差与饱和浓度、FRAP 恢复半衰期等物理量之间存在单调且稳定的关系。作者提供了 12 个蛋白的体内外验证（液滴形成、FRAP、融合事件）与 PSPHunter 分数的正相关（Fig. 2f，p = 0.0001，R = 0.964；体内 p = 0.04，R = 0.718），但这只说明"分数高的蛋白更容易形成液滴"，不说明"分数下降 0.05 对应相分离减弱多少"。与 catGRANULE（0.803）、PSPred（0.792）、CRAPome（0.784）、PScore（0.773）、RY（0.624）、DDX4（0.610）、PLAAC（0.606）、LARK（0.526）的比较是 AUC 层面的，各工具输出本就不同量纲，比较的是排序能力而非分数含义。

### GATA3 的六残基删除，无法与"丢失其他功能"分开

功能验证用 MCF7 与 Tet-on 敲低内源 GATA3，再回补野生型、Mut-Control（88–93 缺失）与 Mut-Key（322–327 缺失），读出为 CCK8（P<0.05）、划痕愈合、细胞周期（P<0.01）与突变型+IDR 的救援。这里缺一层：322–327 这六个残基除了影响凝聚，是否同时参与 DNA 结合、蛋白互作或稳定性？全文没有 GATA3 报告基因的转录活性测定，也没有证明 Mut-Key 的蛋白量与野生型相当（只在补充图里以 Western 确认表达）。若这六个残基落在功能域附近，观察到的增殖与迁移变化就可能来自凝聚之外的机制。

### 救援用的是异源 IDR，救援本身不足以证明特异性

"To create a phase separation-rescued variant of GATA3, we engineered a fusion of the key residues-truncated GATA3 with the FUS IDR"。用 FUS 的无序区把凝聚能力补回来，确实能恢复斑点与液滴性质，也恢复了 S 期比例与部分增殖表型。但任何能驱动凝聚的异源 IDR 都可能产生同样的效果，这类救援能支持"凝聚能力与表型相关"，不能支持"被删的那六个残基通过凝聚发挥功能"。要区分两者，需要在 Mut-Key 背景上做同源序列的补偿突变（如把 322–327 换成电荷/极性相同但不被模型判为关键的残基），并证明凝聚恢复而表型不恢复，或反之。

### "关键残基可精准操控相分离"这一主张的验证面只有蛋白数的一小部分

体内外验证的相分离蛋白是 12 个（"all the selected 12 predicted phase-separating proteins behave as liquid droplets"），而关键残基的湿实验只覆盖 GATA3 一个；OCT4、SOX2、RYBP 的截短来自作者既往研究，属于事后回溯而非本研究的盲法验证。摘要的措辞是"truncating just 6 key residues in GATA3 disrupts phase separation"，这一句本身是准确的；但从一句个案到"PSPHunter can identify the key residues for phase separation"的一般性结论，中间缺的是"预测—验证"的前瞻设计：先锁定预测、再独立做实验、并报告失败案例。全文没有报告任何一个预测失败的关键区域。

### 词向量的"语法"是比喻，被当成了机制陈述

"we believe that word2vec features can encode the grammar of phase separation due to their exceptional performance in predicting protein phase-separating capacity"，并进一步写"the word2vec descriptor is the closest to PSPHunter in terms of predicting the effectiveness of key residues ... based on the premise that the amino acids key phase-separation may follow a specific syntax"。词向量在这里是一个把 3-gram 映射为 60 维数值的描述子（窗口 70，维度 60），它的有效性可以由消融实验支持，但"语法"是一个隐喻。把隐喻写进讨论，读者容易把"模型对序列变化敏感"读成"存在可被发现的序列规则"。

### 结论边界

本文可以支持：PSPHunter 在给定的正负样本划分下能以 AUC 约 0.93 区分已知相分离支架蛋白与单结构域背景蛋白；其打分在 12 个蛋白的液滴形成与 FRAP 上方向一致；以 20 残基窗口删除重打分的方式，可以为指定蛋白给出候选关键区域，这些区域在 144 个已知相分离区域中覆盖 105 个；在 GATA3 中删除 322–327 六个残基会削弱凝聚并改变 MCF7 的增殖与迁移表型。不能支持：关键残基的预测在蛋白层面具有可量化的准确率与精确率；Δ 分数可以换算为相分离强度的变化；疾病关联与 GP 突变富集是独立于输入特征的发现；以及"精准操控相分离"已具备普适性。

### 无法核实（需补充材料）

剔除疾病相关特征后的敏感性模型；每个蛋白预测关键区域的数量与精确率；GATA3 322–327 是否与已知功能域重叠及其对转录活性的影响；Mut-Key 与野生型的蛋白半衰期与表达量；预测失败的关键区域案例；12 个验证蛋白的完整清单与筛选依据；各对比工具所用版本与输入（是否使用同一蛋白集）——均未在所据文本中给出，本批判无法核实。

DeepSeek
