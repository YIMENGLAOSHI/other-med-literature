# 左右半结肠癌差异及各自预后预测模型的综合分析（*BMC Gastroenterology*，2022）
证据基础：全文（*BMC Gastroenterology*，2022；DOI: 10.1186/s12876-022-02585-3，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 146 加 189 等于 335，正文却写 332

摘要写"We enrolled 335 colon cancer patients (146 L_cancer patients and 189 R_cancer patients) from The Cancer Genome Atlas (TCGA) data sets"，`## Data sets` 一节却写"which includes transcriptome data for 332 CRC patients (146 L_cancer patients and 189 R_cancer patients)"。146 与 189 相加是 335，不是 332。同段紧接着写"somatic mutation data for 329 CRC patients (142 L_cancer patients and 187 R_cancer patients)"，142 加 187 恰为 329，说明作者在写第二句时是核对过的，第一句的 332 与括号内的两个数字不相容。Table 1 的分列是左半训练集 103、内部验证集 43、外部队列 51，合计 197；右半 133、56、51，合计 240。103 加 43 等于 146、133 加 56 等于 189，与括号内数字一致。因此 332 是多出来的一个错数，而它出现在方法的第一句，读者无法判断最终进入分析的转录组样本究竟是 332 还是 335。

### 训练集只有 19 例死亡，却拟合了十个基因的 Cox 模型

Table 1 显示左半训练集 103 例中"Dead 19 (18.4%)"，右半训练集 133 例中"Dead 37 (27.8%)"。`## Construction of prognostic gene model` 写"we obtained 10 genes associated with the prognosis of L_cancer patients and 10 genes associated with the prognosis of R_cancer patients"，再加上临床变量构成的列线图。左半训练集每个变量只对应 1.9 个事件，右半为 3.7 个事件，远低于预测模型通行的每个变量至少 10 个事件的经验下限。在这一事件数下，LASSO 选出的十个系数会严重不稳定，任何一次重抽样都会换掉其中若干基因。摘要中"prognostic models have great stability"这句，与这个事件/变量比直接冲突。

### "全时段 AUC"被当成主要指标写进摘要

`## Construction of prognostic gene model` 报告左半训练集 1、3、5、7 年与全时段的 AUC 分别为 0.554、0.582、0.593、0.597 与 0.862，右半为 0.557、0.610、0.626、0.692 与 0.835。摘要只写"The AUC values of the risk score for OS in L_cancer were 0.862 in the training set and 0.914 in the testing set, while those in R_cancer were 0.835 in the training set and 0.857 in the testing set"，没有说明 0.862 与 0.835 是"全时段"值。1 年 AUC 0.554 已经接近随机猜测，3 年与 5 年也只有 0.58 至 0.63。把唯一超过 0.8 的那个时点单独写进摘要，读者会以为模型在所有时间尺度上都表现良好。更基本的是，"all-time"ROC 是把所有时点的信息合并计算的一个累积量，它天然高于任一时点 AUC，用它作为"预测能力"的代表需要专门说明，正文没有。

### 内部验证集的 AUC 由 8 例死亡算出

`## Internal validation of the prognosis genes model` 写左半测试集 1、3、5、7 年与全时段 AUC 为 0.597、0.696、0.722、0.723 与 0.914，右半测试集为 0.679、0.725、0.771、0.801 与 0.857。Table 1 显示左半内部验证集 43 例、死亡 8 例，右半 56 例、死亡 15 例。也就是说，0.914 这个数字来自 43 人中 8 例事件的排序，任何一个患者被重新分类都可能让它变动 0.05 以上。作者没有给出任何 AUC 的置信区间，也没有给出事件数，只写"the AUC values ... were high and similar, indicating that the model had good predictability and stability"。0.597 与 0.914 之间相差 0.317，把这种跨度称为"similar"缺乏依据。

### 五折交叉验证的取值范围被当成稳定性的证据

同一节写"The AUC values of fivefold cross-validation were 0.860, 0.792, 0.908, 0.854, and 0.978, respectively, and the integrated AUC value was 0.863"，摘要则写"AUC values in fivefold cross-validation were between 0.727 and 0.978, proving that the two prognostic models have great stability"。五个折的 AUC 从 0.792 到 0.978，跨度 0.186；加上右半的 0.727 至 0.838，整体跨度 0.251。交叉验证的价值在于看折间波动，波动这么大恰恰说明模型对样本划分敏感。此外"integrated AUC"不是标准统计量，正文没有给出它的定义与计算方式。

### 风险评分的切点在左右两侧相差十倍

`## Construction of prognostic gene model` 先写左半"The cutoff of risk score is 7.801 ... Scores lower than 7.801 have been defined as low-risk ... while scores higher than 7.801 have been defined as high-risk"，随后写右半"The cutoff of risk score is 11.981 ... Scores lower than 1.981 have been defined as low-risk R_cancer patients, while scores higher than 1.981 have been defined as high-risk"。同一段里 11.981 与 1.981 并存，相差整整十倍。这不是无关紧要的笔误：右半风险评分的公式包含 10 个基因（系数从 −0.722 到 1.100），任何按 1.981 分组的人都会把绝大多数样本划入高风险组，Figure 7C 的生存曲线也就不再对应文中描述的模型。审稿时只要按公式手算一个样本，就会发现这个矛盾。

### 生存相关基因的初筛用了未校正的 P<0.05

`## Construction of prognostic gene model` 写"we first screened genes using the Kaplan–Meyer method in DEGs with P < 0.05, in order to screen survival-related DEGs as candidate genes affecting prognosis. Then, to avoid model overfitting, we performed a multivariate Cox regression analysis with the LASSO penalty algorithm"。用于初筛的 DEGs 有数千个（左半上调 540、右半上调 1507，加上下调与肿瘤/正常比较的 8,850 个），在数千个基因上逐一做 log-rank 检验并取 P<0.05，假阳性会有上百个；LASSO 随后在这批已被筛选过的基因里再选，无法纠正初筛阶段的选择偏倚。整个流程在同一训练集上完成，测试集只用于最后报告 AUC，因此测试集并不是独立的验证。

### 富集分析的 FDR 阈值写成 0.5

`## Differentially expressed genes and functional annotation` 写"L_cancer up-regulated DEGs were enriched in 38 GO terms and 3 KEGG pathways (FDR < 0.5, Fig. 2D), while R_cancer up-regulated DEGs were enriched in 129 GO terms and 2 KEGG pathways (FDR < 0.5, Fig. 2E)"，而在肿瘤与正常组织比较处写"1139 GO terms and 65 KEGG pathways (FDR < 0.05)"。同一篇论文对同类分析用了两个差一个数量级的 FDR 阈值，其中 0.5 意味着允许一半的富集结果为假阳性，实际上等于不做控制。左半与右半的通路数（38 对 129）差异很可能部分来自这个宽松阈值，而正文把它当作生物学差异来描述。DEG 本身的筛选标准是"|log2 FC|> 1 and P < 0.05"，也是未校正 P。

### 所谓外部队列只做了表达量验证，没有生存验证

`## Data sets` 把本院 51 例左半与 51 例右半患者定义为"external validation set"，Table 1 也给出了他们的生存状态（左半 Alive 42、Dead 9；右半 Alive 40、Dead 11）。但 `## External validation of the prognosis signature by qRT-PCR` 只做了 5 个基因的相对表达比较，没有计算风险评分，没有画生存曲线，也没有报告外部队列的 AUC。因此"external validation"在本文中只验证了基因表达方向，没有验证模型。更麻烦的是，这个队列的 T 分期与 TCGA 差异极大（左半 T4 占 58.8% 对 TCGA 的 6.8%；右半 74.5% 对 15.0%），作者在结果中写"The difference in the T stage may due to the poor stage of patients from our hospital, but it does not affect the internal validation"——这句话只解释了内部验证不受影响，却没有说明为什么一个分期构成如此不同的队列可以被称为模型的外部验证。

### 无法核实（需补充材料）

332 与 335 之间哪一个是最终分析样本；TCGA 中结肠癌与直肠癌的界定（右半定义为盲肠、升结肠、肝曲，左半定义为脾曲、降结肠、乙状结肠，直肠是否纳入未说明）；生存时间的起点（手术日期还是诊断日期）与随访截断；10 个基因的入选路径（是否全部通过 LASSO 非零）；风险评分所用表达值的归一化方法与单位；风险评分切点的确定算法（maxstat 还是中位数）；qRT-PCR 的引物序列与内参稳定性；外部队列的随访时长与失访；免疫浸润分析中 CIBERSORT 的置换检验阈值；TMB 计算所用的外显子总长度。以上均未提供，本批判无法核实。

DeepSeek
