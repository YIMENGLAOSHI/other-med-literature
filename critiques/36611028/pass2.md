# Omicron BA.2 感染后的抗体应答与交叉中和（*Signal Transduction and Targeted Therapy*，2023）
证据基础：全文（*Signal Transduction and Targeted Therapy*，2023；DOI: 10.1038/s41392-022-01305-3，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 同一段里的两组倍数互相矛盾

Delta 康复者那一段包含两个结论，彼此不能同时成立。第一个：「BA.4/5 and BA.2.12.1 exhibited less resistance to neutralization by Delta convalescent serum, as evidenced by an increase in the nAb titer against BA.4/5 and BA.2.12.1, which was enhanced by 1.7-fold and 6.8-fold, respectively, compared with the BA.2 nAb titer」。第二个：「The nAb titer of the Delta convalescent group previously administered the vaccine was reduced by 6.7-fold, 4.2-fold, 10.6-fold, and 12.8-fold in response to Omicron sub-lineages BA.1, BA.2, BA.2.12.1, and BA.4/5」。把两组数字放在一起做一次算术：若对 BA.2 的滴度是 Delta 滴度的 1/4.2，而对 BA.4/5 的滴度是 BA.2 的 1.7 倍，则对 BA.4/5 的滴度应当是 Delta 的 1.7/4.2 ≈ 1/2.5；但第二句说它是 Delta 的 1/12.8。2.5 与 12.8 相差五倍，两者不可能来自同一批数据。BA.2.12.1 同样如此：1/4.2 × 6.8 ≈ 1/0.62（即高于 Delta），而第二句给出 1/10.6。这两组数字中至少有一组的方向或参照系写错了，而它们分别支撑着本文的两个核心论断——"452 位点突变使新亚型被 Delta 血清更好地中和"与"Delta 血清对新亚型的中和能力大幅下降"。

### 用"不显著"论证"未受损"

正文写：「Notably, sera from individuals who had received three doses of CoronaVac before BA.2-breakthrough infection did not display significantly impaired potency in the BA.4/5 and BA.2.12.1 pseudotyped virus assays (Fig. 1h)」。这是以 P>0.05 论证等价：在接受三剂疫苗的 20 人里，对 BA.4/5 与 BA.2.12.1 的滴度与对 BA.2 的滴度之差未达显著，被解读为"加强针对新亚型仍然有效"。但"未能检出差异"与"没有差异"是两件事，尤其在 n=20、滴度分布跨越数个数量级、且比较次数众多的情况下。要主张等价，需要给出倍数变化的置信区间，并预先设定一个等价界值（例如倍数变化的 95% CI 完全落在 0.5–2.0 之内）。本文通篇没有给任何一个倍数变化的置信区间，全部倍数都是点估计，因此"未显著受损"这一表述既不能证明有效，也不能证明无效。

### 未接种组只有 4 人与 6 人

急性期队列的未接种组是 4 人，恢复期队列是 6 人。摘要与正文据此写出「only one of four unvaccinated volunteers had nAbs at a detectable level, whereas samples from 8 of 14 and 10 of 13 volunteers in the fully vaccinated and boosted groups, respectively, showed marked neutralizing capacity」，并用「more than 15-fold」描述接种组相对未接种组的提升。以 4 人为分母的 1/4，其 95% 置信区间几乎覆盖 0 到 0.7；以 6 人为分母的几何平均滴度，其置信区间同样极宽。"15 倍"这个数字没有置信区间，也没有说明是几何平均之比还是中位数之比，更没有说明低于检测限的样本在计算中如何处理（按检测限的一半赋值、按检测限赋值，还是剔除）。这三种处理方式在同一批数据上可以给出差别很大的倍数。

### 假病毒中和不等于活病毒中和，体液免疫不等于免疫保护

全部中和数据来自假病毒（luciferase 报告基因、hACE2-293T 细胞）。假病毒试验测的是进入抑制，缺少活病毒在真实靶细胞（气道上皮、鼻黏膜）中的复制、细胞间传播与先天免疫参与；对 Omicron 这类以细胞融合为特征的变异株，假病毒与活病毒的滴度相关性虽有报道，但并不等同。更重要的是，本文只测了结合抗体与中和抗体，没有测 T 细胞应答，而 Omicron 突破感染后的保护在很大程度上依赖记忆 T 细胞。正文却把结论写成「previous vaccination allows for a stronger humoral immune response with a broader spectrum neutralization response」，并在末句谈「herd immunity」——用一项体液免疫的体外读数去讨论群体免疫，中间缺的是保护相关物（correlate of protection）的建立。对一个只有 74 人次血清、没有临床终点（再感染、重症、住院）的研究，"herd immunity"是一个无法由数据支撑的概念。

### 变异株的标签与流行的实际情况

讨论 BA.2.12.1 与 BA.4/5 时，作者写「BA.2.12.1, which contains an identical RBD protein sequence with that of BA.2, other than an additional L452Q mutation」与「The spike proteins of BA.4 and BA.5 were found to be identical, with four additional mutations in BA.2 as follows: Del69-70, L452R, F486V, and R493Q」。这些是文献事实，不是本文的测量。本文的假病毒究竟是自行构建还是商品化、突变是否经测序验证，正文没有交代。若假病毒的刺突序列与所述突变不一致（例如缺少 R493Q 或 Del69-70），那么"BA.4/5"这一标签就只是名义上的。这一点与"检测限""NT50 算法"一样属于方法层面的空白，但它直接影响结论的归属：所有关于"452 位点是关键驱动因素"的推断，都建立在"所用的假病毒确实携带 452 位点突变、而其他位点与所述一致"这一未经核实的前提上。

### ELISA 的结合力与中和滴度方向相反，正文没有讨论

Figure 1a、b 是血清与不同刺突蛋白的结合实验（ELISA），结论是「samples … had high affinity for the D614G and Delta spike proteins but showed low affinity for BA.2 spike protein」；而同一批血清在假病毒中和实验中「had neutralization activity with low nAb titers」，接种者血清对 BA.2 的中和滴度甚至「increased by more than 15-fold」。把两句放在一起，读者会看到一个需要解释的现象：对 BA.2 刺突的结合信号最低，而中和滴度最高。这种不一致在技术上可以解释——ELISA 测的是对整个刺突蛋白（含 S2 与 NTD 等非中和表位）的总体结合，中和只反映受体结合域的竞争性抑制；Omicron 的刺突构象改变也可能使包被抗原的构象表位丢失。但本文既没有区分 RBD 与全长刺突的结合，也没有讨论这一矛盾，而是把两组数据并列作为"疫苗增强体液免疫"的证据。对一篇以中和为核心结论的快报，结合与中和的方向差异至少需要一句说明。

### 无法核实（需补充材料）

Delta 康复者血清对新亚型倍数变化的原始滴度（用于核对 1.7/6.8 与 10.6/12.8 的矛盾）；倍数变化的 95% 置信区间；低于检测限样本的赋值方式；三剂组"未受损"的等价界值；活病毒中和数据；T 细胞应答；假病毒的构建来源与刺突序列验证；再感染或重症等临床终点。以上正文与图注均未提供，本批判无法核实。

DeepSeek
