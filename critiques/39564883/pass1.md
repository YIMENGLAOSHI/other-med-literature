# 整合转录组分析揭示精神分裂症表征的新分子标志（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202407628，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 差异表达阈值实际上没有阈值

`## 5. Experimental Section` 的 "Extraction of Characteristic DREGs" 一节写 "significance determined as P-value < 0.05 and |logFC| > 0"。`|logFC| > 0` 意味着任何方向上的非零变化都算差异，唯一的筛子是名义 P<0.05，而全文没有出现 FDR 或 Benjamini–Hochberg 校正。四套数据（CMC、HBCC、LIBD、Dataset 1）先各自取 DESeq2、edgeR、limma 三法结果的交集，再取交集基因所富集通路（P<0.05）的共有基因，得到 70 条通路、600 个基因（Figure 2M,N）。三次交集确实压掉了一部分假阳性，但它压的是"三种算法不一致"的部分，不是多重检验：每个数据集内部仍是数万个基因逐一检验，名义 5% 的水准在高维小样本下会产出数以千计的假阳性，这些假阳性经交集后仍会残留在 600 个基因池里。RFE 再从 600 个基因里按"平均 AUC 最优"挑出 184 个（Figure 2O）。整条管线没有任何一步控制假发现率，最终的 184 个"疾病响应核心基因"是在未校正的候选池里按预测性能筛出来的——这是性能导向的选择，不是推断导向的发现。

### 脑组织与全血被合成为一个训练集

Figure 1 的流程图与 "SCZ Characterization via ML Models" 一节都写明 "Four training sets of RNA-seq data were combined to create a unified dataset"。四套里三套是前额叶尸检脑组织（CMC、HBCC、LIBD），一套是外周血。把两类组织拼接后训练单一分类器，风险不止批次：组织来源造成的表达差异幅度通常大于疾病与对照的差异，模型完全可能借助"这是脑还是血"的隐含特征完成拟合，而 SVA 在抹平批次的同时也可能抹平组织差异，使结果既难解释也难复现。Figure 7B 报告四个内部测试集 AUC 分别为 73%、81%、88%、85%，同一模型同一流程下跨度 15 个百分点，与"各测试集组织来源不同"这一解释相容。作者既未分层训练，也未给出"仅血""仅脑"两个对照模型，读者无法判断 89.21% 的交叉验证准确率中组织贡献占多少。

### 外部验证只有 30 人，特异性验证只有 12 人

Dataset 2（10 例 SCZ、20 例对照）被称为外部测试集，`## 2.4.` 报其准确率 83%、AUC 85%。30 人的样本上 AUC 的区间估计宽度通常在 ±0.15 上下，正文只给点估计。Dataset 3 更小：`## 5. Experimental Section` 写 "Dataset 3 with 6 SCZ and 6 non-SCZ psychiatric patients"，Figure 7C 的 AUC 79%、准确率 83% 就来自这 12 人；图注还写 "Only 1 out of 6 SCZ patients was misclassified, and only methamphetamine-induced psychosis was not differentiated among the 6 non-SCZ diseases"。以 6 例为单位报告错分个数，随机波动足以让 AUC 在 0.6 到 0.95 之间移动，"能区分 SCZ 与非 SCZ 精神障碍"这句话在统计上没有落脚点。更值得追问的是：唯一未被区分的是甲基苯丙胺所致精神病，这暗示模型对"精神病性状态"敏感而对"精神分裂症"未必特异，正文对此无一字讨论。

### 基因集比较把基因当成了重复

`## 2.2.4.` 一段写 "DREGs: P = 0.085, hub genes: P < 1×10−8, module 1: P = 0.020, module 2: P = 0.001"，同一句的前半却说 DREGs "showed higher expression levels compared to BG genes"。P=0.085 在作者自设的 0.05 水准下不显著，文字却按"更高"陈述，结论与统计量直接冲突。更根本的问题在检验单位：Figure 5 图注交代 "All values are presented as mean expression levels across genes within each gene set"，即每个组织每个集合只有一个均值，参与检验的实际单位是基因而非样本，而同集合内基因表达高度相关（hub 基因多为高表达、广泛互作基因），有效样本量远小于名义 n。BrainSpan 用 one-way repeated measures ANOVA、HBT 报 "all P < 1×10−16"，这类极小的 P 值在这个数据结构下更像是把上千个基因当成了上千次独立观测。

### 动物"验证"的检验与样本

`## 2.2.5.` 用 MK-801 造模，每组 n=8，只取雄性："All animal experiments were performed using male C57BL/6J mice (n = 8 per group)"。9 个基因在外周血与 PFC 各做 Student's t 检验，正文未提多重比较校正，也未报效应量与置信区间。结果是 8/9 在脑内显著、4/9（KDELR3、PACSIN2、CDK9、PLXND1）在血内不显著，作者的处理是 "their expression trends were consistent"，紧接着写 "Despite small sample sizes, these findings confirm DREGs as reliable SCZ responsive indicators"。"confirm"与"trend"之间隔着一个没做的等效性检验；n=8 的 qRT-PCR 对两倍左右的组间差异本就功效有限，阴性结果不能当作"方向一致"的支持证据。

### PRS 两套模型与"comparable"的措辞

`## 2.3.` 报 UK Biobank 中 genome-wide PRS 与 184-DREGs PRS 均显著（permutation P<0.00001），PsychENCODE 中前者仍 P<0.00001、后者降至 P<0.005，作者随后写其 "comparable to those optimal PRS using genes across whole genome"，依据是 "consistent effect direction with odds ratios (ORs) > 1.1"。OR>1.1 只说明方向为正、效应不为零，不构成与全基因组 PRS 等量齐观的证据；两个模型在同一目标人群的效应量差、增量 R² 或 AUC 差都未报告。PRSice2 在 14 个 P 阈值上寻优后以 100 000 次置换校正，这一步比多数同类研究规范，但协变量只有性别与 3（PsychENCODE）或 4（UKB）个主成分，未纳入年龄与测序批次，而 DREGs 本身是在校正年龄与性别的差异分析里选出的，前后口径不一致。

### 无法核实（需补充材料）

纳入与排除标准、SVA 的具体模型、RFE 的惩罚参数与终止规则全部外置到 "Supplementary Methods"，正文只有指向；四个内部测试集各自的样本量与组间比例未列，只给 AUC 与准确率；Dataset 2 的 30 人、Dataset 3 的 12 人对应的 AUC 区间未报；类别不平衡处理、校准曲线、决策曲线分析在 Figure 7 中均无；人与鼠 qRT-PCR 的 ΔΔCt 计算与内参基因未在正文出现；随机种子、交叉验证的分折方式（是否分层）、scikit-learn 版本未交代。这些信息决定 89.21% 与 AUC 85% 能否被复算，正文均未提供，本批判无法核实。

DeepSeek
