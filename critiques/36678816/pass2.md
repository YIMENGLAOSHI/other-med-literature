# IgG Fc 亲和配体及其在抗体相关药物递送中的应用（*Pharmaceutics*，2023）
证据基础：全文（*Pharmaceutics*，2023；DOI: 10.3390/pharmaceutics15010187）

## 第二遍：证据强度、偏倚与结论边界

### 摘要列出的三项前提，只有一项在正文里有数据

摘要对 Fc 亲和配体的定性是"Given the high binding affinity and specificity to IgGs, binding stability in physiological medium conditions, and favorable toxicity and immunogenicity profiles, Fc affinity ligands are gradually applied to antibody delivery..."三个前提：亲和力、稳定性、安全性与免疫原性。

亲和力在表 1 里有数值支撑，尽管缺条件。特异性没有被测量：全文没有一处比较这些配体对 IgG 与 IgA、IgM、IgE 或 Fcγ 受体的交叉结合，"specificity"是作为已知属性被陈述的。稳定性没有任何表格或数据：没有 PBS、血清、37 °C 条件下的保持率，没有储存稳定性，唯一相关的一句是"binding stable during preparation and in storage"这类规范性表述。安全性与免疫原性最矛盾——正文唯一的具体说法是四个氨基酸的肽"immunogenicity does not need to be especially considered"，而结论反过来写"some problems remain, such as the uncertainty about the stability and safety of this affinity system application in vivo"。

一篇综述的摘要与结论对同一属性给出相反判断，读者拿到的是两套结论。以证据强度衡量，三项前提里两项（稳定性、安全性）在本文内部处于"未知"状态，却被写成了"given"。

### Fc 遮蔽效应被放在"挑战"里一句话带过

第六节有一句关键的自我限定："In most cases, the binding of affinity ligands to IgG masks the Fc region of the antibody and perhaps prevents the ADCC or CDC effect of the antibody."

这句话在逻辑上动摇了全文的应用框架，却只出现在讨论未来方向的位置，前三节的任何一个案例都没有据此重新审视。原因很直接：Fc 段正是 FcγR 与 C1q 的结合位点，用高亲和配体把它占住，依赖效应功能起效的抗体（需要 ADCP 的检查点抗体、需要 ADCC 的靶向抗体）就会失效。而本文列举的应用里，抗 EGFR 抗体、抗 HER2 抗体、抗 PSMA 抗体都被当作"装载了毒素所以更好"的例子，没有一处讨论该抗体本身是否需要 Fc 功能，也没有一处区分"递送载体不需要 Fc 功能"与"抗体药物本身需要 Fc 功能"这两类完全不同的使用场景。

"perhaps"这个限定词说明作者意识到不确定性，但综述的职责恰恰是在应用分类时把这条边界划出来。本文把它留在了末尾。

### 按其自身表述，绝大多数案例停在体外

第五节之后的自我评价是："The stability of the complexes in vivo is less explored, and the current applications mostly remain validated in in vitro experiments. Whether the non-covalent affinity strategy can be stably applied to in vivo circulation needs to be further explored in detail."

把这句话与前三节的案例对照，会发现一个系统性偏倚：凡进入体内的例子都是局部给药或特殊途径——水凝胶皮下与足垫注射、红细胞载体、脑肿瘤模型的 BNC 递送——而需要经体循环到达靶点的静脉给药案例，多数只有细胞摄取与细胞毒数据。非共价键在体循环中面临的核心风险是稀释解离与竞争性置换（内源性 IgG 浓度在 mg/ml 量级），本文把它写成"less explored"，却没有一篇文献被用来量化这一风险：没有解离速率常数、没有血清中的保持率、没有与内源 IgG 竞争的实验。

在这一证据状态下，摘要"gradually applied to antibody delivery"的进程描述偏乐观，而正文的"still in its infancy"更接近实情。两者并存，读者容易只记住前者。

### "代表性"选择没有规则，却被用来做完整性判断

第二节开头明确限定了范围："IgG Fc affinity ligands have already been reviewed in the earlier literature [15]. Therefore, this article will not make a comprehensive review about them, but only representative ligands that are widely used in the field of antibody-involved drug delivery."

这一声明本身是诚实的。但紧接着的句子做的是完整性判断："most of the affinity ligands are proteins and peptides"，以及"the shortest affinity peptide contains only four amino acids"。在一个自我声明为"仅代表性"的集合上，说"most"与"the shortest"都需要一个已知的全集，而本文没有给出全集的定义、来源或计数。这不是文字瑕疵：读者会据此认为肽类配体的长度下限是四个残基，而这一结论的可信度完全取决于未被交代的检索范围。

同类的概括还有"The various affinity ligands exhibit a wide range of affinity abilities"，其证据基础是表 1 的二十余条记录；若这二十余条是"代表性"挑选的结果，该区间就不能被读作分布。

### 时间与文献结构提示这是近五年的成果汇编

被反复引用的核心工作集中在 2015 至 2021 年：MAGNET（Gupta 等，Nature Biomedical Engineering 2019，文中编号 [6]）、Z33-免疫双亲分子（[47]）、ZZ-BNC（[75]）、载抗体的红细胞（[79]）、PAR28 修饰脂质体（[74]）。而更早的配体发现工作（Fc-III、FcBP-2、MEP 等）只以表 1 一行加一个引用的形式出现。

这一结构说明本文的真实增量在"递送应用"而非"配体发现"，与其自称的"brief review"相符。但对于要做选型决策的读者，缺的恰恰是配体层面的横向证据：同一抗体、同一条件、同一方法下的亲和力与稳定性排序。表 1 给的是跨实验室、跨方法、跨抗体亚类的拼接值，无法回答"该选哪一个"。

### 无法核实（需补充材料）

特异性的交叉结合数据（对 IgA／IgM／IgE／FcγR）；血清或生理条件下的稳定性与解离速率；非共价复合物在内源 IgG 竞争下的保持率；各案例的给药途径与剂量；哪些案例做过体循环给药；"代表性配体"全集的检索范围与计数；MAGNET 案例中两种偶联物结合"comparable"的量化方法；免疫原性评估数据——正文与可见材料均未提供，本批判无法核实。

DeepSeek
