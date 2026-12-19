# TPRA1 作为溶瘤病毒 M1 的新型受体与疗效预测生物标志物（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202510597，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 敲除后感染是"降低"而不是"消失"，"受体"这个词就过重了

Figure 1C、1E 的结果表述是 "significantly reduced OVM infection" 与 "substantial decrease in OVM infection"，Figure 1D 是 "significantly reduced virus infection rate"；即便在双敲除背景的 Hs 578TΔMXRA8 细胞里，TPRA1 缺失也没有把感染压到零。这一点与作者自己在引言中的立论基础一致——他们正是因为"部分不表达 MXRA8 的细胞仍可被 OVM 感染"才去找第二个受体，也就是说 OVM 的进入在生物学上本来就是多因子的。在这种情形下，把 TPRA1 称为 "novel receptor"，不如称为"附着与进入的增强因子"或"共受体"更贴合数据。摘要写 "establish TPRA1 as both a mechanistic determinant of OVM tropism and a biomarker"，把"决定因子"与"增强因子"混为一谈，读者会误以为 TPRA1 是充分必要条件。

### 结合是由糖链介导的，这更接近"附着因子"而非蛋白受体

Figure 3D 的结果很关键：TPRA1-ECD-Fc 经 PNGase F 去糖基化后，"completely abolished OVM binding"。Figure 3G、3H 进一步显示 N11、N23 双突变为谷氨酰胺后结合与感染同时下降。这意味着病毒识别的化学基础是 N-连接糖链，而不是 TPRA1 的蛋白表位。作者在讨论中自己写道 "Glycans are commonly exploited as attachment factors by viruses"，并提到 Lewis 抗原是诺如病毒等病原体的附着受体；但结论仍把 TPRA1 定义为受体。糖链介导的结合还有一个特异性问题：Figure S5 的糖链阵列显示 OVM 结合 Lewis A（G0015）与 Neu5Gc 末端结构（G0014），这两类末端修饰在多种细胞表面广泛存在，仅凭"结合某种糖链"很难解释 OVM 相对选择肿瘤细胞而不是正常细胞——真正决定选择性的，可能是糖链密度与病毒复制许可（ZAP 缺失、KRAS 突变）的组合，而这层组合本文没有测。

### C 端缺失同时改变了受体的表面表达，内化缺陷的解释不唯一

Figure 4 的逻辑是：全长 TPRA1 与 ΔC-tail  mutant（缺失 286–373 残基）比较，后者内化减少、感染下降，因此 C 端介导内吞。但 ΔC-tail 是一个大片段缺失（该蛋白全长 373 个氨基酸，C 端胞内段约 87 个氨基酸），缺失后受体能否正常折叠、能否到达细胞表面，本身就需要证明。图注提到 "E) Flow cytometry detecting surface HA‐TPRA1 or HA‐ΔC‐tail in UMUC3 cells"，但正文没有把这个结果的方向写出来；如果 ΔC-tail 的表面表达本来就更低，那么 Figure 4G、4H 的下降就可以由"表面受体少"解释，而不必引入"C 端介导内吞"这一机制。同样，Arbidol 只给出 "partially inhibit"，且该化合物并非 clathrin 通路的特异探针，单靠它无法定性内吞途径。

### 体内模型是免疫缺陷鼠上的皮下瘤，却用来支撑"抗肿瘤免疫"

Figure 5C–5H 的两个模型分别是 BALB/c 裸鼠皮下接种 UMUC3（n = 7）与 PC-9（n = 6），给药方式一个静脉、一个瘤内。裸鼠没有 T 细胞，本文也完全没有做免疫表型、淋巴细胞浸润或免疫缺陷对照；而引言与讨论反复强调 OVM "induce immunogenic cell death and stimulate antitumor immunity"。用这套模型能说明的只有"TPRA1 表达水平改变病毒在瘤内的复制量与随之而来的细胞毒效应"，不能说明免疫参与。12 个同种移植模型（Figure 6B）虽然免疫功能健全，却只用于 TPRA1 表达与 TGI 的相关分析，没有做任何 TPRA1 干预，因此它们既不能证明因果，也不能补上免疫机制的缺口。

### 生物标志物的三条证据都是相关，且都没有排除已知混杂

CCLE 细胞系的相关（Figure 6A）混杂了组织来源、增殖速度、干扰素应答能力（例如 ZAP 表达）与糖基化酶系差异；12 个同种移植模型的相关（Figure 6B）混杂了不同品系小鼠的免疫背景与肿瘤生长速度；离体病人组织（Figure 6C）混杂了取材部位、缺血时间与组织活力。三处都没有做偏相关或多因素模型，也没有把 MXRA8 这一已被报道的受体纳入。更要紧的是，这三条证据测的都是"表达量"与"疗效"的共变，不是"用 TPRA1 分层后疗效不同"——真正的预测标志物验证需要前瞻分层，或至少在体外按 TPRA1 高低分组后给出两组各自的响应率与置信区间。本文给出了相关方向，没有给出可用的判别阈值。

### TMA 的"上调比例"与"疗效预测"是两件事

Figure 6E、6F 报告 TPRA1 在肺腺癌 76%、膀胱尿路上皮癌 55%、前列腺腺癌 53% 的病例中高于配对正常组织（n 分别为 68、29、45）。这是表达谱的比较，说明 TPRA1 在部分肿瘤中上调，与"这些病人会对 OVM 有反应"之间隔着疗效数据。全文没有任何一例接受 OVM 治疗的病人的疗效与 TPRA1 表达配对数据；被引作背景的两项 I 期试验（NCT06368921、NCT06046742）在本文中没有提供任何样本。讨论里写 "By integrating TPRA1 expression profiling into clinical workflows, clinicians could screen out the potential responsive patients"，这句话的时态与证据等级不匹配。

### 结论语言里的"建立"缺少一块

摘要用 "establish"、结论段用 "we identify TPRA1 as a novel receptor for OVM, mediating viral infection and amplifying its oncolytic efficacy"。按前面的分析，已被数据支持的部分是：TPRA1 表达量与 OVM 感染效率正相关（多细胞系、敲除与回补）、其糖基化胞外段可与病毒颗粒结合（ELISA、BLI）、其胞内段参与内化（缺失突变体）、体内表达水平影响瘤内病毒量与生长抑制。尚未被支持的是：TPRA1 是充分受体、糖链识别解释了肿瘤选择性、TPRA1 是可用于分层的临床标志物。这三条恰好是摘要里最响的三句。

### 无法核实（需补充材料）

TPRA1 敲除后残余感染的受体归属；ΔC-tail 的表面表达定量；clathrin 依赖性的第二种证据（如氯丙嗪、dynamin 抑制剂或 clathrin 重链敲低）；免疫健全小鼠中 TPRA1 干预后的免疫表型；CCLE 与离体样本的相关统计量；TPRA1 判别的阈值与 ROC；接受 OVM 治疗病人的配对疗效数据；MXRA8 与 TPRA1 双敲除的相对贡献——以上均未在正文或可见补充材料中提供，本批判无法核实。

DeepSeek
