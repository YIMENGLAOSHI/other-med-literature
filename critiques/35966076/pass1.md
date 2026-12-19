# 血浆游离 DNA 的 5-羟甲基胞嘧啶谱反映糖尿病肾病的分子特征（*Frontiers in Endocrinology*，2022）
证据基础：全文（*Frontiers in Endocrinology*，2022;13:910907；DOI: 10.3389/fendo.2022.910907）

## 第一遍：研究方法与统计

### 差异分析只用名义 P 值，没有 FDR

Methods 写 "differentially hydroxymethylated genes (DhMGs) in autosomes between DM and DKD samples were detected using the negative binomial generalized linear model in DESeq2 package (|log2FC| > 0.5 and p-value<0.05)"。DESeq2 的标准输出含校正后的 padj，作者没有用；随后得到 "2366 hyper-hydroxymethylated genes and 3430 hypo-hydroxymethylated genes"，合计 5796 个（Fig. 2E 的图注也写 "5796 DhMGs"）。在 17 例与 14 例的组间比较中，以名义 5% 为阈值，假阳性数量随检验个数线性增长；5796 这个规模本身说明清单里混入了大量噪声。更麻烦的是，下游全部步骤——与 GSE30528/GSE30529 的交集、STRING 网络、MCODE 模块、cytoHubba 排序——都是在这份未经校正的清单上做的，误差会在每一步被放大而不是被过滤。

### 五个 hub 基因是在同一批样本上选出又同一批样本上评价的

流程是：17 例 DKD 与 14 例 DM 的 cfDNA 差异 → 72 个交集基因 → STRING 网络（"A total of 46 nodes and 124 edges"）→ MCODE 得 8 个模块基因 → 与三种算法各取的前 10 个 hub 取交集 → 5 个基因。随后用这 5 个基因在同一批 31 例样本上做 PCA（Fig. 4E）与聚类热图（Fig. 4F），据此写 "The final 5 genes panel could well distinguish DKD from DM" 与摘要的 "showed a good capacity to distinguish between DKD and DM"。这是在同一条数据上先挑特征再评估判别，属循环论证：只要特征是从这批样本里挑出来的，它们在这批样本上"分得开"几乎是必然的，尤其当特征数（5）与样本量（31）处于同一量级时。全文没有训练集/验证集划分、没有交叉验证、没有独立队列、没有 ROC 曲线，也没有任何 AUC、灵敏度、特异度或 cut-off 数值。既然结论句用的是"能区分"，就必须给出判别指标；缺少这一项，"good capacity"是一个没有测量对象的断言。

### "DM 无 DKD"这一分组本身没有被测量

Table 1 里 UACR 与 24-h 尿蛋白两行只有 DKD 列有数值（"2.5 (1.6) g/g" 与 "1.7 (0.4) g/d"），DM 列与 Control 列都是 "–"；同一张表里 Control 组的 Creatinine、Serum Urea、Cysc、eGFR 四行也全是 "–"。这意味着：入组为"DM 无 DKD"的 14 例，没有尿白蛋白数据来排除早期 DKD（按本文自己引用的 KDIGO 标准，UACR ≥30 mg/g 即达标），而 13 例健康对照没有任何肾功能数据来排除隐匿性 CKD。整个三组对比的效度建立在一个未测量的变量上。若 DM 组里混入早期 DKD，DKD 与 DM 的 5hmC 差异会被稀释，得到的"标志物"其实是疾病分期的替代物；若对照组里混入 CKD，则差异可能来自肾功能而非糖尿病。

### 把"未达显著"当作"组间可比"

Table 1 的年龄为 Control 43.4 (7.2)、DM 47.9 (9.9)、DKD 51.1 (16.7)，P=0.257；性别 6/7、9/5、9/8，P=0.902。作者据此写 "There were no statistically signiﬁcant differences in subject age, gender ... among the three cohorts"。但 7.7 岁的均值差在 13 例与 17 例的规模下，检验效能很低，"未检出差异"不能推出"没有差异"。年龄对 cfDNA 的 5hmC 谱有直接影响（细胞更新、造血克隆），这不是可以忽略的协变量。同样未报告的还有糖尿病病程、降糖药物（胰岛素、SGLT2 抑制剂等）、降压药与他汀、血压、BMI、吸烟——这些在 DKD 组与 DM 组之间几乎必然不平衡，且都与炎症和 cfDNA 释放相关。全文的相关分析没有对任何一个协变量做校正。

### 五次相关分析报告了结果，二十次没有

Methods 写 "Correlation analysis between the clinical parameters and hub genes level was performed using Pearson correlation"，Results 写 "the correlation analysis of 5 individual genes and clinical detection indicators, such as eGFR, creatinine, serum urea, UACR and 24-h urine protein, were performed. Data revealed that 5 hub genes were signiﬁcantly negatively correlated with eGFR (Figure 5). Other indicators have no obvious correlation, and the results are not shown."。按这段描述，检验次数为 5 个基因 × 5 个指标 = 25 次，报告了 5 次阳性的，20 次阴性的没有展示，也没有任何多重比较校正；Fig. 5 只画了散点与拟合线，正文与图注都没有给 r 值与 P 值。在 n=17 的 DKD 组里，Pearson r 的 95% 置信区间很宽，五个"显著负相关"不足以支撑"5hmC 水平反映肾功能"。

### 统计方法与数据结构

Methods 写三组比较用 "one-way analysis of variance and Kruskal Wallis H test"，两组用 "unpaired t-test and Mann Whitney U test"，但没有说明哪些指标用了参数、哪些用了非参数，也没有说明三组比较显著后是否做事后两两检验及如何校正。Table 1 的 P 值列未标注检验方法，读者无法把某个 P 值对应到某种检验。Fig. 2B（"Number of 5hmC peaks detected per million reads"）与 Fig. 2C（不同基因组特征的分布）都只给星号，未写检验；Fig. 5 的相关分析同样未写是否做了正态性检验——5hmC 水平若以 RPM 计数表达，其分布通常右偏，用 Pearson 而非 Spearman 需要理由。

### 传统统计量缺失，峰值合并规则也未说明

5hmC-Seal 部分写 "Peak regions that appeared in more than 10 samples and that were less than 1000 bp were combined into one uniﬁed catalog for each patient"。三组分别有 13、14、17 例，"超过 10 例"这一阈值既未论证也未做敏感性分析；测序深度、cfDNA 投入量、文库复杂度、技术重复的一致性都没有报告。Fig. 2B 显示 DKD 组"每百万 reads 的峰值数显著少于 DM 与 Control"，这既可能是生物学差异，也可能是 cfDNA 投入量或文库效率的差异——文中没有给出 cfDNA 浓度（ng/mL）与投入量，因此这一"整体差异"无法排除技术来源。

### 小鼠验证与人群结论不在同一测量层面

小鼠部分写 "Select 8-week-old male C57BL/6 mice, weighing 20-22g ... 60mg/kg STZ was intraperitoneally injected for ﬁve consecutive days ... The model cycle was 8 weeks and 16 weeks, respectively"，然后用 Western blot 检测五个基因的蛋白。这里没有写每组动物数、没有写内参与定量方法、没有写 8 周与 16 周各自的结果差异，Fig. 6 只给 "***p < 0.001" 一个档位。更关键的是测量对象不同：人群端测的是血浆 cfDNA 的 5hmC，小鼠端测的是肾组织蛋白，两者之间既无同一种修饰的测量，也无同一组织的对照。以肾组织蛋白升高来"验证"血浆 5hmC 标志物，跨了两个层面。

### 无法核实（需补充材料）

DM 组的 UACR 与 24-h 尿蛋白；对照组的肾功能与尿检；三组的糖尿病病程、用药、血压、BMI、吸烟；cfDNA 浓度与建库投入量；测序深度与技术重复一致性；DESeq2 的 padj 与检验规模；72 个交集基因的完整清单；GSE30528/30529 的差异分析方法与阈值；5 个 hub 基因相关分析的 r 与 P；小鼠每组例数与 Western 定量方法——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
