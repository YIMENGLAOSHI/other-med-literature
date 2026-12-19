# 脂代谢相关关键基因作为急性心肌梗死新型生物标志物的鉴定与验证及泛癌分析（*Aging*，2024）
证据基础：全文（*Aging*，2024；DOI: 10.18632/aging.205860，PMC 正文 HTML）

## 第一遍：研究方法与统计

### "内部验证"用的就是筛选关键基因的那一批样本

`## Workflow diagram and RNA microarray profiles collection` 写"GSE66360, which included 49 patients with AMI and 50 healthy controls, selected as the test cohort"，`## Weighted gene co-expression network analysis (WGCNA)` 写"We analyzed GSE66360 using the WGCNA R package to find gene modules related to AMI"，而 `## Internal and external validation of key genes` 又写"GSE66360 was used as the internal cohort to evaluate the expression and diagnostic value of key genes"。也就是说，模块筛选、hub 基因交集、cytoHubba 的 MCC 排序、差异表达与 ROC 全部发生在同一批 99 个样本上。cytoHubba 的 MCC 排序依据的是共表达网络的拓扑重要性，而这个网络本身就是按 AMI 与对照的分组拟合出来的；随后在这批样本里报告 AUC 0.853、0.839、0.705，属于把训练集当验证集。真正的验证只有 GSE48060（31 对 21）与 GSE60993（17 对 7）两个小队列，以及 10 例对 5 例的 ELISA。

### 独立两组用了配对检验

`## Statistical analysis` 写"Levels of key genes levels in AMI vs. control tissues were compared using the Wilcoxon signed-rank test"。AMI 组与对照组是两组互不相关的受试者，配对符号秩检验要求每一位受试者在两组中各有一个配对观测，这里的结构显然不满足。若实际使用的是 Mann-Whitney U 检验，则方法描述错误；若真的用了 signed-rank，则 P 值与置信区间都不可信。同一句里还有"Levels of key genes levels"的重复用词，说明这一句未经校对。Table 2 中三处 P 值写成"p = 0.000"，而统计一节声明"P < 0.05 was considered statistically significant"——P 值不可能精确等于零，这一写法本身违反报告规范。

### 方法里的 WGCNA 阈值与结果里的阈值不是一套

`## Weighted gene co-expression network analysis (WGCNA)` 写"Genes with absolute gene module membership > 0.8 and gene trait significance > 0.2 were intersected with genes related to lipid metabolism, and were identified as hub genes"，`## Identification of hub genes related to lipid metabolism in AMI` 却写"In accordance with the cut-off criteria (MM > 0.8, GS > 0.1, weight coefficient >0.1), 113 WGCNA-related genes with good connectivity were identified in the dark grey module"。基因显著性阈值在方法里是 0.2，在结果里是 0.1；结果还多出一个"weight coefficient >0.1"的条件，方法中从未出现。阈值直接决定 113 这个数字，而 113 与 1,996 个脂代谢基因取交集得到 28 个 hub 基因，后三步都建立在这 28 个基因上。阈值不一致意味着 28 这个核心数字无法复核。

### 用拓扑排序选出三个基因，却称其为"脂代谢相关"标志物

`## Construction of a PPI network and selection key genes` 写"We established 28 hub genes and used the STRING database ... to construct a PPI network ... analyzed using Cytoscape to calculate the top 3 genes ranked by MCC. As seen in Figure 3B, TLR 2, S100A9, and HCK were the top 3 key genes"。MCC 是蛋白质互作网络的拓扑中心性指标，它与"脂代谢"没有任何必然联系；被选出的三个基因中，TLR2 是模式识别受体，S100A9 是钙结合蛋白，HCK 是 Src 家族酪氨酸激酶，三者的经典功能都是髓系炎症信号。事实上 `## Functional enrichment analysis of hub genes set` 报告 28 个 hub 基因富集在"response to lipopolysaccharide""response to bacterium""Toll-like receptor binding"，这些条目属于固有免疫而非脂质代谢。把三个炎症基因命名为"脂代谢相关关键基因"，是本文标题与结论中最需要修正的一处概念错位：它们之所以进入分析，只是因为落在 MSigDB 一个名为脂代谢的基因集与共表达模块的交集里。

### ROC 的切点无法跨数据集使用，表里的置信区间还有一处倒置

Table 2 给出三套数据、三个基因各一个"cut-off value"：GSE66360 为 7.478、9.246、6.893，GSE48060 为 10.387、13.183、9.965，GSE60993 为 7.857、15.014、11.604。这些数值是芯片表达量（GPL570 与 GPL6884 两种平台）在各自归一化尺度上的读数，既没有单位也没有给出归一化方法，因此换一个平台就必须重新估计切点，不能作为临床阈值使用。表内还有一处不可能的区间：GSE48060 的 S100A9 写作"AUC 0.757 ... 95% CI 9.621–0.893"，置信区间下限 9.621 大于上限 0.893，显然是把 0.621 误写成 9.621。同表 GSE60993 的 TLR2 与 HCK 特异度均为 1.000，而该数据集的对照只有 7 例，特异度 1.000 意味着零假阳性，其 95% 置信区间下限仅 0.694，在这样的样本量下"特异度 100%"不构成任何临床意义的证据。

### 十个病例对五个对照的 ELISA 不能支持"良好的诊断标志物"

`## Patient samples and ethics statement` 写"Ten patients with AMI and 5 healthy controls who visited the department of emergency ... from January to June 2022 were enrolled as the external validation cohort"，`## Key genes were assessed by ELISA` 写"The results showed that the levels of TLR2, S100A9, and HCK were significantly higher in the AMI group than in the control group"。这一组数据没有报告任何临床特征（年龄、性别、发病到采血的时间、梗死部位、肌钙蛋白水平、合并症、用药），没有说明对照组如何排除冠心病，没有做盲法，也没有为 ELISA 结果计算 ROC 或 AUC。摘要却写"Internal and external validation (including ELISA) showed that these were good biomarkers of AMI"。10 对 5 的样本在任何一个方向上都不足以评价诊断效能：即便两组差异真实，也无法估计灵敏度与特异度，更无法判断这些蛋白是否只是急性期反应的非特异升高。

### 芯片测的是全血 mRNA，ELISA 测的是血清蛋白，两者不是同一个量

三个 GEO 数据集（GSE66360、GSE48060、GSE60993）都是外周血样本的表达谱，本文的分析单位是白细胞中的 mRNA；ELISA 测的是血清中 TLR2、S100A9、HCK 的蛋白浓度。`## Statistical analysis` 又把比较对象写成"AMI vs. control tissues"，用词上把血液当成了组织。mRNA 与血清蛋白之间没有给出任何相关性分析，也没有说明血清 S100A9 主要来自中性粒细胞与单核细胞的分泌、而 TLR2 主要是膜蛋白（其可溶性形式在血清中的来源与意义不同于膜表达）。因此"基因表达升高"与"血清蛋白升高"被并列当作同一件事的两重验证，实际上它们回答的是不同问题。

### 泛癌分析没有校正也没有分层

`## Pan-cancer analysis` 写"We downloaded sequencing data from 34 tumor types from TCGA ... Sequencing information from the corresponding normal tissues was obtained from the GETx database"，随后用 Wilcoxon 比较肿瘤与正常、用 Cox 评价预后。这里有三处结构性缺陷：一是 TCGA 肿瘤与 GTEx 正常组织来自不同队列、不同处理流程，差异中混有强烈的批次效应；二是 34 个瘤种乘 3 个基因共 102 次比较，没有任何多重检验校正；三是 Cox 分析没有说明是否 adjusted、是否用连续表达量、切点如何确定，也没有报告 HR 与置信区间。结果段对每个基因逐一列出"与预后差相关"和"与预后好相关"的瘤种，这种正负并存的结果恰恰说明泛癌层面的关联方向不稳定，却被用来支持"这些基因可能连接 AMI 与肿瘤"。

### 无法核实（需补充材料）

WGCNA 软阈值 12.087 是幂次还是拟合指数（幂次应为整数）；模块合并的具体参数与模块稳定性；1,996 个脂代谢基因所用的 MSigDB 基因集名称与版本；28 个 hub 基因的完整列表；cytoHubba 使用的 MCC 参数；三个 GEO 数据集的样本临床特征与平台归一化方法；ELISA 的稀释倍数、标准曲线范围与批内批间变异；10 例 AMI 的发病时间与采血时点；泛癌分析中 Cox 模型的协变量与切点；Supplementary Figure 1、2 与 Supplementary Table 1 的实际内容。以上均未提供，本批判无法核实。

DeepSeek
