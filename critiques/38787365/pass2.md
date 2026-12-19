# 脂代谢相关关键基因作为急性心肌梗死新型生物标志物的鉴定与验证及泛癌分析（*Aging*，2024）
证据基础：全文（*Aging*，2024；DOI: 10.18632/aging.205860，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 三个"标志物"与中性粒细胞的关联是同义反复

`## Immune infiltration in AMI and key genes` 写"Key genes were all positively correlated with the infiltration of Macrophages, Neutrophils, Treg, pDCs, HLA, CCR, inflammation-promoting, and Parainflammation"，Discussion 又写"Neutrophils and macrophages were positively associated with key genes in our study, which indicated that they may play an important role in the onset and progression of AMI."问题在于被检验的三个基因本身几乎就是髓系细胞的标志：S100A9 是中性粒细胞与单核细胞的主要胞质蛋白，HCK 是髓系特异的 Src 家族激酶，TLR2 高表达于单核细胞与中性粒细胞。用这些基因的表达量去和免疫细胞浸润比例做 Spearman 相关，得到的正相关是定义使然，而不是发现了新的生物学。同理，ssGSEA 显示 AMI 组中性粒细胞与巨噬细胞评分更高，也可以直接由病例对照的白细胞构成差异解释（AMI 患者外周血中性粒细胞增多是常识），并不需要 ceRNA、WGCNA 或免疫浸润分析来揭示。

### "脂质代谢"这个框架从头到尾没有被数据支持

引言用大量篇幅论证脂代谢与 AMI 的关系：LDL-C 沉积、他汀、游离脂肪酸、肥胖与高脂血症。但被选出的三个基因没有一个参与脂质合成、转运或氧化：TLR2 识别脂多糖与脂蛋白，S100A9 是钙结合蛋白，HCK 是吞噬相关激酶。`## Functional enrichment analysis of hub genes set` 报告的富集条目也印证了这一点——"response to lipopolysaccharide"、"response to bacterium"、"Toll-like receptor binding"、"phagosome"、"IL-17 signaling pathway"。真正与脂质直接相关的条目只有"fat digestion and absorption"与"cholesterol metabolism"，而这两个条目在 28 个基因的背景下很可能由少数几个基因驱动。把整个研究框定为"脂代谢相关基因"，会让读者以为发现了脂质代谢与 AMI 的新联系，实际上本文展示的是"AMI 时外周血髓系炎症基因表达升高"，这个结论在二十年前就已确立。

### AMI 与肿瘤之间的推论跨越了两层证据

摘要结论写"In addition, AMI and tumors may be related through the inflammatory immune response"，Discussion 写"These key genes may serve as a bridge between AMI and tumor, and may be potential therapeutic targets"。支撑这一推论的全部数据是：三个炎症基因在多种肿瘤中表达高于正常组织，且与部分瘤种的预后相关。这最多说明"炎症相关基因在肿瘤中也有异常表达"，与"AMI 患者更容易得肿瘤"或"两种疾病共享机制"之间隔着人群层面的流行病学证据与机制层面的实验。引言引用的"心血管疾病患者肿瘤风险增加 76%"与"日本 5,000 例心脏病患者肿瘤发生率是对照的四倍"都是他人研究，本文没有做任何队列分析来检验这一关联。把两个疾病各自的基因表达结果叠加成一个"桥梁"，是本文最容易被误读的地方。

### 泛癌结果自相矛盾，却被概括为"多数肿瘤中高表达并与预后差相关"

`## Pan-cancer analysis of key genes` 逐基因列出了方向相反的瘤种：TLR2 在 LGG、THYM 中高表达与预后差相关，在 LUAD、SKCM、MESO 中却与预后好相关；S100A9 在 LGG、KIRC、LUAD、UCEC、LIHC、LAML、UVM 中与预后差相关，在 HNSC、SKCM、MESO 中与预后好相关；HCK 在 LGG、LAML 中与预后差相关，在 CESC、SARC、SKCM 中与预后好相关。摘要却写"pan-cancer analysis showed that the key genes were highly expressed in most tumors and were associated with poor prognosis"。当同一个基因在一半瘤种里"预后差"、在另一半里"预后好"时，它不构成任何方向一致的预后标志物；这种模式更常见的解释是免疫浸润在不同瘤种中的双相作用，或不同瘤种的样本构成与分期差异。作者没有讨论方向不一致的原因，只在结论中保留了有利的一半。

### 诊断标志物的定位缺少与现有指标的比较

AMI 的诊断依赖肌钙蛋白，其灵敏度与特异度在发病数小时后即达高水平，且已有高敏检测。本文报告的 AUC（0.705 至 0.853）若要与临床决策相关，至少需要与肌钙蛋白头对头比较，或证明在肌钙蛋白阴性、发病极早期的人群中有增量价值。文中既没有肌钙蛋白数据，也没有做任何增量模型（例如在肌钙蛋白基础上加入 TLR2 后的 NRI 或 IDI），却在摘要与结论中写"novel diagnostic biomarkers of AMI"。三个基因在 AMI 中的升高更可能是急性炎症的伴随现象，这类标志物在鉴别诊断（例如 AMI 与脓毒症、肺炎、创伤）中的特异度通常很差，而本文的对照组是"健康对照"，不是"因胸痛就诊但排除 AMI 的患者"，后者才是临床真正面对的比较人群。

### 对照组的定义与来源都没有交代

`## Patient samples and ethics statement` 只写"Ten patients with AMI and 5 healthy controls who visited the department of emergency"，没有说明对照为何到急诊就诊、是否做了心电图与肌钙蛋白、是否有冠心病危险因素、年龄性别是否匹配。GEO 数据集的对照同样只有数量（GSE48060 为 21 例、GSE60993 为 7 例），没有基线表。在诊断准确性研究中，对照组的选择直接决定特异度：若对照是完全健康者，任何炎症标志物都会显得"特异"；若对照是胸痛但非 AMI 者，特异度通常大幅下降。本文两处对照都属于前者，因此报告的特异度（0.800 至 1.000）不能外推到临床情境。

### 讨论中的机制段落与本文数据无关

`## DISCUSSION` 用长达数段的篇幅介绍中性粒细胞释放 MMP-9、抑制 NK 细胞、分泌转铁蛋白为乳腺癌细胞供铁、释放 VEGF 与 FGF-2 促进血管生成，以及心肌梗死后 DAMP 释放、补体激活、M1/M2 巨噬细胞极化。这些内容都来自他人研究，本文没有测量其中任何一个分子，也没有做细胞或动物实验。Discussion 末段写"These results indicated that HCK may be associated with tumors and AMI"，而 HCK 与肿瘤的关联仅来自泛癌数据库中的表达相关。讨论的功能应当是解释本文结果，而不是以综述替代结果；当机制段落远长于结果段落时，读者容易把文献综述误读为本文的发现。

### 无法核实（需补充材料）

三个 GEO 数据集的病例与对照基线（年龄、性别、合并症、用药）；AMI 的诊断标准（STEMI/NSTEMI、肌钙蛋白阈值、心电图标准）；对照的排除标准；ELISA 采血时点与发病时间的关系；是否设盲；泛癌分析中 Cox 模型的调整变量；三个基因在肿瘤与正常组织比较中是否校正了肿瘤纯度；是否存在任何细胞或动物实验。以上均无法从正文核实。

DeepSeek
