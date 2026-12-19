# 多组学与单细胞分析鉴定动脉粥样硬化中的焦亡相关基因与亚型（*Scientific Reports*，2025）
证据基础：全文（*Scientific Reports*，2025；DOI: 10.1038/s41598-025-04398-2，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 一篇以「诊断」为核心主张的论文，全文没有出现一个 AUC 数值

「Diagnostic evaluation of key PRGs in AS」一节的表述是：「Receiver operating characteristic (ROC) curve analysis showed that all five genes achieved high Area Under the Curve (AUC) values, indicating their robust diagnostic capability」；外部队列一节是「ROC curve analysis in this external dataset confirmed that these genes also exhibited high AUC values」。图注同样含糊：「(A) ROC curve analysis showing the diagnostic performance of key PRGs」「(C) ROC curve analysis of the diagnostic performance of key PRGs in the GSE120521 dataset」。

「high」是形容词，不是数据。诊断准确性报告的最低要求是逐基因给出 AUC 数值、95 % 置信区间、所选 cutoff、以及在该 cutoff 下的敏感度与特异度。这四项一项都没有。读者无法判断「high」是 0.75 还是 0.98，也无法判断 cutoff 是预先设定的还是从 ROC 曲线上挑的最优点（后者会系统性高估性能）。当同一篇论文把 AUC 作为核心卖点却连数值都不提供时，审稿与读者都失去了核对的入口——而这类信息的缺失，恰恰是此类「生信加验证」论文最常见的报告缺陷。

### 方法节列出的抗体只有一支，而结果图里有四种蛋白

「Western blot analysis」一节写：「The membranes were blocked with 5% skim milk for 1 h and incubated overnight at 4℃ with the following primary antibodies: Rabbit Anti-Mouse/Human Trem2 (Cusabio, China).」这里只有一个抗体名称，且没有稀释比。

但 Fig. 6I–K 声称检测了四种蛋白：「Western blot analysis showing protein expression of cleaved Caspase-1 p20, GSDMD-N, NLRP3 and IL-1β in THP-1 cells under different treatments」。这四种蛋白的抗体（货号、厂家、稀释比、分子量）在方法节完全缺席，读者无法判断条带是否在正确位置、抗体是否经过验证、以及 GSDMD-N 与全长 GSDMD 是如何区分的（这是焦亡实验中最容易出错的一步，因为两者分子量接近且常需不同抗体）。

免疫荧光的问题更彻底：「After blocking, primary antibodies were applied according to the manufacturer's instructions」——连抗体名字都没写。Fig. 6O 的图注提到「Trem2 (green) expression, CD68 (red) as a macrophage marker」，但这两个抗体在方法节无处可查，也没有同型对照、没有通道补偿说明。对于一篇把「Trem2 与 CD68 共定位」作为支持性证据的论文，这一条属于不可复核的断言。

### 「多组学」与实际做的事不是一回事，摘要的措辞抬高了研究类型

摘要第一句是「A multi-omics framework integrating transcriptomics, single-cell RNA sequencing, and machine learning to identify and prioritize pyroptosis-related genes (PRGs) in AS」。方法节的实际情况是：三套数据全部来自 GEO 公共数据库（GSE100927、GSE120521、GSE159677），没有任何一组新的转录组或单细胞数据由本研究产生；所谓「多组学」是「多个公开数据集」的二次分析，而不是同一批样本上的多层面测量。

这不是措辞洁癖。「multi-omics」在读者心中意味着对同一队列同时测定转录组、蛋白组、代谢组等层面并做整合，而本文是三个互不重叠的公开队列分别分析后在结论处拼接：GSE100927 做差异与诊断，GSE120521 做斑块分区，GSE159677 做细胞类型定位。三个队列的样本、平台、临床背景都不同，从未做过跨队列整合（没有共同基因的交集分析、没有元分析、没有一致性检验）。把它们称为一个「framework」是可以的，称为「multi-omics」则误导。同样，摘要「Experimental validation was conducted using in vitro and in vivo models」也应写明验证只覆盖 TREM2 一个基因。

### 软件名被写错，术语在正文内不统一

方法节「Subtype classification」写的是「Agreement clustering was performed using the 'ConsensusClusterPlus' package」——包名是 ConsensusClusterPlus，方法名应当是 consensus clustering（一致性聚类），「agreement clustering」不是这个方法的名称。同一节「Single-cell transcriptomic analysis and copy number variation profiling」里写「were analyzed utilizing the 'Seurat' R plan」，plan 应为 package；而且这一节的小标题提到「copy number variation profiling」，正文与结果却从未出现任何拷贝数变异分析，标题与内容不对应。

类似的小标题问题还有「Accuracy of diagnosis」——这一节实际只写了「Key PRGs were selected through an extensive machine learning analysis using 96 models in R to assess their diagnostic accuracy」，既没有说明 96 个模型是什么，也没有「diagnosis」的任何操作化定义。统计节的大写规范也不统一：「A p-value of < 0.05」，而结果与图注里用的是「P < 0.001」与「(P < 0.05)」，同一篇文稿里 p 与 P 混用。

### 补充材料承担了核心数字，但正文没有给出对应索引

正文对 Supplementary 的依赖包括：Supplementary Fig. 1（cytoHubba 四种算法的排名）、Supplementary Fig. 2（96 个模型的预测能力）、Supplementary Fig. 3（23 个模型的平均排名）、Supplementary Fig. 4（聚类与 CDF）、Supplementary Fig. 5（单细胞五个基因的分组表达）。这些恰恰是筛选流程与亚型定义的证据本体。

问题在于正文只以括注形式提及，既没有说明每张图展示的是什么指标，也没有给出任何数值。以 Supplementary Fig. 2 为例，正文的表述是「which demonstrated good predictive ability (Supplementary Fig. 2)」——「good」对应的到底是 AUC、准确率还是 RMSE，读者必须打开附件才能知道；而附件若是图片而非表格，数值仍然不可得。方法学上更严重的是，96 个模型的算法清单、超参数网格、重采样折数、随机种子，在正文与可见补充信息里都没有列出，这使得整个机器学习环节既不能复现也不能被审计。

### 声称遵守 ARRIVE，但动物实验的关键报告项基本缺席

「Animals」一节的最后一句是「The manuscript adheres to the ARRIVE guidelines for reporting of animal research」。按 ARRIVE 的必报项对照，本文缺的是：每组动物数（只在 Fig. 6 图注里出现 n = 5 与 n = 3）、随机化方法、是否盲法评估、样本量估算依据、排除标准（有无动物死亡或剔除）、人道终点、以及饲料配方与摄入量记录。

这些不是形式要求。本文的核心体内结论是「Apoe−/− 高脂饲料小鼠主动脉 Trem2 升高」，而蛋白定量那一组只有 n = 3。三只动物做 Western blot 并给出 P < 0.05，若没有随机化与盲法，组间差异很容易来自取材部位、灌流是否充分、曝光时间等操作因素。作者既已声明遵守 ARRIVE，就应当把这几项补齐，否则这句声明本身构成一种不当的合规暗示。

### 数据可得性声明与「可复现」的实际要求不匹配

「Data availability」全文只有一句：「All data supporting the findings of this study are available within the paper and its Supplementary Information.」对于一篇以公共数据二次分析为主的论文，这句话在技术上成立（原始数据在 GEO，人人可下载），但在实践上回避了真正需要共享的东西：预处理后的表达矩阵、样本分组表、五个基因的筛选脚本、96 个模型与 ConsensusClusterPlus 的参数、单细胞质控阈值与聚类分辨率、以及绘图代码。

没有这些，第三方即便下载了同样的 GEO 数据，也无法重建 554 个差异基因、36 个交集、9 个 hub 基因、5 个核心基因这条链。文中也没有给出 R 版本与任何 R 包版本，而 limma、clusterProfiler、Seurat、ConsensusClusterPlus 的默认行为在不同版本间差异不小（例如 Seurat v4 与 v5 的默认归一化与整合流程不同），足以改变聚类结果。

### 无法核实（需补充材料）

五个核心基因的 AUC 数值、95 % 置信区间、cutoff、敏感度与特异度；GSDMD-N、Caspase-1 p20、NLRP3、IL-1β 四种抗体的货号与稀释比；免疫荧光所用 Trem2 与 CD68 抗体及同型对照；96 个机器学习模型的算法清单、超参数、重采样方案与随机种子；「23 of these models」的含义；Supplementary Fig. 2 的具体指标与数值；ConsensusClusterPlus 的 k 值选择统计量与聚类稳定性；单细胞质控阈值、聚类分辨率与细胞类型注释标记；R 与各 R 包的版本；每组动物数与随机化、盲法、排除标准；GSE100927、GSE120521、GSE159677 的临床变量表。以上信息在正文与可见补充材料中均未给出，本批判无法核实。

## 版本与同行评审状态

本文所据为 *Scientific Reports* 2025 年发表版本（DOI: 10.1038/s41598-025-04398-2），文本内可见 Author contributions、Data availability、Competing interests 与 Publisher's note，但未见收稿、接收或修回日期，也没有评审模式说明；*Scientific Reports* 实行匿名评审，正文不公开审稿意见，故无法判断上述方法学问题在评审阶段是否被提出。全文未提及预印本、勘误或版本更新。文本中保留了「R plan」「Agreement clustering」「copy number variation profiling」这类与内容不符的表述，说明这份 HTML 未经过出版方深度校对，纸本是否一致无法核实。因此本批判的结论仅针对这一份文本。
DeepSeek
