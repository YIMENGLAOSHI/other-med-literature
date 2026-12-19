# 左右半结肠癌差异及各自预后预测模型的综合分析（*BMC Gastroenterology*，2022）
证据基础：全文（*BMC Gastroenterology*，2022；DOI: 10.1186/s12876-022-02585-3，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 左半比右半预后好的比较没有做任何调整

摘要第一句结果写"R_cancer patients had lower survival than L_cancer patients"，Discussion 写"right-sided CRC tend to have worse prognosis than left-sided CRC patients"。Table 1 给出的生存在两组为 Alive 161/197（81.7%）对 Alive 177/240（73.8%），P=0.047；但同一张表显示右半年龄偏大（≥65 岁占 65.8% 对 54.3%），而这正是总生存最强的单一预测因子。全文没有任何一处对左右半的生存差异做多因素校正，没有报告 HR 与 95% CI，Fig. 2A 只有一条 KM 曲线。以未校正的 P=0.047 作为"右侧预后更差"的依据，同时又用多因素 Cox 分别建模，前后方法标准不一致。

### 肿瘤纯度既是核心发现又是未控制的混杂

`## Differential immune microenvironment` 报告右半"had a lower tumor purity and higher ESTIMATE and immune scores"，Discussion 又把"changes in the tumor microenvironment associated with tumor purity"列为生存差异的原因。问题在于 ESTIMATE 的纯度和免疫评分是从表达谱反推的量，而左右半的转录组差异本身就可能主要来自间质与免疫细胞比例不同。把纯度当作解释变量，却不在任何 Cox 模型或差异表达分析中校正它，等于用一个由表达数据算出的量去解释同一批表达数据的差异。十个基因构成的风险评分没有做纯度校正，因此无法排除这些基因只是纯度或免疫浸润的替代指标。

### 免疫治疗的结论没有任何治疗数据

摘要末句写"R_cancer patients in low-risk groups may be more beneficial from immunotherapy"，正文写"immunotherapy in R_cancer low-risk patients may be more beneficial"。支撑这一说法的全部证据是：右半低风险组的免疫评分、ESTIMATE 评分、免疫检查点基因与 HLA 家族基因表达更高（Fig. 11）。本文没有 MSI/MMR 状态、没有 PD-L1 免疫组化、没有免疫治疗用药记录、没有治疗反应或生存获益的分组比较。免疫检查点表达高既可以意味着"更可能受益"，也可以意味着"适应性免疫抵抗"，方向并不唯一。以一个未经治疗的回顾队列推断治疗获益，跨越了预后标志物与预测标志物之间那条必须由交互检验跨越的界线。

### "首次分别建模"这一定位缺少检索依据

Discussion 开头写"This study is the first to separately build predictive models for L_cancer and R_cancer, to the best of our knowledge."本文引用的文献里已有按部位或侧别分类的分子分型研究与结肠癌预后列线图（如"Prognostic nomogram of prognosis-related genes and clinicopathological characteristics to predict the 5-year survival rate of colon cancer patients"），而"按侧别分别建模"在方法上只是把样本一分为二各跑一遍 LASSO，本身不构成新的方法学贡献。以"首次"作为创新点，却没有给出检索策略与时间范围，读者无法核实。更实在的增量应是模型间的比较（例如合并建模与分侧建模的预测性能差异），本文没有做这个比较，因此也无法证明"分开建模"比"一起建模"更好。

### 外部验证的说法与实际做的事不对应

`## Data sets` 用"external validation set"命名本院 102 例，读者会预期看到独立的生存验证；实际只有 5 个基因的 qRT-PCR 表达比较。而且验证的基因并非全部：左半模型有 10 个基因，Fig. 10 只验证了 DAND5、SMPD1、KNG1、NKPD1、CYP11A1 五个；右半同样只验证了 ZC3H12C、LPO、METTL11B、PTGS2、MOCS1 五个。Discussion 写"We revealed that the prognostic gene expression results were consistent with the outcomes of our survival analysis, indicating that our results are reproducible and reliable"，把"肿瘤与癌旁表达有差异"混同为"与生存相关"。表达差异与预后关联是两个不同的命题，前者不能验证后者。

### 十个基因里有五个是 lncRNA，却按蛋白编码基因的口径讨论

左半风险评分包含 KNG1、CYP11A1、SMPD1、DAND5、NKPD1 五个蛋白编码基因，加上 RP11-59D5_B.2、CTD-2184C24.2、RP11-680F8.3、RP11-51F16.9、CTD-2012K14.8 五个以克隆号命名的转录本；右半包含 MOCS1、PTGS2、PLEKHA8P1、ZC3H12C、LPO、METTL11B 六个编码基因与四个 RP11 转录本。Discussion 用整段篇幅逐一讨论这些基因的蛋白功能（PTGS2 经 miR-21 促炎、SMPD1 编码酸性鞘磷脂酶、CYP11A1 羟化维生素 D3、KNG1 抑制 PI3K/Akt），随后写"there has been no reported association between MOSC1, RP11-278A23.1... and cancer"。也就是说，对 lncRNA 没有任何功能或机制解释，却被赋予了与编码基因相同的生物学地位。qRT-PCR 验证也只报了表达方向，没有说明用了哪些引物来区分这些转录本亚型。

### 分侧建模的两个模型结构不同，却没有解释为什么

左半列线图据结果段由"Risk, pathological M, pathological stage, gender, and age"构成，右半由"Risk, pathological N, pathological T, and age"构成。同一疾病、同一批变量，两侧保留下来的临床因素完全不同，而正文对此唯一的解释是"These results may be related to our different models for L_cancer and R_cancer"，属于循环解释。若两侧的多因素结果确实不同，应报告每个变量的 HR 与 P、以及两侧的样本量与事件数差异（左半训练集 19 例死亡、右半 37 例），并说明这种差异可能是把握度而非生物学造成的。本文没有做这一步，读者容易把"变量入选不同"读成"左右半结肠癌生物学不同"。

### 免疫浸润的比较没有处理成分数据的性质

CIBERSORT 输出的 22 种免疫细胞比例在每个人体内相加为 1，属于成分数据。`## Differential immune microenvironment` 逐一比较各细胞类型的比例，用的是 Wilcoxon 检验，没有做成分数据的对数比转换，也没有对 22 次比较做多重校正。一种细胞比例升高必然伴随其他细胞比例下降，因此"右半 CD8 T 细胞更高、M0 巨噬细胞更低"这类成对出现的结论，部分是数学约束的产物。同样，Fig. 12 用相关系数描述风险评分与免疫评分的关系，没有说明是 Pearson 还是 Spearman，也没有给出相关系数数值。

### 无进展与总生存之外的终点全部缺失

本文只有 OS 一个结局，没有无病生存、复发时间或治疗反应。对于Ⅱ期与Ⅲ期结肠癌，临床决策的核心是是否给予辅助化疗，而辅助化疗的获益需要按侧别与分子分层的交互来评估。本文的列线图预测 OS，却在结论中写"provide a basis for the personalized and precise treatment of L_cancer and R_cancer"，把预后工具当作治疗决策工具。这一点在讨论中完全没有触及。

### 无法核实（需补充材料）

左右半的生存差异在调整年龄、分期、性别后的 HR；两侧样本在 MSI 状态、BRAF/RAS 突变、辅助化疗比例上的分布；免疫治疗相关结论是否有任何用药记录支撑；十个基因在独立公共队列（如 GEO 中的结肠癌队列）中的预后重复结果；风险评分与肿瘤 purity 的相关性；lncRNA 的注释来源与转录本编号。以上均无法从正文核实。

DeepSeek
