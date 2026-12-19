# 乳腺癌原发灶与配对转移淋巴结肿瘤的单细胞图谱（*Nature Communications*，2022）
证据基础：全文（*Nature Communications*，2022；DOI: 10.1038/s41467-022-34581-2）

## 第一遍：研究方法与统计

### 16 次独立捕获，批次键却只写了"病人"

方法节对整合参数的交代是完整的一句话："batch_key = 'patient', n_pcs = 35"。这意味着 8 位病人被当作 8 个批次，而每位病人贡献原发灶（PT）与转移淋巴结（LNMT）各一份，于是"一个批次"内部恰好包含了本文要比较的那一对组织。由此产生一个无法回避的结构问题：PT 与 LNMT 是分两次手术取材、分两次解离、分两次上机的，两次之间的技术差异（解离时长、组织硬度、细胞活率、文库复杂度）与"原发 vs 转移"这一生物学对比完全重合，任何只按病人分组的整合都无法把它们分开。

作者没有报告任何可以估计这一混杂的量：没有每份样本的细胞活率、中位基因数、测序饱和度，也没有同一样本重复上机的桥接实验。8 对样本、16 次捕获、118,845 个细胞，全部比较都建立在这 16 次捕获可直接互比的前提上，而这个前提既未被检验，也未被声明为假设。

### 细胞比例被声明为"自然组成"，但没有任何一项数据支撑这句声明

方法节有一句决定全文地基的话："As the tumor cell suspensions were thoroughly mixed and captured without bias, this ratio reflected the natural cellular composition within the tumor."

这句话包含两个未经检验的前提：其一，混匀与捕获无偏；其二，解离对不同细胞类型的回收率相同。第二条恰恰是单细胞领域最容易被推翻的一条：纤维间质丰富的原发灶与淋巴细胞密集的淋巴结，在胶原酶消化下的解离效率、黏附损失与细胞存活都不同，造釉细胞与成纤维细胞在实体瘤中通常被系统性低回收。本文没有加内标（spike-in）、没有做解离前后组织学对照、没有报告各样本的细胞类型回收率，"无偏"因此只是一个断言。

而这个断言承载了全文最多的结论：B 细胞与 CD4 T 细胞在 LNMT 富集、上皮细胞与 CD8 T 细胞及 CAF 在 PT 富集、DC 亚群的组织偏好、CAF 亚型的 HER2+ 偏好，全部以百分比为因变量。若回收率本身随组织类型变化，这些百分比变化中就有一份无法归因于生物学。

### 统计单位在样本与细胞之间来回切换

同一篇文献里出现了至少三种统计单位。Fig. 1d 与 Fig. 5c 以样本为单位（图注写"PT: n = 8 samples, LNM: n = 8 samples"，two-sided Wilcoxon，mean ± SD），这是与设计匹配的做法。Fig. 2d 则以细胞为单位（图注写"PT: n = 9224 cells, LNMT: n = 7275 cells"，two-sided Wilcoxon），把来自 8 位病人的 CD8 T 细胞当作 16,499 个独立观测；由于同一病人的细胞高度相关，这种比较的 P 值会被系统性放大。Fig. 2f、Fig. 2l、Fig. 5e、Fig. 5j、Fig. 7c 的差异表达同样以细胞为统计单位（Wilcoxon + Benjamini-Hochberg）。

最不一致的一处是 Fig. 5f：MHC II 类基因在 DC-C3-LAMP3 中 PT 与 LNMT 的比较，图注写"The black board pattern indicates the significance of the unpaired 2-sided t-test"。同一病人的 PT 与 LNMT 是配对样本，却用了非配对检验；表达量是零膨胀的计数型数据，却用了 t 检验；同一张图的其他面板用 Wilcoxon，这一个面板换成 t 检验。三处方法选择都没有说明理由。全文没有一处使用以病人为随机效应的混合模型或伪批量（pseudobulk）聚合，而这是当前单细胞差异表达的标准做法。

### 两处事后剔除，阈值都不在预设里

T 细胞受体分析剔除 2 例：结果节写"We found that patient 2 and patient 4 had very rare immune cells, which were removed from the downstream analysis"，方法节写"we excluded patient 2 and patient 4, who had low T-cell capture rates"。两处理由措辞不同（细胞极少 vs 捕获率低），也没有给出捕获率数值与判定阈值，"very rare"到什么程度被剔除，读者无从判断。剔除后 TCR 相关结论（克隆扩增比例、STARTRAC 的 expansion 与 transition）建立在 6 例上，图注也如实写了"n = 6"，但正文叙述未提示样本已减半。

恶性细胞比较剔除 3 例：判据是"patients that have at least 20 cells in each tissue"。20 个细胞是一个极低的门槛，既非预先设定，也未做敏感性分析；剩下 5 例时，作者自己写下"Few significant genes are shared across patients"。于是主结论（抗原提呈通路在转移灶下调）最终建立在"5 例中 4 例"之上，而这一路径选择是在看到细胞数分布之后做出的。

### 生存曲线用 45／55 分位把中间一成切掉

Fig. 2m 的 TCGA-BRCA 分析，方法节写得分组方式："The signature scores were grouped into high and low expression groups by the 55th and 45th quantile values, respectively."即高表达组取 55 分位以上、低表达组取 45 分位以下，中间 10% 的病人被直接丢弃。这一设置没有先例引证、没有敏感性分析（例如中位数切分或连续变量 Cox），也没有说明为何要留出 10% 的空档。

同一分析把 HER2+（67 例）、LumA（421 例）、LumB（192 例）三个亚型合并，仅做 log-rank 检验得 P = 0.032，未报告风险比与置信区间，未校正分期、年龄、治疗，也没有在任何独立队列中复核。三个亚型的预后基线差异很大，合并后"cluster 3 / cluster 2 比值高者生存更短"这一结论究竟反映比值、还是反映亚型构成，从文本无法分辨。

### 配体—受体推断被写成"responsible"

细胞通讯用 CellPhoneDB，参数为每类细胞随机下采样 1000 个、标签置换 1000 次、仅保留 P < 0.05 的配体—受体对。全文没有说明对上千对配体—受体做了多重检验校正，也没有给出各对的实际表达比例与置换分布。在这一输出之上，正文写"PLA2G2A: α4β1 integrin, OGN: HLA-DRB1, VSIR:CCL4L2, FN1:α4β1 integrin, and DPP4:CCL3L1 interaction complexes were found to be responsible for the association of PLA2GA+ CAF with immune cells."

"responsible"是一个因果词，而 CellPhoneDB 的输出只是"两类细胞分别表达某配体与某受体"的统计富集，既不证明分子间结合，也不证明功能后果。全文对这一点的唯一实验支撑是 THP-1 迁移实验（Fig. 6f，单一浓度 0.5 μg/ml，n = 3），而该实验检验的是 PLA2G2A 蛋白对单核细胞系的趋化，与上述五个复合物中的任何一个都无直接对应。

### 无法核实（需补充材料）

16 份样本各自的细胞数、细胞活率、中位基因数与测序饱和度；解离方案在 PT 与 LNMT 之间是否一致；"混匀无偏"的验证实验；Fig. 1d 中 p = 0.076 对应哪一类细胞；患者 2 与患者 4 的 T 细胞捕获率数值与剔除阈值；"至少 20 个细胞"这一门槛的依据与敏感性分析；TCGA 生存分析的 HR、95% CI 与协变量；CellPhoneDB 结果的多重检验处理；THP-1 迁移实验的剂量梯度与阴性对照——正文与可见材料均未提供，本批判无法核实。

DeepSeek
