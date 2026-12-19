# MicroRNA-874 通过靶向癌睾丸抗原 HCA587/MAGE-C2 发挥抑癌作用（*Journal of Cancer*，2016）
证据基础：全文（*Journal of Cancer*，2016；DOI: 10.7150/jca.13674）

## 第二遍：证据强度与结论边界

### 人群样本里最关键的那一步没有走通

Results 写 "the expression level of miR-874 was significantly lower in 38 HCC specimens compared with their corresponding adjacent normal tissues"，即 42 对里有 38 对下降；紧接着写 "We observed the expression of miR-874 in HCA587-positive samples is decreased than that in HCA587–negative groups (Fig. S1B). However, no statistically significant difference was found, probably owing to the limited number of samples"。也就是说，全文主张的"miR-874 通过抑制 HCA587 发挥抑癌作用"，在唯一的人体样本中并未得到支持：miR-874 与靶基因的负相关不成立。摘要与讨论都没有提及这一阴性结果，读者看到的仍是完整闭环。更值得注意的是作者给出的解释——"probably owing to the limited number of samples"——把阴性归因于样本量，却未给任何效能估算来支持这一归因；若 42 例本就不足以检出该相关，那么"下调"这一阳性结论同样受同一效能限制，两句话的可信度应当一致地被削弱，而不是只削弱前一句。

### 功能实验在黑色素瘤，人群数据在肝癌

机制部分的主力细胞是 A375（人黑色素瘤），HLE 只在增殖与侵袭两处出现，HEK293T 只用于荧光素酶；而组织学部分与全文的临床叙事都落在肝细胞癌。作者在讨论中确实承认靶点具有细胞类型依赖性（"the protein targets are usually cell type-dependent"），并举例 miR-21 在结肠癌与 B16 细胞中靶点不同。这一自我限定是诚实的，但它同时意味着：在 A375 中建立的 miR-874–HCA587 轴，不能直接用来解释肝癌组织中的表达格局，而本文的标题与摘要读起来像是后者已经成立。这一错位在引用时最危险：读者看到"肝癌组织中 miR-874 下调"与"miR-874 靶向 HCA587"，很自然地合成"肝癌中 miR-874 通过 HCA587 抑癌"，而这正是本文唯一没有证成的一步。

### "直接靶点"的证据只到"3'-UTR 参与"

支持"direct target"的有三样：八个 mimic 的筛选、A375 中 mRNA 与蛋白同步下降、以及 HEK293T 中的荧光素酶报告。要认定直接结合，通常还需要 Ago2 免疫沉淀中富集该 3'-UTR、或突变种子区后蛋白回复。本文的突变体是 7 个碱基的缺失（positions 34-40），既没有做种子区点突变，也没有做 Ago2 RIP，更没有在 A375 中重复荧光素酶实验。因此严格说，得到支持的是"miR-874 通过 HCA587 的 3'-UTR 抑制其表达"，"直接结合"仍是推断。这一区分在后续引用中经常被抹平。作者自己在摘要里用的是 "direct target"，而支持它的三项实验中，没有一项能在分子层面证明 miR-874 与 HCA587 的转录本处在同一个沉默复合物中；对一篇以此为标题的文章，这是最需要补的一步。

### 增殖被抑制，凋亡没有变化，机制留了一段空白

Results 写 "The proportion of apoptotic cells in miR-874-transfected A375 cells showed no significant difference with that in control groups (Fig. 3C and 3D). Taken together, miR-874 inhibits the proliferation of cancer cells without affecting cell apoptosis."，讨论中又重复 "we did not observe the effect of miR-874 on apoptosis in A375 cells"。抑制增殖而不诱导凋亡，接下来理应检查细胞周期（流式 DNA 含量、Cyclin D1、p21）或衰老，但全文没有任何细胞周期数据。于是"miR-874 抑制增殖"只描述了一个表型，没有给出机制方向，也就无法解释为何凋亡通路未被触动。从时间进程看也有疑点：MTS 在转染后 24 小时即出现差异，而 Annexin V 在 36 小时仍无差别，若增殖抑制来自细胞死亡，两者时间窗本应重叠；若来自周期阻滞，则应看到 G1 或 G2 峰的变化。作者两者都没有查，机制叙述停留在"抑制增殖"四个字上。

### 挽救实验只有一个细胞系、一个时间点

Fig. 4C 与 4E 的结果写 "the inhibition effects of miR-874 on cell proliferation and invasion were rescued by co-expression of HCA587 vector in A375 cells"，共转染策略是先用 HCA587 表达载体 20 小时、再转 mimic、30 小时后铺板（Methods 有交代），设计本身是合理的：表达载体不含 3'-UTR，因此不受 miR-874 调控。但挽救只做了 A375 一个细胞系、一个时间点，也没有做剂量关系（mimic 与载体的比例），更没有证明挽救是部分还是完全。若挽救只能恢复一部分，"at least in part"这一措辞就有必要，而摘要中它只出现在最后一句。挽救幅度的信息很关键：若只能恢复三成，说明 miR-874 还有 HCA587 之外的重要靶点；若能完全恢复，则 HCA587 是该表型的主要中介。两种情形对"at least in part"的解释力完全不同，而图中并未给出可比数值。

### 从两个细胞系的表型推到"抑癌基因"

全文没有任何体内实验：没有异种移植、没有原位模型、没有临床结局关联（42 例样本无随访）。支持"tumor suppressor"的，是"在肝癌组织中表达下调"加"在培养细胞中过表达抑制增殖与侵袭"。这两条都属于相关性或替代终点。摘要的措辞是 "miR-874 may function as a tumor suppressive miRNA, at least in part, by negatively regulating HCA587/MAGE-C2 expression in cancer cells"，保留得比较充分；但标题 "Functions as a Tumor Suppressor" 与讨论中"miR-874 是抑癌 miRNA"的表述，比数据走得更远。更实质的问题是替代终点的选择：Matrigel 侵袭与 MTS 增殖都是体外替代指标，二者与"肿瘤是否发生、是否转移"之间没有定量对应关系。若要保留"抑癌"这一层级，最低限度需要异种移植的成瘤曲线，或者在 42 例样本中加入随访并检验表达与生存的关联。

### 值得肯定：特异性对照与阴性结果都被保留

Fig. 1C 检测了同家族的 MAGE-A1 与 MAGE-A3，写 "no change was observed in both MAGE-A1 and MAGE-A3 expression compared with control cells"，这一对照把"miR-874 只是普遍压低 MAGE 家族"这一替代解释排除了，属于设计上的加分。凋亡阴性结果也在正文与讨论中两次如实呈现，没有被隐去。若把这两处与前述缺口放在一起看，本文的问题不是选择性报告，而是在关键环节上做得不够深。把加分项与缺口并列来看，本文的可信度呈现明显的"中间厚、两头薄"：细胞层面的调控关系做得扎实，上游的人群证据与下游的体内证据都薄。这种结构决定了它适合被引作机制片段，不适合被引作疾病关联结论。

### 无法核实（需补充材料）

42 例样本中 miR-874 与 HCA587 的相关性原始数据（Fig. S1B 的散点或分组统计）；Ago2 RIP 或种子区点突变；细胞周期数据；挽救实验的定量与剂量关系；体内成瘤实验；临床随访与分期；其余七个 mimic 的效应量——正文与所据文本所列补充材料均未提供，本批判无法核实。

DeepSeek
