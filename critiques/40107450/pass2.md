# 外周蛋白经重编程 CD44 低表达细胞为 CD44 高表达肝祖细胞减轻肝纤维化（*Cellular and Molecular Gastroenterology and Hepatology*，2025）
证据基础：全文（*Cellular and Molecular Gastroenterology and Hepatology*，2025；DOI: 10.1016/j.jcmgh.2025.101498，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 伪时间被当成了细胞命运的证据

全文的机制支点是「PPL+ Cd44Low 转变为 PPL+ Cd44High」。支撑它的材料有两样：Monocle2 的伪时间轨迹（Fig. 8E、Fig. 9D），以及两个时间点的免疫荧光（Fig. 9F、G）。伪时间是对转录组相似性的排序，它给出的是「谁更像谁」，不给出「谁变成了谁」；方向完全取决于算法把哪个簇放在起点。作者在「Analysis of scRNA-seq Data」中只交代「The single-cell pseudotime trajectories were generated with the Monocle2 package (v2.8.0)」，没有写根节点如何设定、是否做过方向性验证（RNA 速率、谱系追踪、克隆条形码）。免疫荧光只证明「两周时 PPL+ 细胞不表达 CD44，后期开始表达」，这同样与「同一群细胞改变表型」和「新的 CD44 高表达细胞被募集」两种解释兼容。文章用「reverse-differentiate」「reprogramming」这类带有承诺的动词描述一个排序结果，而「Discussion」自己承认「the mechanisms underlying LPCs activation, origin, and their contribution to regeneration are still debated」——承认争议之后，摘要仍然把重编程写成了既成事实。

### 移植实验既没有示踪，也没有合适的细胞对照

「Isolation and Transplantation of PPL+ LPCs」与 Fig. 11 的设计是：DDC 纤维化小鼠接受 5 × 10⁵ 个 PPL+CD44Low 或 PPL+CD44High 细胞，正常组给生理盐水，四周后取材。缺三样东西：第一，没有任何细胞示踪——没有荧光标记、没有性别错配、没有遗传标记，因此无法知道注射的细胞是否存活、是否定植于肝、是否整合，还是仅仅作为一次肝内注射损伤在起作用；第二，对照只有生理盐水，缺少「等量非 PPL+ 的肝非实质细胞」与「等量灭活细胞」两条臂，无法区分效应来自细胞类型还是来自任何细胞的非特异性作用；第三，注射体积 30 μL、27 G 针经肝穿刺并结扎，本身造成局部损伤与炎症，这一背景在两臂间相同，但会把所有组的效果同时压低，使「有效」与「无效」的对比变得迟钝。作者用 CD133 共染确认 PPL+CD44High 是 LPC（Fig. 11C），这只能证明所注射细胞的身份，不能证明它们在体内做了什么。

### 人体样本只能证明「同时升高」，不能证明方向

Fig. 1A 的原位杂交、Fig. 1B 的 qPCR 与 ELISA、Fig. 6C 的人肝共染，三处合起来说明：纤维化肝内 PPL 的转录与蛋白水平高于对照，且 PPL 与 CK19、EpCAM 在部分细胞共定位。这是横断的相关观察。肝纤维化时几乎所有的损伤修复通路（包括祖细胞反应）都被同时激活，PPL 升高既可能是原因，也可能是祖细胞扩增的伴随现象，甚至是细胞骨架重构的结果。作者在「Discussion」开篇写「PPL expression is up-regulated ... suggesting a potential novel role of PPL in the progression of liver fibrosis」，措辞还算克制；但到摘要的「These findings demonstrate that PPL+CD44Low cells can be reprogrammed into PPL+CD44High LPCs, which ameliorate liver fibrosis」，方向性已被固定为「PPL 驱动、纤维化减轻」。人类数据中没有一处能支持这个方向。

### 日本血吸虫模型里，纤维化的自行消退与治疗效应混在一起

Fig. 2 的时间序列覆盖感染后 4、6、8、10、14 周，正文描述：「At the fourth week ... only minimal expression of PPL was detected around the portal vein. By the eighth week ... a significant increase ... Notably, in the chronic stage (by the fourteenth week), liver fibrosis had significantly reduced, accompanied by liver repair」。也就是说，该模型在 14 周时不做任何干预，纤维化就会显著减轻。作者随后在此模型上做 Ad-PPL 干预（4 周给药、8 周取材），此时模型正处于纤维化上行段，这本身是可以接受的窗口；但文章没有设置「不干预、同期取材」的纵向对照来量化自然演变，也没有说明 8 周时 Ad-NC 组的纤维化程度与 14 周自然消退组相比如何。在一条已知会自发回落的曲线上读取单点差异，治疗效应的归因需要额外的剂量—时间证据，而全文只有一处给药方案、一个取材时点。

### Notch 与 AKT/mTOR 是相关通路，没有任何阻断实验

「PPL promoted the proliferation and stemness of BECs」一节用三组证据支撑通路：肝组织 RNA 测序的 GSEA 显示 Notch 相关基因富集（Fig. 10A）、Ad-PPL 小鼠肝内 NOTCH1 蛋白升高（Fig. 10B）、人肝内胆管上皮细胞系过表达 PPL 后 Notch1、Hes1、Hey1、Jagged1 与 p-AKT/AKT、p-mTOR/mTOR 升高（Fig. 10C、D），并伴 Afp、Cd44、Sox9、Sox2、Oct4、Nanog 升高（Fig. 10E）。这一整套是「过表达 → 通路成员升高」的关联。要说明通路是效应所必需，需要至少一个方向的打断：Notch 抑制剂（如 DAPT）、AKT 抑制剂或 mTOR 抑制剂能否取消 PPL 的促增殖与抗纤维化作用。全文没有这类实验，Discussion 亦只写「further investigations are needed to determine the critical pathways」。因此「PPL promotes the stemness ... by activating Notch and AKT/mTOR signaling」这句话中的 by，超出了数据能承受的强度。

### 结论里的治疗承诺没有任何剂量、毒理与可及性支撑

摘要落点是「suggesting a potential application of PPL for the treatment of liver fibrosis」，讨论结尾写「provide insights into a novel strategy for liver fibrosis treatment」。但全文的给药方式是尾静脉注射 100 μL、滴度 1.5 × 10¹² viral genomes·ml⁻¹ 的腺病毒，这个剂量级别本身就会引起肝内炎症与一过性转氨酶升高，而文章既没有测病毒载量在肝外器官的分布，也没有测血清 PPL 浓度，更没有做剂量梯度（只有一个剂量）与安全性观察（体重、生存、肝损时程）。以腺病毒为载体的一次性过表达，与「治疗策略」之间隔着剂量、载体免疫、可重复给药三座山。这类表述在基础论文中常见，但它会被后续综述当作「PPL 是抗纤维化靶点」的依据引用，因此边界必须写清。

### 无法核实（需补充材料）

伪时间分析的根节点设定与方向性验证；移植后细胞在肝内的存活与定位；是否做过 Notch 或 AKT/mTOR 的阻断实验；Ad-PPL 在肝外组织的分布与血清 PPL 浓度；CCl₄ 与 DDC 在给药期是否持续；DDC 模型 8 周与 Ad 给药 4 周的时间对应关系；人肝样本的纤维化分期与病因分布；Fig. 6C 人肝共染的例数与判读一致性。以上决定机制归属与治疗外推的关键信息，正文均未提供，本批判无法核实。

DeepSeek
