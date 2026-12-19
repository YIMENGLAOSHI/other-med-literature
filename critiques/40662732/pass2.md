# 干扰素诱导的 circHOMER1 抑制抗病毒天然免疫（*mBio*，2025）
证据基础：全文（*mBio*，2025；DOI: 10.1128/mbio.01497-25）

## 第二遍：证据强度与结论边界

### 两条机制被同时主张，却没有分量拆解

文章给出两条并行机制：其一，circHOMER1 作为 miR-145-3p 的海绵，抬高 OTUD7B，促成 p62 依赖的 IRF3 降解；其二，circHOMER1 干扰 G3BP1 与 RIG-I 的结合，削弱 RIG-I 对病毒 RNA 的识别。两条都画进了摘要。问题在于二者从未被放在同一个实验里比较贡献：没有在敲低 miR-145-3p 或过表达 OTUD7B 的背景下再看 G3BP1–RIG-I 的共沉淀，也没有在 G3BP1 敲低背景下看 ceRNA 轴的读数。若两条通路只是同一表型的两种描述，摘要并列会高估机制的特异性；若确有两条，则至少应给出一份"各自贡献多少"的拆分。

### microRNA 海绵的证据门槛没有达到

判定 ceRNA 需要的最低证据集是：circRNA 与 Ago2 结合（有，Fig. 6A 的 RIP）、miRNA 依赖的结合位点（缺，无种子突变）、circRNA 与靶 mRNA 的竞争性（缺，无以 miRNA inhibitor 逆转 circRNA 效应的完整闭环）、以及化学计量上的合理性（缺，未比较 circHOMER1 与 miR-145-3p 的胞内拷贝数）。现有证据是三块里的第一块加半块第二块。作者用 "According to bioinformatics analysis, circHOMER1 may interact with a number of miRNAs" 起头，随后以荧光素酶筛出 miR-145-3p，这一步属于筛选而非验证。

### 过表达倍数决定了上游结论

Fig. 4A 用质粒过表达 circHOMER1，Fig. 5 用 siRNA 与 shRNA 敲低，两个方向的效应互为镜像，这是本文设计上最扎实的地方。但过表达的幅度、以及它相对于病毒感染诱导的内源升高幅度是多少，图注没有给数值区间。若质粒把 circHOMER1 抬高了两个数量级，而感染只抬高两三倍，那么"过表达抑制 IFN-β"证明的是"超生理剂量下的抑制作用"，与"生理性负反馈"是两个命题。作者在 Discussion 里用 "essential for immune homeostasis" 收尾，这句话需要生理幅度下的证据。

### 体内实验的两处跳跃

第一处是递送方式：尾静脉高压注射质粒主要靶向肝细胞，而读数是肺、心、脾、肾的 Ifnb1 与 VSV RNA，说明作者假定肝脏表达（或分泌）能改变全身的抗病毒状态；这条链路没有任何中间测量（血清 IFN、肝内 circHomer1 与蛋白水平的时间过程）。第二处是终点：肺 HE 炎症评分是主观半定量，没有病毒滴度、没有生存率、没有体重，而 VSV 2 × 10⁷ pfu/g 的剂量与接种途径（滴鼻或静脉）在文中没有明说，这两个变量对肺炎模型的成败影响极大。

### 与既有文献的冲突被提了一句就放下

Discussion 提到有研究报道 RNA 病毒或病毒模拟物刺激 HeLa 细胞会导致全局 circRNA 降解，随后用"内源 circHOMER1 半衰期未缩短"来回应。这个回应只覆盖了自身这一条 circRNA 的稳定性，没有解释为何本文观察到的是普遍上调而他人观察到普遍下降。差异可能来自细胞类型（HEK293 对 HeLa）、病毒种类、感染时长或检测平台，但作者没有做任何跨条件比较，只用一句 "Although ..." 带过。

### 结论措辞与实际终点的距离

摘要写 "circHOMER1 attenuates antiviral innate immunity"，这是准确的，因为所有读数都落在 IFN-β、ISRE、ISG 与病毒 RNA 上。但 Importance 段写 "essential for immune homeostasis"，Conclusion 段写 "a potential therapeutic target for viral infection and autoimmune diseases"，这两句没有任何自身免疫模型或治疗实验支撑，属于从体外抑制剂实验直接外推到疾病干预。

DeepSeek
