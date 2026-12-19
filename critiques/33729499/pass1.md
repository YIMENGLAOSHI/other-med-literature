# 用重复测量评估全基因组 DNA 甲基化在吸烟与肺癌风险之间的作用（*International journal of epidemiology*，2021）
证据基础：全文（*International journal of epidemiology*，2021；DOI: 10.1093/ije/dyab044，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 工具变量的 F 统计量是 2.4，第一步孟德尔随机化从起点就不成立

`Statistical analysis` 中写"One-sample MR using the two-stage least square (2SLS) method was applied to investigate a causal relationship between smoking and DNA methylation"，工具是三个 SNP 组成的吸烟遗传评分（rs6265/BDNF、rs1051730/CHRNA3、rs3025343/DBH）。结果段的对应句是："The genetic score explained 1.8% of the variance in smoking with an F statistic of 2.4."

F = 2.4 是弱工具变量的教科书数值。常规判据是 F > 10，低于这个值，2SLS 估计的偏倚方向会向观测关联靠拢，标准误被严重低估，置信区间失去覆盖率。作者自己在讨论里承认"our genetic instrument for smoking was weak"，但摘要仍然写"Two-step MR analyses showed evidence for a causal effect of smoking on DNA methylation"。

支撑这句摘要的是"Eleven sites showed statistical evidence for a causal association (P < 0.05)"。76 个位点在 0.05 水平上，纯随机期望是 3.8 个；观测到 11 个，没有做任何多重比较校正，也没有给出这 11 个位点的 MR 估计值、置信区间或与 EWAS 估计的差值。用一个 F = 2.4 的工具得到的 11 个名义显著位点，不能支撑"吸烟对甲基化有因果效应"这一层结论——它最多能支撑"遗传预测的吸烟倾向与这 11 个位点的甲基化呈同向关联，且该关联与观测关联的相关为 R = 0.74"。

### 128 名对照的发现集放在 5×10⁻⁸ 的门槛下，效应量的精度与阈值不匹配

`Genome-wide DNA methylation analysis` 写"After QC and functional normalization, 864 674 DNA methylation sites in 542 samples (139 cases and 137 controls in HUNT2, 131 cases and 135 controls in HUNT3) remained"，`Identification of DNA methylation sites associated with smoking` 开头又收紧到"was performed in 128 of the 137 controls, due to missing data on the smoking phenotype"。

也就是说，76 个吸烟相关位点是从 128 个人身上筛出来的，用的是全基因组显著性阈值 5×10⁻⁸。样本量与阈值之间有一个直接的后果：能过阈值的只有效应量最大的位点（Table 1 里 cg05575921 的系数是 −0.052，P = 2.97E-36，这一档可以过；而排在末尾的 cg19089201 系数 0.016、P = 4.91E-08，刚好压线）。真正的问题不在于能否过线，而在于这个样本量下效应量的标准误有多大、置信区间有多宽——正文与 Table 1 都只给了系数与 P 值，没有给任何一个位点的标准误或置信区间。

同一节的暴露定义也值得算一遍：七级吸烟表型把"从不吸烟"到"当前≥20.1 包年"编成 0 到 6，系数解释为"difference in DNA methylation beta-value per one level increase"。这意味着效应量依赖于这个七级编码的间距，而 0 到 1（从不吸烟到既往≤10 包年）与 5 到 6（当前 10.1–20.0 到当前≥20.1 包年）在生物学上不是等距的。用一个等距假设下的线性系数去描述剂量-反应，Fig. 3 的箱线图看起来是单调的，但单调并不等于线性。

### "复现"用的是同一批人的第二次采血，不构成独立验证

`Confirmation of EWAS for smoking` 写"Among the 76 sites, 75 sites (i.e. except cg23079012) were confirmed after Bonferroni correction (actual P-value × 76 < 0.05) using repeated measurements with LMRSE (n = 124)"，随后又写"Estimates from the EWAS for smoking and the LMRSE analysis showed a strong correlation for the 76 sites (R = 0.99, P < 2.2 × 10⁻¹⁶)"。

这 124 人与发现集的 128 人是同一批 HUNT 对照，只是把 HUNT2 与 HUNT3 两次采血都放进了模型。R = 0.99 不是复现成功的证据，而是同一批人、同一暴露、同一批位点的必然结果：两次测量共享个体、共享遗传背景、共享吸烟习惯。真正意义上的复现需要在独立人群里做，本文没有。摘要的措辞是"which was confirmed by analyses using repeated measurements from blood that was collected at 11 years apart for the same individuals"——句子本身是准确的，但"confirmed"这个词在读者心里唤起的是独立样本复现，两者不是一回事。

重复测量本可以回答另一个更有价值的问题：甲基化是否随吸烟改变而改变。`Change in smoking status` 那一段给了答案，但样本被切成三组：16 人减少、88 人不变、24 人增加。23 个"增加"的人里还包括 14 个"current to current"（作者的编码把持续吸烟算作暴露累积增加）。以这样的分组做出 5 个位点的剂量-反应（Table 2），每一个系数都建立在个位数到二十余人的格子上。

### 542 份样本来自 280 个人，两次 EWAS 被当成两次独立检验

`Study design and population` 写"including 140 incident cases who developed lung cancer during 2009–13 and 140 age- (±3 years) and sex-matched controls"，甲基化一节写"a total of 560 pre-diagnostic blood samples that were collected from 280 study subjects on two occasions"。

数据结构是 280 人 × 2 个时点 = 560 份，QC 后 542 份。这个结构在三个地方被当成独立数据处理。其一，肺癌 EWAS 先在 HUNT2（139 例 vs 137 对照）做一次，再在 HUNT3（131 例 vs 135 对照）做一次，两次的分析单位都是"样本"，而两批样本里是同一批人。其二，结果段用"17 sites overlapped between HUNT2 and HUNT3"来描述两次结果的一致性，这句话隐含"两次独立"的前提，实际是同一个体在 11 年前后的重复测量，一致性会被个体内的稳定性抬高。其三，吸烟 EWAS 与肺癌 EWAS 都在同一批人身上做，两个 EWAS 的交集（"30 sites from HUNT2"）因此不是两个独立筛选的交集。

正确的做法是把个体作为随机效应放进一个模型，或者至少在报告重叠位点数时说明两批样本的个体重叠比例。文中唯一用了个体层面结构的是 LMRSE（cluster-robust standard errors），而它只用于吸烟的确认分析，没有用于肺癌。

### 中介分析的中介变量本身就是暴露的标记，61% 的间接效应无法与残余混杂分开

`Mediation effects of DNA methylation` 写"The 30 smoking- and lung cancer-overlapped DNA methylation sites from HUNT2 were tested as potential mediators between smoking and lung cancer, among which 14 sites were identified"，并给出"the indirect effect carried by the weighted mediation score accounted for 61% of total effect from smoking phenotype to lung cancer development"（Table 4，加权中介评分 0.61，95% CI 0.17–0.97）。

这个 61% 有一个结构性问题：进入中介分析的 30 个位点，全部是吸烟 EWAS 与肺癌 EWAS 的交集，而肺癌 EWAS 在调整吸烟后"no DNA methylation sites survived adjustment"。两句合起来读，含义是：这 50 个（HUNT2）肺癌相关位点的信号可以被吸烟解释掉。既然如此，把它们当作"吸烟→肺癌"路径上的中介，等于用一个由吸烟定义的变量去分解吸烟的效应。

传统中介分析的三条假设（暴露-中介无未测混杂、中介-结局无未测混杂、无暴露-中介交互）在这里一条都没有检验。作者在讨论里其实点破了这一点："Our results indicate this might have been due to residual confounding in the previous mediation analysis"——他们用这句话批评 Fasanelli et al. 的观测性中介分析，却把自己的 Table 4 留在正文里当成结果呈现。同一套方法，用在别人身上叫残余混杂，用在自己身上叫中介效应。

### beta 值的线性回归：局限性里承认异方差，正文里没有改

`Strengths and limitations` 写"We used the beta-values of DNA methylation for EWAS as they have intuitively biological interpretation. However, beta-values have severe heteroscedasticity outside the middle methylation range"，并引了两篇方法学文献说明"beta difference directly obtained from the beta-value linear regression model can give biased results when beta-values are not between 0.2 and 0.8"。

这段自陈是准确的，但它描述的问题正好命中本文的两张主表。Table 1 的系数从 −0.052 到 0.030，Table 3 的系数从 −6.805 到 −68.254，后者显然不在 0.2–0.8 的中段。作者知道正确的做法是改用 M 值（logit 变换），并且在第二步 MR 的 Table 5 里确实用了 M 值（"Per 1-unit increase of DNA methylation M-value"），却把 EWAS 与中介分析留在了 beta 尺度上。同一篇文章里两套尺度并用，Table 4 的间接效应因此无法与 Table 5 的因果估计对齐。

### 无法核实（需补充材料）

第一步 MR 的样本（是 128 名对照还是全部 280 人）、11 个名义显著位点的 MR 估计与置信区间；76 个位点各自的效应量标准误；发现集的统计功效计算；HUNT2 与 HUNT3 两批样本的个体重叠比例与在肺癌 EWAS 中如何处理个体内相关；LMRSE 的聚类单位；细胞组成估计所用方法与是否把粒细胞比例作为中介而非混杂；12 个代理变量（SVA）的解释方差与是否吸收了吸烟信号；18 份未通过 QC 的样本的排除原因；Table 3 系数的尺度（beta 还是 M 值）；中介分析是否检验暴露-中介交互与顺序 ignorability；加权中介评分的权重来源。以上几项分别决定第一步 MR、肺癌 EWAS、中介分析这三块结论能否成立，正文均无对应材料，Supplementary Table S1、S3 不可得。

DeepSeek
