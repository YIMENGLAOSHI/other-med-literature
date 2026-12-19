# 小檗碱经整体调节 lncRNA 与 mRNA 表达谱改善高血压小鼠血管功能（*PLoS ONE*，2021）
证据基础：全文（*PLoS ONE*，2021；DOI: 10.1371/journal.pone.0247621）

## 第一遍：研究方法与统计

### 三组设计缺了最该有的那一组

Materials and methods 写明分组为 Vehicle、Ang Ⅱ 与 Ang Ⅱ+Berberine：C57BL/6J 雄性小鼠 8–10 周龄，皮下植入 Ang Ⅱ（1 mg/kg/日）或 PBS 渗透泵，同时饮水给予小檗碱 100 mg/kg/日或溶媒，持续 2 周。缺的是"小檗碱单用（不给 Ang Ⅱ）"这一臂。没有它，就无法判断降压是"对抗 Ang Ⅱ"还是"对基础血压也有作用"；也无法排除小檗碱经降低饮水量、摄食量或体重而间接影响血压。同样缺阳性对照（如氯沙坦），因此降压幅度无法与已知药物对标。图 1a 给出的 SBP 只有组间星号，正文没有列出三组的收缩压数值与差值，读者无法自行计算效应量。

### 芯片每组几只、是否混样，全文未交代

Microarray 一节给的是平台与流程（Arraystar Mouse LncRNA Array v3.0、Agilent G2505C、Quantile normalization、GeneSpring GX 12.1），却没有写每组上机几只小鼠、RNA 是否等量混合（pool）、有无技术重复。而差异基因的判据是 "fold change ... >2.0 and p-value <0.05"，未做 FDR 或多重比较校正。在约数万个探针的平台上，以未校正的 p < 0.05 取差异，假阳性数量会与真信号同量级。作者后来在 GO/KEGG 分析里用了 FDR（Fisher 精确检验 + FDR 校正），却在最关键的差异基因筛选这一步不用，标准前后不一致：筛基因时宽松、做富集时严格，结论的可信度取决于前者。

### 方差分析之后接 LSD，等于没做多重比较

Statistical analysis 全文只有一句："One-way ANOVA followed by Tukey's test and LSD for multiple comparisons were used ... SPSS version 24.0"，"p-value < 0.05 was considered significant"。Tukey 与 LSD 是两种性质相反的做法：前者控制族错误率，后者是未校正的两两 t 检验。两者并列写在一起，读者无法知道每个图用的是哪一种。以 Fig. 1b 的血管舒张曲线为例，ACh 自 0.003 至 10 μmol/L 作累积给药，每个浓度点都做一次三组比较，若用 LSD，逐点累积的族错误率迅速上升。Fig. 4a–d 的 20 个 qPCR 基因同理。文中没有说明是否对浓度点或基因数作任何校正，也没有给出精确 P 值（图注一律为 \*p < 0.05 至 \*\*\*\*p < 0.0001）。

### 每组 4–5 只，且不同终点的 n 不同

Fig. 1 图注写 "n = 5 for SBP; n = 4 for EDRs; n = 4 for SNP-induced relaxations"，Fig. 4 写 n = 5。同一批动物在不同终点上例数不同，说明部分血管环在实验中失败或被剔除，但正文没有交代剔除标准与剔除数量。以 n = 4 做三组单因素方差分析，检出力很低；若真实效应是中等（如舒张改善 15%），n = 4 的检出概率不足一半。作者没有做样本量估算，也没有报告血管环的存活率。考虑到 ~1.8 mm 的主动脉环、3 mN 预张力、90 分钟平衡这套流程本身损耗不小，"n = 4"很可能只是"能用的环数"，而非设计时的目标例数。

### 组织是整段主动脉，细胞来源混杂

芯片与 qPCR 用的都是整段主动脉总 RNA。主动脉壁含内皮、平滑肌、成纤维细胞、外膜脂肪与浸润白细胞，Ang Ⅱ 灌注 2 周又伴随明显的血管周围炎症细胞浸润。因此"578 个 lncRNA 上调"这类计数无法归因于某一细胞类型；后续用"在原代内皮细胞中表达更高"（S7 Fig）来推断内皮相关性，是另一批实验，不能反过来给芯片结果定位。方法节未说明是否做过激光显微切割或在体细胞分选，也没有报告内皮剥离后的对照。

### 相关性网络的门槛形同虚设

Methods 写："LncRNAs and mRNAs with Pearson correlation coefficients not less than 0.9, p-value ≤ 0.05, and FDR ≤ 1 were selected to draw the network"。FDR ≤ 1 对任何结果都成立（FDR 上限就是 1），这一条不构成筛选。真正起作用的只有 r ≥ 0.9 与未校正 p ≤ 0.05。在每组样本量很小的表达矩阵里，r ≥ 0.9 极易由单个高杠杆样本驱动，且 14 个 lncRNA 与上千个 mRNA 两两计算会产生海量假边——文中报告网络含 720 条 lncRNA–mRNA 关系，却没有置换检验、没有偏相关、也没有报告计算时用了多少样本。用这样的网络去支撑"某 lncRNA 调控某 mRNA"，在方法上站不住。

DeepSeek
