# 人瘙痒受体 MRGPRX1 的配体识别与 G 蛋白偶联（*Nature Communications*，2023）
证据基础：全文（*Nature Communications*，2023；DOI: 10.1038/s41467-023-40705-z）

## 第二遍：证据强度、偏倚与结论边界

### 三个结构中有一个在投稿前已被别人发表

正文自己交代："recent studies also reported structures of both MRGPRX1 and MRGPX4 in complex with Gq.16,22 By comparison, our BAM8-22-MRGPRX1-Gq complex structure did not show significant difference compared with recently published BAM8-22-MRGPRX1-Gq structure (PDB ID: 8DWC), despite that we used different Gq chimera constructs."

所引 [22] 是 Liu 等 2023 年发表于 Nature Chemical Biology 的"Ligand recognition and allosteric modulation of the human MRGPRX1 receptor"，其坐标 8DWC 与本文 2.7 Å 的 Gq 复合物"没有显著差异"。这意味着本文三个结构里，清晰度最高的那一个（2.7 Å）在科学增量上主要是重复验证：它确认了别人已经发表的同一复合物，并额外说明不同 Gq 嵌合构建体不改变构象。

摘要的写法是"Here we report cryo-EM structures of the MRGPRX1-Gi1 and MRGPRX1-Gq trimers"，没有区分哪一个是新的、哪一个是重复。以结构生物学领域的惯例，这种区分应当在摘要或引言中明说。本文真正的增量是 Gi1 的两个复合物，以及在此基础上的突变与偏向性数据；把这些与一个已验证过的结构并列陈述，读者的第一印象会被高估。

### 没有非激活态结构，"激活机制"是跟另一个激活态受体比出来的

Fig. 4a 的说明是"Structural comparison of TM3 and TM6 in the MRGPRX1-Gi1/Gq complexes and CB1-Gi1 complex (orange, PDB: 6N4B). The upper regions of TM6 were twisted inward in MRGPRX1-Gi1/Gq complexes compared with another prototype class A GPCR."

这里用来作参照的 CB1–Gi1 同样是一个激活态复合物。两个激活态之间的差异，描述的是受体之间的结构差别，不是同一个受体从失活到激活的构象变化。正文据此写"the G6.48XP6.50F6.51G6.52X(2)F/W6.55 motif is essential for the inward tilting of the upper end of TM6 to induce receptor activation"，把跨受体的静态比较转写成了激活过程的机制。

支撑这一机制的实验证据是四组点突变（G229R、P231E／P231D、F232A、G233R）导致活性受损，加上该基序在 MRGPR 家族中的保守性。功能缺失与机制相容，但功能缺失同样相容于其他解释：P6.50 是引入螺旋弯折的脯氨酸，把它换掉会改变螺旋几何；G6.48 是保守甘氨酸，换成精氨酸会引入侧链冲突。作者用 ELISA 归一总表达，说明已考虑到表达量下降这一混杂，这一点做得比多数同类研究好；但总表达齐平不等于表面转运与折叠正确，而"TM6 内倾"这一构象事件本身从未在任何实验中直接被观测到。以现有数据能支撑的表述是"该基序为激活所必需"，而非"该基序驱动 TM6 内倾"。

### 把一种芋螺毒液肽写成了"内源性配体"

结果节对 CNF-Tx2 的定性很清楚："The CNF-Tx2, an RF-amide peptide derived from the C. textile venom gland, is a known itch allergen and MRGPRX1 agonist"。但在讨论的第一句出现的是："The cryo-EM structures of MRGPRX1 in complex with the endogenous ligands BAM8-22 and CNF-Tx2..."

BAM8-22 是内源性阿片肽 BAM 的 C 端片段，称内源性成立；CNF-Tx2 来自芋螺毒腺，是外源毒液肽。把两者合并称为"endogenous ligands"，是一个可核对的定性错误，而它出现在讨论开篇的总结句里，位置最显眼。

这一错误的后果不只是措辞：本文的说服力有一部分建立在"生理相关配体"上——BAM8-22 是人体内可产生的致痒肽，而 CNF-Tx2 是动物毒液成分。若两者被并称为内源性，读者会误以为所揭示的结合模式直接对应人体生理状态。以进化和暴露来源判断，毒液肽与内源肽在同一受体上采用相似结合模式，恰恰说明口袋的"可塑性"可能服务于外源分子的意外识别，这是一个更有意思、也更需要谨慎的结论。

### 偏向性只有定性比较，没有偏向因子

传递 Gi／Gq 选择性的段落是："The results indicated that the CQ is a Gq bias ligand, and the CNF-Tx2 showed Gi bias when we compared Gq activation over Gi using BAM8-22 as a reference (Supplementary Fig. 11f–h)."

以 BAM8-22 为参照做相对比较，是当前处理偏向性的通行思路，这一点值得肯定。但正文没有给出偏向因子（如 Δlog(τ/KA) 或 ΔΔlog），没有给出各配体在两条通路上的 pEC50 与 Emax 数值表，也没有置信区间；"bias"的判定完全依赖补充图的形态。图 1e 与 Supplementary Fig. 11c 里出现的都是曲线，正文没有一处列出 EC50。

没有数值表与置信区间时，偏向性结论对实验条件（受体表达量、探针类型、孵育时间）极其敏感，而这些条件恰恰是 BRET 体系里最难稳定的部分。作者用 ELISA 归一表达，但没有报告两条通路的探针（Gαi-Gγ 与 Gαq-Gγ）在灵敏度上是否可比——若两个探针的偶联效率不同，跨通路的表观偏向可以直接由体系差异产生。

### 突变到"pEC50 < 3"时，功能缺失的归因需要更强的表达证据

多处图注标注了"ND pEC50<3"，即在该浓度上限（10−3 M）下无可测反应。这些位点包括配体口袋侧的 Y99A、E157A、D177A、L240A、F236A、R246A、L249A，以及胞内侧的 R131A、P127A、I128A、V124A、Y130A、Y64A、F61A、N59A 等。

完全失去反应是一个信息量很低的结果：受体未能成熟、未能上膜、配体无法进入口袋、G 蛋白无法结合，四种原因都会给出同一条平线。本文的对策是 ELISA 归一总表达，且明确写出方法是"iteratively adjusted by the quantity of transfected plasmids to assure equal receptor expression in the BRET assay"，这比常见的"我们未检测表达"要严谨。但总表达齐平仍无法排除胞内滞留：一个正确折叠但停留在 ER 的突变体，总表达量可以完全正常。

因此"E1574.60 与 D1775.36 构成酸性底部"这类结论，最有力的支撑其实不是突变，而是密度图本身——而这正是第一遍指出的缺口（没有局部分辨率、没有 map-model 指标）。结构提供位置，突变提供必要性，两者互补；当结构的局部可信度未被量化时，突变的解释空间就变大了。

### 从人受体结构到"止痒镇痛治疗"的外推

引言与讨论都把落点放在治疗上："targeting MRGPRX1 may have potential to treat both chronic itch and pain"，"we speculate that ... may have ramifications for the clinical treatment"。

支撑这一外推的是三类间接证据：一是小鼠同源受体 MrgprA3 与 MrgprC11 与 TRPA1 的功能联结（引自既有文献，本文未做）；二是人牙髓传入纤维中 MRGPRX1 增敏 TRPA1 的既有报告；三是本文的结构与突变数据。本文自身没有做任何整体动物实验，没有瘙痒行为学，没有疼痛模型，也没有人源组织或原代神经元的验证。所有功能实验都在 HEK293 细胞里完成。

这不构成缺陷——结构论文不必做行为学——但"may have potential"与"ramifications for clinical treatment"之间的跨度需要被标注为纯推测。摘要的处理相对克制（"may have potential"），讨论末段的措辞则偏实。

### 无法核实（需补充材料）

CQ 与 CNF-Tx2 的偏向因子与置信区间；两条 BRET 通路的探针灵敏度比较；各突变体的表面表达（而非总表达）检测；是否存在非激活态或 apo 态数据；8DWC 与本文 Gq 结构的定量比较（RMSD、界面差异）；整体动物或原代神经元验证；PAMP-12–MRGPRX2 的 6.9 Å 与本文 12.8–17.9 Å 是否同一测量口径——正文与可见材料均未提供，本批判无法核实。

DeepSeek
