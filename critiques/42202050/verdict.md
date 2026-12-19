# SMC3 在胶质瘤中高表达并与较好预后及 B 细胞相关免疫特征相关（*Technology in Cancer Research & Treatment*，2026）
证据基础：全文（*Technology in Cancer Research & Treatment*，2026；DOI: 10.1177/15330338261454517，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **多因素校正后 SMC3 不再独立，作者自己写了这句话，结论却仍把 SMC3 称作预后标志物（第二遍发现，最要害）**：`## Association of SMC3 Expression With Prognosis` 原文是「multivariate Cox regression adjusting for age, sex, WHO grade, IDH mutation status, and 1p/19q codeletion showed that SMC3 expression did not retain independent prognostic significance across the public datasets (Supplementary Figure 1), suggesting its prognostic value may be confounded by established clinical parameters」。而摘要写「SMC3 is highly expressed in gliomas and is associated with favorable prognosis」，`## Conclusion` 写「may be associated with B cell–related immune responses」并落回「potential as a prognostic and immune biomarker」。多因素模型的 HR、CI 与 P 值一个都没有给，全部指向一张不可得的补充图。缺乏这些数字，读者无法判断校正后的效应是「消失」还是「减弱但仍存在」。

2. **SMC3 高表达几乎等同于「IDH 突变型、1p/19q 共缺失、低级别、年轻、MGMT 甲基化」这一表型，预后关联难以与之分开（第二遍发现，重要）**：`## Correlation of SMC3 Expression With Clinical Characteristics` 报告高 SMC3 与 1p/19q 共缺失（P < 0.001）、年龄 <42 岁（P < 0.001）、MGMT 甲基化（P < 0.01）、IDH 突变（P < 0.01）、低级别（P < 0.01）全部相关。这五个变量正是胶质瘤预后模型的主干，而作者没有做任何把它们与 SMC3 分开的分析：没有在 IDH 野生型内部单独建模，没有把 SMC3 作为连续变量放入含 IDH 的模型并报告似然比，也没有做匹配或倾向评分。随后的亚组分析被用来弥补（MGMT 未甲基化 P < 0.0001、1p/19q 未共缺失 P = 0.035、≤42 岁 P = 0.0067、>42 岁 P = 0.022、男性 P < 0.0001、LGG P = 0.0071），但全文没有一个交互 P 值，十二次比较也未校正；0.035 这个 P 值在 Bonferroni 校正后的阈值应为 0.0042。

3. **免疫与通路两条证据都建立在未校正纯度的反卷积与通用增殖通路上，「B 细胞相关」是命名而非测量（第一遍发现，重要）**：ESTIMATE 显示高 SMC3 组免疫评分与基质评分更低、肿瘤纯度更高（两队列均 P < 0.001），TIMER2.0 又显示 SMC3 与 B 细胞（「Spearman R > 0.25」）及浆细胞（R = 0.358）正相关。这两组结果来自同一份 bulk 表达矩阵，且都与纯度耦合，全文没有一处做偏相关或在模型中校正纯度。GSEA 富集到的四个集合是 PI3K–Akt、MTORC1、MYC_TARGETS_V1 与 V2，属于在多数增殖性肿瘤中都会出现的通路，把它们称为「B cell–related signaling pathways」缺少细胞来源的证据；而高 SMC3 组本身以低级别与 IDH 突变为多，通路富集可能反映分级或 IDH 状态，文中没有在分层内重做 GSEA。交集分析（C7 与 KEGG BCR 取交集得 CHUK、GSK3B、AKT3、PIK3CA，再称「all four converge on the PI3K–Akt signaling pathway」）是筛选条件的算术结果，不是发现；629 个交集基因所对应的分母（Cor > 0.5 的基因数）与所用的 C7 集合名称都未给出。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**。如需引用，只能这样写：「一项整合 CGGA-325（n=325）、CGGA-301（n=301）、TCGA 与两套 GEO 数据、并以 44 例免疫组化作蛋白水平验证的回顾性研究（河北医科大学第二医院，伦理号 2019-R191）报告，SMC3 在胶质瘤中表达高于正常脑组织，在低级别胶质瘤中高于 GBM（IHC 队列 P = 0.016）；高表达组总生存较长（CGGA-325 P < 0.001、CGGA-301 P = 0.006、验证队列 P = 0.018），但校正年龄、性别、分级、IDH 与 1p/19q 后不再具有独立预后意义；SMC3 与 B 细胞及浆细胞的估计浸润比例呈弱正相关（R ≈ 0.25–0.36），该分析未校正肿瘤纯度。」

理由：本文的公共数据整合是扎实的。三个队列的基线表（表 1）可以逐项验算，CGGA-325 与 CGGA-301 的每一行都精确等于各自的总例数，验证队列 44 例的性别、年龄、放化疗、分级、IDH、1p/19q、MGMT 各项也都等于 44，说明统计是逐例做的。免疫组化的方法写得具体：抗体货号 bs-5735R、稀释比 1:200、Allred 评分的 PS 与 IS 逐级定义、两位病理医师独立评分、全片扫描。三个队列的生存结论方向一致，单因素 Cox 的 CI 与 P 值可以互相验算（例如 CGGA-325 的 HR 0.981、CI 0.964–0.998 与 P = 0.028 是自洽的）。讨论部分还主动报告了一个与主流预期相反的现象（多数实体瘤中高表达预示不良，此处相反），并把机制解释限定为「hypothesis-generating」，同时列出三条局限（机制未验证、以相关性为主、验证队列小且分子数据缺失）。

问题集中在证据链的接缝处。第一条接缝是混杂：SMC3 与五个已知预后因素同向相关，而唯一能处理混杂的多因素模型给出了否定结果，作者随后用未校正的亚组分析补位。第二条接缝是测量：免疫浸润与通路富集都来自 bulk 表达，没有组织学或空间证据，也没有纯度校正。第三条接缝是命名：把 PI3K–Akt、MTORC1、MYC 称为「B 细胞相关」，把交集得到的四个基因称为「枢纽基因」，都是用分析步骤的名称替代了生物学结论。

为什么评「中」而不是「低」：低评级的典型形态是数据自相矛盾（同一个量在两张表里不同）或设计根本回答不了问题。本文的数据没有自相矛盾，表 1 与图注的数字可以核对，作者的自我否定（多因素后不独立）也被如实写出，这在以「阳性结果」为导向的文献里并不常见。它的缺陷是推论层面的过度延伸，属于「结论打折后仍可用」的类型。为什么不是「高」：一篇把「不独立」写进正文、却在摘要与结论里保留「prognostic biomarker」定位的文章，其核心主张与自己的关键分析相冲突，引用时必须加上限定。

**归属仅到院系/医院级**。本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**无法核实清单**

- 多因素 Cox 中 SMC3 的 HR、95% CI 与 P 值（Supplementary Figure 1 不可得）；
- 各亚组的事件数、HR 与交互检验结果；
- 亚组分析是否预设、是否校正多重性；
- 免疫组化 Allred 评分的高/低切点及依据；
- 44 例中高表达与低表达各多少例、随访时长、删失比例与死亡数；
- 两位病理医师评分的一致性（κ）；
- CGGA-325、GSE4290、GSE50161 中正常脑组织的例数与来源；
- Cor > 0.5 所筛出的基因总数（629 的分母）；
- C7 中具体使用的基因集合名称；
- TIMER2.0 分析中各算法的分项 R 与 P（方法与图注所列算法不一致）；
- GSEA 的 NES、FDR 与 adjusted P 具体数值；
- 是否做过任何 CD20/CD138 染色或空间免疫分析；
- 数据可得性声明中星号对应的脚注；
- 参考文献的完整信息（文本中仅存标题）。

**最关键的三条修改建议**

1. 把多因素模型搬回正文并据此改写结论：在正文给出含年龄、性别、分级、IDH、1p/19q 的 Cox 模型中 SMC3 的 HR、95% CI 与 P，报告校正前后效应衰减的比例；若确不独立，摘要与结论应改为「SMC3 高表达与较好预后相关，但该关联可由 IDH 突变、1p/19q 状态与分级解释」。亚组分析若保留，须补充交互检验（亚组×SMC3 的交互 P）并声明是否预设、如何校正。
2. 补两项能拆开混杂与测量问题的分析：其一，在 IDH 野生型与 IDH 突变型内分别建模（或按分级分层做 Cox），报告各自 HR；其二，把 ESTIMATE 的肿瘤纯度作为协变量纳入偏相关或多因素模型，重算 SMC3 与 B 细胞、浆细胞的相关，并在 44 例标本上补做 CD20 与 CD138 免疫组化，用组织学计数验证反卷积结果。GSEA 也应在分级或 IDH 分层内重做一次，以判断富集通路是否只是分级差异的投影。
3. 补齐报告要素：给出 Allred 切点及其来源（既往文献、ROC 或预设中位数）、两位病理医师的 κ、44 例的随访与事件数；在正文列出 Cor > 0.5 的基因数与所用 C7 集合的完整名称；把 REMARK 要求的要素逐项对照列出，并把补充材料的具体文件清单与数据/代码的可获取方式写进 Data Availability；统一 1p/19q 与 1P19q、P 值的书写粒度，并修正表 1 中 53.9% 的舍入。

DeepSeek
