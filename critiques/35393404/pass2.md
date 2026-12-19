# TMEM189 负向调控 ULK1 蛋白稳定性与细胞自噬（*Cell Death & Disease*，2022）
证据基础：全文（*Cell Death & Disease*，2022;13:316；DOI: 10.1038/s41419-022-04722-y）

## 第二遍：证据强度、偏倚与结论边界

### TRAF6–K63 这一支只做了结合，没做必要性

全文的机制叙事是两级：TMEM189 结合 ULK1 使其不稳定；再通过拆开 ULK1–TRAF6、减少 K63 泛素化来解释这种不稳定。第一级有 CHX 衰减、MG132/BafA1 恢复、过表达与敲低双向验证。第二级却只到"结合变化"：Fig. 5e 显示过表达后 ULK1 与 TRAF6 结合减少，Fig. 5g 显示 K63 泛素化下降。缺的关键实验是：在 TRAF6 敲除细胞中，TMEM189 过表达是否还能降低 ULK1 稳定性？若仍能降低，则 K63 这一支是并行现象而非必需通路；若不能，才谈得上"通过"。文中用 TRAF6 敲除细胞只做了结合实验（Fig. 5d），没有做稳定性实验。这使得摘要中 "profoundly impairs K63-linked polyubiquitination of ULK1 and self-association, leading to the decrease of ULK1 stability" 的 "leading to" 仍属推断。

### 一个自相矛盾的组合：自噬体生成减少，同时 ULK1 被溶酶体加速降解

前一半结果说 TMEM189 过表达使自噬体生成减少（GFP-LC3B 点状与 LC3B-II 下降，BafA1 后仍低），后一半说 ULK1 的降解"mainly"走溶酶体途径，依据是 "treatment with Baf.A1 or cotreatment with lysosomal protease inhibitors (E64d+PepA) largely restored the ULK1 expression"。问题在于：若自噬体生成已被抑制，ULK1 进入溶酶体的通路本身应当受阻，溶酶体降解不可能同时被加速。两条结论放在一起，至少在机制上需要一个中介解释（例如 TMEM189 促进 ULK1 经非经典途径进入溶酶体，或 ULK1 直接在溶酶体表面被降解），文中没有给。作者也未讨论 MG132 只"slightly recovered"这一点——蛋白水解抑制剂仅部分恢复，说明蛋白酶体也参与，而结论写成"主要经溶酶体"，是在两个不彻底的抑制实验中选了更强的那个。

### "直接结合"的证据只到 GST 拉裂解液

Results 的结论句是 "ULK1 is a physiological and direct binding protein of TMEM189"。支持它的实验是：Co-IP（互为正反向）、截短体定位（ULK1 的 S/T 域、TMEM189 的 1–45 氨基酸）、以及 GST-TMEM189(1–45) 与细胞裂解液孵育后的拉下。最后一项用的是 "HEK293T cell lysates containing GFP-ULK1"，不是纯化的 ULK1，因此无法排除桥接蛋白；真正能证明直接结合的是纯化蛋白间的结合实验（如 ITC、SPR 或纯化组分 Pull-down），文中没有。"physiological" 一词同样缺少支撑：没有内源蛋白的化学交联、没有共定位定量、没有在生理表达水平下的化学计量关系。

### 激酶活性的下降可能只是蛋白量下降的影子

"decreases its kinase activities" 的依据是 TMEM189 过表达后 p-ATG13 S318、p-ATG14L S29 与 Beclin-1 S15 降低，敲低后升高。但这三条磷酸化信号的绝对强度都会随 ULK1 总量变化，而本文恰恰证明 ULK1 蛋白量在过表达组下降。要区分"比活性下降"与"蛋白量减少"，需要体外激酶实验（纯化 ULK1 对底物肽的磷酸化，归一化到 ULK1 量）或用 ULK1 抑制剂做对照；两者都没有。以磷酸化/总蛋白的比值来分析也不可行，因为 ATG13 本身在过表达组也下降（"the levels of ATG13 phosphorylation, ATG13 and ATG101 were markedly decreased"）——底物一起减少，比值同样无法解释。

### TMEM189 的另一个身份被完全搁置

Introduction 自己写明 TMEM189 即 "plasmanylethanolamine desaturase 1 (PEDS1)"，负责缩醛磷脂合成，并引用了它通过缩醛磷脂合成拮抗铁死亡的研究（"It could abrogate fatty acyl-CoA reductase FAR1-induced ferroptosis through plasmalogen synthesis"）。本文的敲低/过表达都会改变缩醛磷脂水平，而缩醛磷脂影响膜脂环境、脂化效率与细胞活力，这些都能独立影响 LC3B-II 与点状计数。全文没有测缩醛磷脂、没有测铁死亡指标、没有用催化失活突变体把"酶活性"与"蛋白-蛋白相互作用"分开。因此"TMEM189 通过结合 ULK1 调控自噬"这一归因，与"TMEM189 改变膜脂从而影响自噬"这一替代解释无法区分。

### 从 BGC823 到"胃癌"跨了三步

Results 小节标题为 "Deletion of TMEM189 inhibits the growth of BGC823 cells"，实际手段是 shRNA 稳定敲低（"the stable shcontrol- or shTMEM189-expressing BGC823 cells"），不是缺失。表型是单一细胞系的增殖与克隆形成，加上一种细胞、每组 6 只裸鼠的皮下瘤。摘要把结论写成 "TMEM189 deficiency results in the inhibition of tumorigenicity of gastric cancer"，把细胞系名替换成了疾病名。三步跨越分别是：敲低不等于缺失；皮下异种移植不等于原位成瘤；一个细胞系不等于胃癌。更关键的是，敲低 TMEM189 提高自噬这一体外表型，与肿瘤生长减慢之间没有任何中介检验——没有用自噬抑制剂或 ATG5/ULK1 敲低去取消抑瘤效应，因此"自噬增强导致肿瘤生长受抑"只是并列陈述。

### 公共数据库的生存关联被当成本文证据

"631 gastric cancer patients" 的 KM Plotter 分析给出"高表达预后差"，方向上与"敲低抑瘤"一致，容易被读成互相印证。但这是外部芯片数据的再分析，与本文实验没有共享样本、没有共同的检测层面（mRNA 与蛋白）、也没有校正分期与治疗。文中还把它写成 "indicating that the decreased expression of TMEM189 may be a favorable prognostic indicator for patients with gastric cancer"，而在同一段的实验里，低表达（敲低）恰恰是抑瘤的——两句在措辞上相互缠绕，读者很难分清哪一句是数据、哪一句是推论。以公共队列的生存关联填补机制研究的转化空白，可以，但必须标明其证据等级，本文没有。

### "首次"的边界

Introduction 写 "Here, we for the first time demonstrate that TMEM189 negatively regulates autophagy"，而同一段上文已说 "TMEM189 was originally identiﬁed as an autophagy-related gene through a high-throughput, cell based functional screening"，并引了那篇筛选文献。既已被筛为自噬相关基因，"首次"至多指"首次给出功能与机制验证"。这类措辞在评审中通常需要收敛，因为读者会据此判断本文与既往工作的距离。

### 无法核实（需补充材料）

TRAF6 敲除背景下 TMEM189 对 ULK1 稳定性的影响；缩醛磷脂水平与铁死亡指标；催化失活突变体的实验；纯化蛋白间的直接结合数据；ULK1 体外激酶活性；自噬抑制能否取消抑瘤表型；BGC823 之外的细胞系或原位模型；KM Plotter 的分期校正与 HR——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
