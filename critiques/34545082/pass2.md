# 异烟酰化是一种由抗结核一线药物异烟肼诱导的组蛋白修饰（*Nature Communications*，2021）
证据基础：全文（*Nature Communications*，2021;12:5548；DOI: 10.1038/s41467-021-25867-y）

## 第二遍：证据强度、偏倚与结论边界

### 人体样本没有用药史，"INH 诱导"无法归因

Fig. 1f 用正常甲状腺、食管上皮、胃底腺、结肠、肺做免疫组化，报告"甲状腺、结肠、肺低，食管上皮与胃底腺高"；Fig. 6a、6b 比较胃癌、肺腺癌、甲状腺癌与癌旁，结论是胃癌低于正常、肺腺癌与甲状腺癌高于正常，其余七种无显著差异。这两组人源组织的供者是否接受过 INH、剂量与疗程多少、采样距末次服药多久，全文一字未提。在这些样本里测到的信号既可来自药物，也可来自内源代谢、饮食或吡啶类化合物的环境暴露（讨论部分自己提到吡啶广泛存在于化工、药物与维生素中）。因此"人体组织中的 Kinic 由 INH 诱导"这一层完全没有闭合；它能支撑的最强表述只是"人组织中存在可被该抗体识别的异烟酰化信号"。

### 致癌结论没有任何肿瘤终点

摘要末句写 "this modiﬁcation may increase the risk of cancer in humans"，Discussion 写 "a reasonable explanation for the induction of hepatotoxicity and tumourigenicity in mice"，并称机制 "is also reminiscent of INH enhancing cancer risk in humans, which needs to be examined in the future"。支撑这套说法的实测数据只有三样：PIK3R1 mRNA 与蛋白升高、p-Akt 与 p-mTOR 升高（Fig. 6c, d）、以及 RNA-seq 里若干 PI3K/Akt/mTOR 通路基因的变化（Fig. 6e）。全文没有一例动物肿瘤实验，没有 INH 暴露队列，没有恶性转化表型（软琼脂、移植瘤、增殖/凋亡曲线），也没有任何流行病学数据。从"一条通路被激活"走到"增加人类癌症风险"，中间缺剂量、时长、转化表型与人群证据四个环节，每一个都不是本文能替代的。这里还有一处方向性事实需要点明：作者引用的文献说 INH 可在鼠中诱发肝癌，但本文自己的小鼠实验只做了 10 天、只测了肝脏的修饰水平，没有观察肝脏病变。

### PIK3R1 的因果链缺位点级证据

从"Kinic 修饰组蛋白"到"PIK3R1 被转录上调"，逻辑上需要三步：Kinic 出现在 PIK3R1 的调控区、去除 Kinic 后该基因回落、以及位点特异的变化。本文一步都没做——没有 anti-Kinic 的 ChIP-qPCR，没有位点特异抗体，没有 PIK3R1 启动子报告基因，也没有在 CBP/P300 敲低或 HDAC3 过表达的条件下同时测 Kinic 与 PIK3R1，看两者是否同步。现有关系是"加 INH 后两者都升高"，这与"INH 通过其他途径上调 PIK3R1"完全兼容。同理，p-Akt 与 p-mTOR 的升高没有任何抑制剂反证（如 PI3K 抑制剂能否阻断下游），通路归属只是免疫印迹层面的相关性。

### 染色质开放可以有更朴素的解释

MNase 敏感性实验的处理是 "10 mM INH for 6 h"，读出的是整体核小体 DNA 对酶切的敏感性（Fig. 5a，三次生物学重复，非配对 t 检验）；Sat-2 的去抑制（Fig. 5b，10 mM、12 h）与 RNA-seq 的 313 上调/121 下调（10 mM、12 h）构成同一条论证。问题是 10 mM 是一个足以扰动细胞稳态的浓度：全文没有报告此浓度下的细胞活力、凋亡率或 ATP 水平，也没有设"同样渗透压/同样含氮量的对照化合物"。在此前提下，染色质变得更易被 MNase 切割、以及数百个基因上下波动，都可以由药物的一般性应激解释，而不必经过 Kinic。要排除这种解释，至少需要"Kinic 位点在开放区富集"的测序证据（如 ATAC-seq 与 ChIP 的交集），或"去除 Kinic 后开放度回落"的回退实验，两者都缺。

### 转录组的方向被过度解读为"功能"

313 个上调基因富集到 TNF 信号、造血细胞谱系、补体与凝血级联、GABA 能突触、cAMP 信号（Fig. 5d）。这组通路的异质性本身是一个信号：它们几乎覆盖了应激、炎症、神经与代谢各个方向，更像高浓度暴露下的广谱反应，而不像某一个修饰位点带来的特异性转录程序。作者从中挑出 5 个基因用 RT-PCR 验证（CR2 8.49 倍、CAMK 8.08 倍、PLAU 7.37 倍、IL1B 1.50 倍、CACNA1D 2.50 倍），这些倍数只证明"药物改变了表达"，不证明"经由 Kinic"。此外，5 个基因中 IL1B 只有 1.50 倍，却被列入同一组"上调"，与其余 7–8 倍的基因并列陈述，读者容易高估一致性。

### 小鼠证据只有一张印迹

Fig. 2f 是 10 对 NS/INH 肝组织的 pan-Kinic 与 pan-Kac 免疫印迹（"n = 10 mice each group"），没有条带定量、没有 P 值、没有肝组织 INH 或 Inic-CoA 浓度、没有 ALT/AST 等肝损伤指标。也就是说，"INH 在小鼠体内诱导 Kinic"这一句有形态学支持，而"这解释了 INH 的肝毒性"这一句没有任何肝脏功能或病理数据支撑。剂量上还有一处需要作者澄清：原文以 "50 mg/kg/day ... mimics the pharmacological dose in human" 作为剂量合理性的唯一依据，而所引文献 13 的标题是 "A high dose of isoniazid disturbs endobiotic homeostasis in mouse liver"，标题与正文的剂量定位相反。

### 无法核实（需补充材料）

人源组织供者的 INH 用药史；正常组织与十种肿瘤组织的来源机构与例数；10 mM 处理下的细胞活力与凋亡数据；PIK3R1 调控区的 Kinic 富集（ChIP）；PI3K 抑制剂的下游阻断实验；小鼠肝功能（ALT/AST）与肝脏病理；小鼠肝组织 INH 与 Inic-CoA 浓度；50 mg/kg/day 与人体 5 mg/kg/day 的暴露等效性依据——均无数据，本批判无法核实。

DeepSeek
