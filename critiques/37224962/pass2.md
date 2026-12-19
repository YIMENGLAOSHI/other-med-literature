# U1 反义吗啉代寡核苷酸（AMO）破坏 U1 snRNP 结构并促进前体 mRNA 内含子区 PCPA 修饰（*The Journal of biological chemistry*，2023）
证据基础：全文（*The Journal of biological chemistry*，2023；DOI: 10.1016/j.jbc.2023.104854，PMC 正文 HTML）

## 第二遍：因果层次与对照设计

### 用一个工具的副作用去证伪一个生理模型

Introduction 先把对手模型讲清楚："currently prevalent 'U1-CPAF' model states that U1 snRNP transiently associates with CPAF... leading to activation of CPAF near cryptic PAS while maintaining the integrity of U1 snRNP structure."。随后 Results 写 "Overall, we showed that U1 AMO could disrupt U1 snRNP structure in vivo, arguing against the prevalent U1-CPAF model that U1 snRNP structure is not perturbed upon U1 AMO transfection."。这两句话的层次不同却被当成同一件事。U1-CPAF 模型是关于生理条件下 U1 snRNP 如何抑制隐蔽 PAS 的机制假说；而"AMO 处理是否扰动 snRNP 结构"是关于一个实验工具是否有副作用的技术问题。证明后者为真，只能说明"过去用 AMO 做的敲低实验带有结构性混杂"，不能推翻前者。作者在摘要里把这一步跨得更大："disruption of U1 snRNP structure mediated by U1 AMO provides a key for understanding the U1 telescripting mechanism"，把工具伪影写成了机制钥匙。真正应该得出的结论是方法学层面的：以 AMO 为唯一工具得出的 telescripting 结论需要重新解释，而这恰恰是本文最有价值、却没有被明确写出来的部分。

### 缺一个"抗 AMO 的 U1 snRNA"回补

吗啉代寡核苷酸的标准对照不是 scrambled 序列，而是回补：表达一个在 AMO 结合区引入同义突变的 U1 snRNA，使它不再被 AMO 靶向，然后看表型是否消失。本文没有这个实验。可见的对照只有 "The sequence of control AMO is 5ʹ-CCTCTTACCTCAGTTACAATTTATA-3ʹ"，即一条 25 nt 的随机序列。缺回补意味着所有体内表型——U1C 的胞质化、U1 snRNP 与 RNAPII 的共沉淀减弱、Ser2P/Ser5P 的分布改变、21,248 个内含子 PAS 的使用上升——都无法排除吗啉代的非特异效应。吗啉代在体外转染条件下已知会触发应激反应并改变剪接谱，而本文处理的正是剪接与 3′ 加工的交叉点，非特异效应与所观察表型在方向上完全可能重合。作者在实验里对 benzonase、actinomycin D、FUS 敲低都做了排除（"This interaction might be independent of nucleic acids, gene transcription, and FUS protein, as shown by the similar results under the treatment of benzonase, actinomycin D, or siRNAs targeting FUS protein"），说明他们有能力设计对照；偏偏在最关键的特异性对照上留了空白。

### 体外的"阻断"是序列设计的必然结果

摘要用 "unexpectedly found" 描述 AMO 破坏 snRNP 结构，但 Results 里紧接着写的是 "We predicted that U1 AMO might block U1-70K binding through steric hindrance."。两句口气相反，指同一件事。更实质的问题是：25 nt AMO 覆盖 U1 snRNA 的 5′ 端，而 U1-70K 正是结合紧邻该区的 stem loop 1（文中亦写 "U1-70K can bind U1 snRNA stem loop 1 (SL1) (Fig. 1A), which is close to the region where 25 nt U1 AMO binds"）。一条与结合位点重叠的反义寡聚体在体外竞争掉蛋白，是设计带来的必然后果，不是发现。作者随后用同序列的 DNA 寡聚体复现了这一阻断（"similar to AMO, 25 nt antisense DNA oligo could also efficiently block U1-70K–U1 snRNA association"），并用 5′ 端截短系列证明抑制随截短而减弱——这一组实验设计得很干净，但它证明的是"竞争发生在 SL1"，而不是"AMO 在细胞内使 snRNP 解体"。体外竞争与体内解体之间隔着交联、定位、降解三层，本文用后者去支撑前者。

### 蛋白去了胞质、RNA 留在核内，这不像"结构解体"

体内结构破坏的核心证据是组分的重新分布："U1 AMO treatment consistently led to an apparent accumulation of U1-70K–U1C proteins in the cytoplasm and a corresponding downregulation of U1-70K–U1C in the nucleus (Fig. 2A)"。但同一段紧接着写 "In addition, U1 AMO did not appear to cause the U1 snRNA accumulation in the cytoplasm, as revealed by the Northern blotting analysis (Fig. 2A)."。如果 U1 snRNP 作为整体解体，释放出的 U1 snRNA 应当与蛋白一样在胞质中出现；现在的图景是蛋白出核、RNA 留核。这更符合"游离的 U1-70K/U1C 蛋白定位或周转发生改变"，而不符合"复合物崩解"。作者用 "significantly affected the overall U1 snRNP structural integrity" 一句把两种截然不同的现象合并，且没有做蛋白半衰期测定（放线菌酮追踪）来区分"出核"与"降解"。若蛋白只是被降解，核内信号下降同样成立，而这与结构解体无关。

### CPSF160 在所有基因上一起升高，更像全局效应

结果段写 "CPSF160 showed the most striking change, and it appeared that U1 AMO activated CPSF160 association with genomic regions of both intronic PCPAed and remaining actively transcribed genes."。"both... and remaining actively transcribed genes" 意味着这一升高不区分基因类别，是全局性的。一个因子在全基因组范围内的 ChIP 信号普涨，最简约的解释是染色质的可及性、交联效率或抗体可及性发生了变化，而不是"该因子被特异招募到 PAS"。要区分这两种解释，常规做法是加外源染色质 spike-in 做归一化，或用 input 校正后的绝对占有量比较；本文两样都没有交代。同一段还写 "Wdr33, CPSF100, and CstF77 also showed mildly elevated signals across the gene body for all the actively expressed genes"——四个因子一起在基因体上普涨，更像处理引起的全局染色质状态改变。作者把"全局普涨"与"PAS 处特异富集"并列陈述，却只用后者去支持机制模型。

### 讨论自己承认机制仍不清楚

Discussion 里写 "Finally, although we have provided data that U1 AMO disrupts U1 snRNP structure and affects transcription elongation, we still do not know how U1 protects against intronic PAS usage, and whether it associates with the role of U1 in splicing needs to be further investigated"。同一节还写 "it remains unclear if this association is direct or indirect, particularly in a cellular context"。这两句是诚实的，但它们与标题和摘要的语气之间有明显落差：标题断言 "disrupts U1 snRNP structure to promote intronic PCPA modification"，读者会理解为"结构破坏导致 PCPA"这一因果链已被建立；而按讨论的自陈，链条的两端（结构破坏如何传到 PAS 选择、U1 与剪接的关系）都还空着。中间被填上的只有相关性：处理后有结构改变，处理后 PAS 使用上升，两者之间没有一个把二者连起来的中介实验（例如在结构被破坏但不影响转录延伸的条件下看 PAS，或反之）。

### 无法核实（需补充材料）

抗 AMO 的 U1 snRNA 回补实验是否存在；U1-70K/U1C 的蛋白半衰期数据；ChIP-seq 是否有 spike-in 或 input 归一化；CPSF160 全局升高的定量幅度；AMO 转染是否引起应激反应指标（如 p53 通路）变化；DNA 寡聚体在细胞内是否通过 RNase H 降解 U1 snRNA；各处理的时间点与浓度选择依据——正文与方法节均未提供，本批判无法核实。

DeepSeek
