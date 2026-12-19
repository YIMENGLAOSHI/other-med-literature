# 结直肠癌 lncRNA 相关竞争性内源 RNA 网络的构建与综合预后分析（*Frontiers in Genetics*，2020）
证据基础：全文（*Frontiers in Genetics*，2020；DOI: 10.3389/fgene.2020.00583，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 富集分析的头号命中是肌肉收缩与唾液分泌，这是组织构成的信号

`## Functional Annotation` 在描述 DEmRNA 的 GO 结果时写"Biological processes of GO analyses were suggested to focus on muscle contraction (GO:0006936) and muscle system process (GO:0003012)"，KEGG 则列出"neuroactive ligand–receptor interaction (hsa04080), drug metabolism–cytochrome P450 (hsa00982), salivary secretion (hsa04970), and cAMP signaling pathway (hsa04024)"。对结直肠癌而言，"肌肉收缩""唾液分泌""神经活性配体—受体相互作用"这三个条目都不是肿瘤生物学的常见主题，而是正常结肠平滑肌层、唾液腺与神经组织表达谱的典型特征。它们出现在癌与癌旁组织的差异基因富集结果首位，最可能的原因是样本中正常组织比例不同——癌组织浸润的平滑肌与间质比例、以及癌旁组织取材时附带的黏膜下肌层，都会主导这类条目。作者没有做肿瘤纯度或组织成分的校正，却把富集结果直接表述为"CRC 的致病机制"，这是把取材差异读成了生物学差异。

### 从相关到因果的一句跳跃

`## Conclusion` 写"our research specifies that tumorigenesis occurs through the dysregulation of ceRNA network"。全文提供的是三组关联：差异表达、数据库预测的 miRNA 结合关系、以及与生存的统计相关。没有任何一个环节是实验验证的——没有荧光素酶报告、没有 RNA pull-down、没有 Ago2 免疫沉淀、没有 miRNA 模拟物或抑制剂的表型实验。Discussion 自己写"these lncRNA–miRNA–mRNA novel potential interaction hypotheses require further investigation and experimental confirmation"，与结论中"specifies that tumorigenesis occurs through"的确定语气直接冲突。用"occurs through"描述一个纯计算推断的网络，是本文最明显的一处越界。

### "首次"的三处表述被本文自己的参考文献推翻

Discussion 写"From our understanding, our study is the first that combines a ceRNA network with TCGA data and constructs a miRNA-related risk score to evaluate the OS of CRC patients"，又写"As far as we know, this is the first nomogram to combine clinicopathological data with lncRNA, miRNA, and mRNA signatures"。本文参考文献中就包含 Li 等 2018 年的"Construction and analysis for differentially expressed long non-coding RNAs and MicroRNAs mediated competing endogenous RNA network in colon cancer"（PLoS One），以及 Song 与 Fu 2019 年的"Circular RNA-associated competing endogenous RNA network and prognostic nomogram for patients with colorectal cancer"（Frontiers in Oncology），后者正是"ceRNA 网络 + 列线图"的组合。作者引用了这些文献，却在同一篇文章里主张首次，说明文献定位未经核对。创新点若建立在已被占据的"首次"之上，读者对其增量的判断会被误导。

### 与既往列线图比较 C-index，却没有给出可比的口径

Discussion 写"We reviewed some published nomograms for prognosis prediction in CRC, which were contained RNA signatures and clinical features. We found that the C-index of our nomogram was significantly greater than that of other nomograms."正文没有列出这些列线图的 C-index 数值、队列规模、随访时长与终点定义，也没有做任何统计检验（C-index 之间的比较需要基于同一队列的配对检验或自助法，跨队列的数值比较不构成"显著"）。本文的 0.838 是在风险评分由同一数据拟合、变量来自同一数据筛选的条件下得到的表观值，与文献中已做乐观度校正的 C-index 不在同一尺度上。用"significantly greater"描述这种比较，属于方法学上的范畴错误。

### 免疫与分子分层的缺失使"ceRNA 网络"无法定位在已知生物学里

结直肠癌的预后差异有很大一部分可由 MSI/MMR 状态、BRAF 与 RAS 突变、肿瘤部位（右半与左半）解释，而这些变量在本文中一个都没有出现。Table 1 只有年龄、性别、部位、复发、肿瘤状态、残端、分期与 TNM。风险评分与生存的强关联可能只是 MSI-H 或右半肿瘤比例在高低风险组间不平衡的投影。作者在讨论中用大段文字介绍 H19、MIR17HG、ST8SIA6-AS1 的既有功能，却没有一处检验这些 lncRNA 的表达是否与 MMR 状态或 CpG 岛甲基化表型相关。对于一份声称构建了"调控网络"的论文，缺少这一层分层，网络就只是若干统计相关的集合。

### 内部分层的结果被当作外推依据

`## Establishment and Internal Validation of the Nomogram` 用图 9A 至 9D 展示按列线图总分（NTP）分组的生存曲线在"主队列"与三个验证子集中一致。由于三个子集都是主队列的随机抽样子集，四张图本质上描述的是同一批人的同一条曲线在不同抽样下的形态，一致是必然的。真正的分层验证应当在独立队列或至少在不同中心、不同年份的病例中进行，而作者在局限性中承认"It is difficult to find a suitable similar dataset in other databases for external validation of this nomogram. However, the risk-prediction model presents optimal predictive power."——先承认无法外部验证，随即用"预测能力最优"填补，这是用自我评价替代证据。

### 方法可迁移性从未被讨论

风险评分依赖九个 lncRNA、八个 miRNA 与五个 mRNA 的具体表达值，其中多个是 ENSEMBL 编号命名的 lncRNA（AC103740.1、AC069120.1、AC016027.1、AL109615.3）与 miRNA（hsa-mir-3942）。这些转录本在不同测序平台、不同注释版本、不同建库方式下的定量一致性没有保障；本文用 Ensembl 99（GRCh38.p13）注释，而 TCGA 的 mRNAseq level 3 数据来自更早的处理流程，两者之间的映射误差未被评估。临床上要使用这个列线图，需要先证明同一批转录本在目标平台的定量可重复，本文没有做这一步。

### 无法核实（需补充材料）

风险评分在 TCGA 内部按 MMR/MSI 状态、BRAF/RAS 突变、左右半分层后的表现；九个 lncRNA 与五个 mRNA 是否与肿瘤纯度相关；ceRNA 关系中 lncRNA 与 mRNA 表达是否正相关（ceRNA 假设要求二者同向变化，本文未报告这一检验）；网络中的 miRNA 表达是否与靶基因负相关；列线图在不同分期亚组中的校准；是否存在任何实验验证。以上均无法从正文核实。

DeepSeek
