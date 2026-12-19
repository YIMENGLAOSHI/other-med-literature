# MELK 可作为胶质瘤的预后标志物并与免疫浸润相关（*Frontiers in Neurology*，2022）
证据基础：全文（*Frontiers in Neurology*，2022；DOI: 10.3389/fneur.2022.977180）

## 第三遍：写作、报告规范与可复现性

### 摘要的结论段写的是另一个基因

摘要 Conclusion 有两句话，第一句说 MELK 是独立预后指标与潜在免疫治疗靶点，第二句是 "In conclusion, these findings suggested that DDOST mediated the immunosuppressive microenvironment of gliomas and could be an important biomarker in diagnosing and treating gliomas."。DDOST 不是本文研究的基因：正文、图题、Figure 1–9、Table 1–2 与 Discussion 都没有任何 DDOST 的数据。这不是读者能自行纠正的笔误——它占据了摘要最末、被引用最多的一格，且与第一句并列成两个互不相干的结论。以 MELK 为主题的结论段出现另一个基因名，多来自同组稿件间的段落沿用；这一句已使摘要整体不可引用，也使读者无从判断摘要中两组 AUC（0.707/0.792/0.791 与 0.762/0.844/0.793）是否也经过同样的搬运。

### 数据集编号与队列缩写各错一处

Methods 写 "(GSE4290, GSE501061, and GSE7696)"，而 Results 与 Figure 1 图注写 GSE50161；GSE501061 在 GEO 中并不存在，与 117 例胶质瘤、13 例正常脑组织对应的是后者。ROC 一段把 CGGA 写成 "CCGA"、TCGA 写成 "TGGA"，一句里两处缩写同时错。Figure 9E 的 P 值写成 "P <v 0.001"，Discussion 写 "matched well-with"。数据集编号是复现的起点，写错一次就要多花一轮检索。

### 诺模图的变量清单有三个版本

Methods 写 "Several variables, including MELK expression, age, gender, grade, IDH mutation, and MGMT promoter methylation, were integrated"（六项，无 1p19q）；Results 写 "age, gender, grade, IDH mutation, MGMT promoter methylation, 1p19q codeletion, and MELK expression"（七项）；Figure 5C 图注列同样七项。方法段漏掉的恰好是与 MELK 关系最强的 1p19q（Figure 2F，****P<0.0001）。校准曲线只写"matched well-with"，没有 C-index、没有 bootstrap 或 optimism 校正，也没有用现成的 TCGA 做外部校准。

### 数据可得性是一句模板话

Data availability 写 "The original contributions presented in the study are included in the article/Supplementary material, further inquiries can be directed to the corresponding author/s."。这句话对本研究不成立：CGGA、TCGA、GEO、GEPIA、CCLE 的数据本来就是公开的，真正需要公开的是本文自产的三样东西——105 例 IHC 的逐例评分与生存数据、把公共矩阵切成高低表达组的 R 代码、ssGSEA 与 CIBERSORT 的输出矩阵。三样都没有编号，也没有仓库。Methods 逐一点名了 limma、GSVA、GSEABase、estimate、sparcl、vioplot、survival、rms、survivalROC，版本只写到 R 4.1.2 与 GraphPad Prism 8.0，却没有一行代码或一个随机种子。

### 伦理只写到委员会名称

Ethics statement 写 "reviewed and approved by the Research Ethics Committee of The Second Hospital of Hebei Medical University"，并写 "The patients/participants provided their written informed consent"。缺的是批号与批准日期，这是回溯性组织研究最常被要求补齐的一项；也没有写 105 例是存档诊断蜡块还是专门留取、有无病例被排除、随访截至何时、生存终点如何定义。Author contributions 交代了谁做实验、谁分析数据、谁负责 R 软件的"study guidance"，但 Methods 里"calculated by two pathologists in a double-blind manner"这项占 105 例全部结论的工作，没有任何作者被列为承担者；若两位病理医师在作者之外，应出现在致谢中。

### 摘要筛掉了对自己不利的那一半

正文报告了 22 类免疫细胞中 15 类的组间比较：9 类升高、6 类降低（B cells naive、B cells memory、plasma cells、T cells CD4 naive、monocytes、mast cells activated，均 P<0.001）。Abstract 只写升高的一侧（"T cells, NK cells resting, macrophages, resting mast cells, and neutrophils"），六类下降一个未提，另外 7 类（CD8、Tfh、γδT、活化 NK、静息与活化 DC、嗜酸粒细胞）在正文里也从未出现。Metascape 结果里 Figure 6B 排在最前的是 neuronal system 与 neuroactive ligand–receptor interaction，摘要同样未提；在脑组织样本中，这两项最可能反映正常神经元成分的混入，属于应当讨论而不是省略的结果。

### 图注把统计责任交给了星号

Figure 1A–C 只写 "***P < 0.001, ****P < 0.0001"，不写检验方法，也不写每组样本量（GSE7696 只有 4 例正常脑组织）；Figure 2A–F 逐格只给不等式（****P<0.0001、**P<0.01），不给精确 P；Figure 8A–F 除图注末尾一句 ***P<0.001 外，未给任何相关系数；Figure 7G 反而给了精确 P 值（0.002、0.003、0.006、0.017），是全文图注里做得最好的一处。三种报告风格（精确 P、不等式、缺检验）并存，读者无法区分缺失处是"未达显著"还是"未做检验"。Methods 的统计段只有 Shapiro–Wilk 加 Mann–Whitney／Dunn／Kruskal，没有一句说明生存分析用的是 log-rank 还是 Wilcoxon、Cox 是否检验了比例风险假设、缺失值如何处理。

### 数据、材料与伦理披露

披露较好的部分：抗体给出货号与克隆号（ab129373，[2G2]）、稀释 1:200、切片厚度 5 µm；IHC 评分规则完整（强度 0–3 乘比例 0–4，合计 0–12，≤6 为低表达），双人双盲判读；标本来源科室与年份写明；伦理委员会名称与逐例书面知情同意均在；三笔基金给出编号（81702299、2022LCTD-B20、20170556）并标明资助方角色；利益冲突为无；开放获取与 CC BY 许可清晰。缺口集中在四件事：无伦理批号、无 105 例的纳排与随访定义、无逐例数据与代码、无补充材料实体——这四项补两段文字即可满足，却直接决定结论能否被第三方重算。

### 无法核实（需补充材料）

- 摘要结论段第二句的来历，以及是否有勘误或更正；
- 105 例 IHC 队列的随访起止、事件数、生存终点定义与失访情况；
- 伦理批号与批准日期；存档蜡块使用的知情范围；
- 两位判读病理医师的身份（作者或致谢对象）与一致性统计（κ）；
- 逐例 MELK 染色评分、临床变量与生存时间的个体级数据；
- ssGSEA、CIBERSORT、limma、survivalROC 的分析脚本与参数；
- 补充材料实体（Supplementary Figure 1A–K、2A–B 在所据文本中只有引用）；
- Figure 1A–C、2A–F、8A–F 各面板所用的检验与每组例数。

## 版本与同行评审状态

文本头给出 RECEIVED 24 June 2022、ACCEPTED 27 September 2022、PUBLISHED 24 October 2022，并列出两位具名评审人与一位栏目编辑，据此可知该刊对本文采用具名评审而非匿名评审。但所据文本没有随文评审报告，没有预印本、勘误或版本更新记录，本库元数据也没有同行评审类型字段。因此凡涉及写作与报告规范的判断，只能按这一份已发表版本作出，无法核对接收稿与正式版之间的差异。

DeepSeek
