# PLOD1 表达水平与胶质瘤预后的公共数据库分析（*PeerJ*，2021）
证据基础：全文（*PeerJ*，2021；DOI: 10.7717/peerj.11422，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### "高表达导致预后差"这句话的方向超出了横断面数据的许可

`## Conclusions` 开头写"high expression of PLOD1 leads to poor prognosis"。全部分析都是对既有队列表达谱与生存记录的关联统计，没有任何干预、敲低、过表达或时间序列，因此能支持的只是"表达量高低与生存长短同期相关"，不能支持"导致"。这一措辞并非孤例：Discussion 写"We can use this model to predict the survival of glioma patients. Therefore, it can help to make clinical decisions for patients, which can avoid overtreatment or undertreatment"，把一条相关系数直接推到治疗强度决策。若按此逻辑，任何与分级共变的基因都可以用来决定是否放疗。因果语言的越界在此处有具体受害者：胶质瘤的放化疗决策有既定分子标准（IDH、1p19q、MGMT），本文提供的 PLOD1 既未与之头对头比较，也未做决策曲线分析。

### ECM 通路这个"机制"很可能是肿瘤纯度与级别的影子

`## DEGs and enrichment pathways analysis of PLOD1` 报告 GO 富集于"extracellular structure organization"，GSEA 中"ECM receptor interaction"NES=1.96、normalized P=0.002，共表达基因是 COL1A1、COL1A2、COL3A1、COL4A1、COL4A2、COL6A2、FN1、HSPG2、CD44、SPP1——全部是间质与细胞外基质成分。PLOD1 本身是催化赖氨酸羟化的胶原修饰酶，因此"PLOD1 与胶原基因共表达"几乎是同义反复；而高级别胶质瘤的间质成分比例、坏死与血管增生都远高于低级别，ECM 类基因在所有实体瘤的表达分析中都是纯度与分级的经典替代指标。作者没有用 ESTIMATE、xCell 或任何纯度校正，也没有在按级别分层的亚组内重做富集分析，因此"PLOD1 通过 ECM 发挥致癌作用"这一机制结论无法与"PLOD1 只是高级别肿瘤的标志"区分。同时，共表达的十个基因在 GEPIA 中全部"高表达且高表达者预后差"，这种齐整的一致性更像是同一个混杂在十个读数上的重复投影。

### "独立的预后指标"是在中位数二分类之后得到的

多因素模型把 PLOD1 高/低二分类与级别、IDH、1p19q、PRS 类型、化疗一起放入，得到 HR=1.283（95% CI 1.128–1.460）。这个结果只能说明"在按中位数切分并已调整上述变量后，高组风险略高"。它不能被表述为"independent prognostic indicator"，原因有三：切点由数据决定，独立性是对切点而言的；模型未纳入年龄以外的临床变量（如体能状态、切除程度、放疗），而这些是胶质瘤生存的强预测因子；模型在同一队列内既拟合又评估。真正的独立性检验需要预设切点、纳入完整协变量、并在外部队列中重复。本文的 TCGA 只被用于重复 KM 与 ROC，没有被用于重复多因素模型或列线图。

### 治疗相关分析只有一个方向，且只调整了一半

`## Data collection and download` 与 Table 1 显示只有 CGGA 提供"postoperative radiotherapy or chemotherapy follow-up and MGMT methylation data"，Table 1 中放疗 501 例（78.8%）、化疗 465 例（73.1%）。多因素模型纳入了化疗，却未纳入放疗，也未报告放疗与 PLOD1 表达的关系。放化疗在胶质瘤中与级别强相关，把化疗放进模型等于在一条因果链的中间节点上做调整，可能引入碰撞偏倚；而漏掉放疗则使"独立"二字更站不住。更根本的是，本文没有任何按治疗分层的生存比较，因此摘要中"biomarker for the treatment of glioma"没有对应的分析。要主张治疗相关标志物，至少需要表达量与治疗交互项，本文没有交互检验。

### 正常对照来自不同平台与不同组织来源

`## PLOD1 gene expression and genomic characteristics in glioma` 写"The expression level of PLOD1 was significantly higher in gliomas than in normal tissues based on the CGGA and GEO datasets (Figs. 2A, 2B, 2C, 2D), and the same results were obtained in GEPIA online analysis in both GBM and LGG (Fig. 2E)"。CGGA 的对照是 20 例"non-glioma brain tissues"，GEO 的对照分别是 23、4、13 例，GEPIA 的对照来自 GTEx 正常脑组织，而肿瘤来自 TCGA。三类对照的组织来源（尸检脑、癫痫灶切除、瘤周组织）与样本处理（新鲜冻存、FFPE、不同建库）都与肿瘤样本不同。用跨平台、跨组织处理方式的对照证明"肿瘤中更高"，在胶质瘤这类正常脑组织富含白质的部位尤其危险：PLOD1 是胶原修饰酶，白质含量与取材部位直接决定其表达量。四个数据集方向一致只能说明这个差异稳定，不能说明它来自肿瘤本身。

### CCLE 的"排名第 4"不是一条证据

`## PLOD1 gene expression and genomic characteristics in glioma` 写"the results from the CCLE database showed that PLOD1 expression in glioma ranked 4th among the cell lines from different cancer tissues (Fig. 2H)"，Discussion 又写"the expression of PLOD1 in glioma was higher than in most cancers based on the CCLE database"。细胞系表达排名既不涉及正常对照，也不涉及患者结局，且 CCLE 中"glioma cell lines"的数目与其它瘤种不可比。这条结果无论真假都不改变任何结论，却被写进结果段与讨论段，属于为凑证据密度而堆砌的分析。

### 外推：WHO 分级体系与 IDH 野生型低级别胶质瘤被合并处理

Table 1 的分级是 WHO II/III/IV，IDH 状态只作为二分类协变量，1p19q 作为另一协变量。按现行的整合诊断，IDH 野生型且 1p19q 非共缺失的低级别肿瘤在生物学行为上接近胶质母细胞瘤，而本文把它们与 IDH 突变型低级别肿瘤放在同一个"LGG"类别里做预后比较。这使得"PLOD1 高表达预后差"很可能部分反映的是 IDH 野生型比例在高低表达组间的不平衡，而不是 PLOD1 的独立效应。Figure 3C 虽按 IDH 状态做了四组生存曲线，但只给出 P<0.001，没有报告四组的人数与交互项 P 值，"regardless of the level of PLOD1 expression"这一句因此没有得到检验支持。

### 单中心数据库的重复使用制造了虚假的"多队列验证"

CGGA 与 TCGA 被当作训练与验证，但两者都用于表达差异（CGGA 20 例对照、TCGA 经 GEPIA）、都用于 KM、都用于 ROC；GEPIA 的生存分析又被用来验证十个共表达基因。同一批数据在不同图里反复以"验证"的名义出现，使读者产生多队列一致的印象。真正的独立验证需要一个本文从未使用过的队列，或至少一个前瞻收集的样本。对于一份完全基于公开数据的再分析，这不是致命缺陷，但把同一数据的第二次使用写成"验证"（"the same results were obtained"、"verified this result"）会误导对证据等级的判断。

### 无法核实（需补充材料）

PLOD1 高表达组与低表达组在级别、IDH、1p19q、年龄上的基线是否可比（正文未给分组基线表）；四个数据集的对照组织类型；是否有任何一批样本经过 qPCR 或免疫组化验证；共表达分析的相关系数与 P 值；GSEA 的 FDR 与富集基因列表；模型是否做了重抽样内部验证；作者的"raw data are available in the Supplementary Files"是否真的随文提供了可读文件。以上均无法从正文核实。

DeepSeek
