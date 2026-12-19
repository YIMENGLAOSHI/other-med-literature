# 人类骨骼肌衰老图谱（*Nature aging*，2024）
证据基础：全文（*Nature aging*，2024；DOI: 10.1038/s43587-024-00613-3，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### "causing different aging phenotypes"：横断面数据里的因果动词

摘要把 MuSC 亚群的结果写成 "distinct subsets of muscle stem cells exhibit decreased ribosome biogenesis genes and increased CCL2 expression, causing different aging phenotypes"。这里的数据是两组不同年龄供体的单细胞转录组，即一个年龄点上的横断面观察，既没有时间序列，也没有对核糖体生成或 CCL2 的实验干预。"causing" 因此是一个没有对应实验的动词。正文的表述其实更谨慎——"we found downregulation of ribosome assembly resulting in decreased MuSC activation"用 "resulting in"，仍是因果；真正做过干预的只有体外培养的人原代肌细胞（siRNA 敲低 SORBS2 与 EFNA5、过表达 EFNA5 后观察 AChR 聚集），与"核糖体生成下降导致 MuSC 活化下降"这一命题无关。一句话概括：全文有因果实验支持的是"NMJ accessory 基因参与 AChR 簇形成"，而摘要用因果句讲的是核糖体与 CCL2，两者不是一回事。

### 供体是 ICU 里的脑死亡器官捐献者，结论外推到"sarcopenia"要跨两道坎

取材写 "Human intercostal muscle samples (inner part between the second and third ribs) ... were collected with consent from deceased transplant organ donors"。这意味着全部图谱组织来自脑死亡、机械通气、处于重症监护流程中的供体；作者把 "length of ventilation" 列为协变量（"biological covariates (Donor, Sex, Donor type (DBD or DCD), BMI and length of ventilation)"），说明他们知道通气是混杂，但协变量校正只能处理"已知且测量准确"的部分。外推要跨的第一道坎是肌肉类型：肋间肌是呼吸肌，纤维型构成、活动模式与肢体肌不同，本文却把它与已发表的股四头肌数据直接比较（"We obtained raw files and pre-processed and annotated the de novo quadriceps muscle dataset from Perez et al."）。第二道坎是临床状态：肌少症的诊断人群是社区老年人，而这里的"aged"是 ICU 供体。讨论中写 "our study design has some limitations, such as exposure of organ donors to ventilation (which did not vary between age groups)"——"未在年龄组间变化"这一句只是说明通气不是组间差异的来源，并不能说明两组供体的整体临床状态可比。

### 两种模态的矛盾被一次解释带过

讨论里有一段关键自陈："we confirmed almost complete loss of fast-twitch IIX MF in the intercostal muscle with age, but this loss was not replicated on the nuclei level. This apparent contradiction is due to the appearance of fast-type IIX nuclei within both slow-twitch and fast-twitch IIA MF with age."。免疫荧光说 IIX 肌纤维几乎消失，单核测序却说 IIX 肌核没减少，作者用"IIX 肌核跑到了慢肌与 IIA 肌纤维里"来解释。这个解释在生物学上说得通，但同一个现象还有至少三种更平常的来源：其一，单核测序中测到的 fast-type mRNA 可以来自肌纤维胞质残留或核周胞质，而非该核自身转录；其二，免疫荧光分型依赖切片与阈值，IIX 纤维萎缩到一定直径后可能被排除在视野或分割之外（"all MFs located at the image border were discarded"）；其三，两种模态的取样单位不同，纤维数与核数本来就不能直接相减。作者用 RNAscope 做了形态学验证（"Joint RNAscope (MYH1, MYH2 genes) and IF (MYH7 protein) highlighting emerging expression of fast-type mRNAs in slow-twitch (MYH7+) myofiber nuclei"），这是全文质量最高的一步，但图像是"代表性视野"，没有给出阳性纤维比例、没有给出不同供体的计数，因此只能算示例，不足以在两种模态的冲突中定案。

### 人鼠比较用 DEG 集合的 Jaccard，对统计效能高度敏感

`## Common skeletal muscle aging changes in human and mouse` 一节把自产数据与已发表数据整合为 "346,296 cells ... 33 human donors (19–84 years old) and 31 mice (1–30 months old)"，覆盖"over 13 different types of muscles"，然后用 Jaccard 指数比较两物种的衰老差异基因集合："To compare aging DEGs between species, we calculated the Jaccard index"。Jaccard 的分母是两集合的并集，分子是交集；细胞数越多、测序越深的一方，检出的 DEG 越多，交集与并集都会随之变化，因此这个指标无法区分"物种间生物学差异"与"两物种数据集的效能差异"。人类 33 位供体、19–84 岁，小鼠 31 只、1–30 月龄，两边的年龄跨度、组织类型数与细胞数都不同，正文没有对 DEG 数目做任何效能匹配（如下采样到相同细胞数、或按检验效能分层比较）。在这一前提下，"common aging hallmarks"与"human–mouse distinction"两类结论的证据强度都不高。作者对 CCL2 的处理是一个正面例子：写 "Pan-microenvironment upregulation of CCL2 with age was not recapitulated in mice, suggesting an interesting human–mouse distinction"，并紧接着承认 "it is still possible that CCL2 upregulation is a result of biological confounder (comorbidity or ventilation effect)"——这句自我限定应当同样适用于其他所有人鼠差异结论。

### NMJ accessory 核：一个新的细胞状态，还是一团难以分辨的核

这是本文最具原创性的发现，也是最需要外部验证的发现。判定依据是形态学："NMJ endplates were defined based on the characteristic clustering of the nuclei reminiscent of NMJ, which also had an expression of CHRNE."。作者自己写了两条限定："due to the structural complexity of the NMJ area—that is, densely packed nuclei—it is not always easy to distinguish NMJ and NMJ accessory in the same postsynaptic endplate"，以及 RNAscope 中的非特异信号："we found some RNA punctate (as compared to negative control staining) in MF cytoplasm and non-synaptic nuclei. This can be due to either biological mechanisms that have not been identified or non-specific staining that was more frequent on FFPE sections."。在这种判定不确定性下，"a previously unreported type of NMJ accessory nuclei, which tend to co-localize with NMJ and increase considerably with age" 这一增长趋势需要"核的边界可重复划分"作为前提；而聚类的分辨率、核的分割参数、不同供体间的一致性都没有量化。体外功能实验（敲低 SORBS2、EFNA5 后观察 AChR 聚集）确实为这个群体的基因功能提供了支持，但那证明的是"这些基因参与 AChR 聚集"，不是"这群核在体内随年龄增加"。两者之间还差一次谱系或空间验证。

### 无法核实（需补充材料）

核糖体生成下降是否直接导致 MuSC 活化下降（无干预实验）；CCL2 升高的因果来源（作者承认可能是合并症或通气效应）；IIX 纤维"消失"在免疫荧光中的分型阈值与视野排除规则；Jaccard 比较是否做过细胞数或效能匹配；NMJ accessory 核在不同供体、不同切片间的一致性与计数；跨肌肉类型（肋间肌 vs 股四头肌）比较的校正——这些决定结论强度与边界的信息，正文均未提供，本批判无法核实。

DeepSeek
