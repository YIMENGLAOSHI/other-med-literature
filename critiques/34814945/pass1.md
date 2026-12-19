# 克罗恩病肠系膜脂肪组织中的菌群促进小鼠结肠炎（*Microbiome*，2021）
证据基础：全文（*Microbiome*，2021；DOI: 10.1186/s40168-021-01178-8，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 对照组的描述自相矛盾，而且是一组大肠癌患者

「Study design and sample collection」写：「Sixteen patients diagnosed with colorectal cancer based on non-specific symptoms, endoscopic and histopathologic findings of CD, were classified as non-CD controls」。这句话本身读不通：既然诊断的是结直肠癌，依据里却出现"克罗恩病的内镜与病理表现"。从上下文看，作者想说的应当是"因非特异症状就诊、经内镜与病理排除了 CD、最终诊断为结直肠癌的 16 例患者作为非 CD 对照"。即便按这个理解，用结直肠癌患者做对照仍有实质问题：结直肠癌患者本身存在肠道菌群失调、黏膜免疫改变与肠屏障损伤，其肠系膜脂肪在解剖上与肿瘤引流区相邻；把这样一组人与 CD 患者比较，观察到的差异既可能来自 CD，也可能来自肿瘤宿主状态，而作者没有设置第三组（例如非炎症、非肿瘤的良性病变手术患者）来拆开这两种可能。对照的年龄也显著低于或高于病例（正文写「patients with CD were significantly younger than controls」），作者仅以一句「the age of patients did not significantly affect any omics datasets」带过，没有给出年龄与主坐标轴的相关分析。

### AUC 0.986 来自同一批 48 例，没有训练/测试划分

「Presence of Proteobacteria in mAT is associated with the development of CD」一节写：「The RF model that maximized the strength of the CD prediction identified 16 important families in mAT … The model based on these important families exhibited an accuracy of 0.91 … which achieved an area under the receiver-operating characteristic (ROC) curve (AUC) of 0.986 to distinguish a patient with CD or non-CD」，随后又说同一批样本上「exhibited an outstanding performance to predict post-operative endoscopic recurrence in CD patients (AUC = 0.852)」。这里有三个叠加的乐观偏倚来源：其一，特征数（16 个科）是"取使预测强度最大"的那一个，等于用结局来选模型复杂度；其二，特征重要性排序与 AUC 都在同一批 48 例与 16 例上计算，没有任何训练/验证划分或交叉验证；其三，复发预测的标签也来自这 48 例本身。以 64 个样本、16 个特征拟合随机森林，得到 0.986 的 AUC 是过拟合的典型表现，而不是判别能力的证据。作者在正文中没有报告交叉验证的 AUC、没有报告复发亚组的例数（48 例中有多少例达到 Rutgeerts ≥ i2 完全未给），也没有在独立队列中验证——文中唯一的新验证队列是 12 例 CD 与 6 例非 CD 的 qPCR，只用于 A. pulmonis 的定量，未用于模型验证。

### 代谢组差异只用 p<0.05，没有 FDR

Figure 1f 的图注写「Twenty-eight metabolites were significantly (Studentʼs t-test, p < 0.05) enriched in mAT from 48 CD, while 19 metabolites were significantly enriched in 16 non-CD controls」。非靶向代谢组通常检出数百至数千个特征，在这样一个特征数下以未校正的 p<0.05 作为差异标准，假阳性的期望值会远高于 28。同一篇文章在转录组一侧用了 FDR<0.05（「significantly differentially expressed genes (DEGs) (FDR < 0.05)」），在微生物一侧用了 LEfSe 的 LDA>3，唯独代谢组没有做任何多重校正——三套组学的差异标准不统一，而后续的网络分析（Figure 2d）正是建立在这些未经校正的代谢物之上。若代谢物列表本身包含大量假阳性，那么"微生物—代谢物—免疫转录本"三者之间的相关性网络就有相当一部分是噪声驱动的。

### 抗生素与抗生素浓度的单位写错了

「In vitro stimulation by bacteria」写「Gentamycin (100 μL/ml) and kanamycin (100 μL/ml) were then added」。庆大霉素与卡那霉素的浓度单位应为 μg/mL 或 mg/L，"μL/mL"是体积比，无法据此配制。同一段还写「Kanamycin (100 μL/ml)」，两种抗生素用了同一个错误单位。这一处虽是笔误，但它影响的是"细菌被杀死后刺激是否仍成立"这一关键对照：如果抗生素浓度不足，残留的活菌会继续分泌毒素，细胞因子的升高就可能来自细菌生长而非初始刺激；如果浓度过高，细胞本身的毒性会叠加到读数上。没有正确的浓度，这段体外实验无法复现。

### 从 32 个种里挑出 5 株，挑选标准没有写

结果写「a total of 174 bacterial strains were isolated and identified as 32 species」，随后进入功能实验时只剩五株（以及用于拆分的 4-mix）。正文没有说明这五株是按什么标准从 32 个种里选出来的：是分离频率最高的五个种？是在 CD 与对照之间差异最大的五个？是体外刺激 IL-6/TNF-α 最强的五株？还是在预实验中能稳定定植的五株？这个标准决定了后续全部在体实验的归因范围——如果选的是"体外刺激最强"的菌，那么"5-mix 致结肠炎"这一结果在某种程度上是选择的结果而非发现；如果选的是"CD 中丰度最高"的菌，那么结果的意义在于"最常见的菌最具致病性"。作者在讨论中把 Achromobacter pulmonis 定位为"主要驱动者"，却没有交代它是如何进入这五株之列的。此外，32 个种的鉴定依据（16S 全长？gyrB？全基因组？）与 174 个单克隆的保存方式（是否保藏于公共菌种库、有无编号）也未说明，其他实验室无法索取这些菌株来重复实验。

### 无法核实（需补充材料）

16 例对照的年龄、肿瘤部位与分期；年龄与主坐标轴的相关分析；随机森林的交叉验证 AUC、特征数选择曲线与复发亚组的例数；复发的定义与随访时长分布；代谢组的特征总数与 FDR 校正结果；KM 曲线的分组切点、风险人数与 log-rank P；小鼠实验每组的确切 n 与重复次数；Fig. S1–S12 的内容；A. pulmonis 的菌株保藏号与全基因组信息。以上正文与图注均未提供，本批判无法核实。

DeepSeek
