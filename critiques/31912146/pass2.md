# 整合网络分析鉴定 m6A 的细胞特异性反式调控因子（*Nucleic Acids Research*，2020）
证据基础：全文（*Nucleic Acids Research*，2020；DOI: 10.1093/nar/gkz1206，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### "合理的验证率"是从 3 个里挑出的 2 个，而这 3 个是按预测强弱挑的

摘要写"we knocked down three regulators respectively and found two of them (TRA2A and CAPRIN1)"，讨论据此称 32 个调控因子具有"reasonable experimental validation rate"。这句评价的分母不是 32，而是 3——抽样率 9.4%。更严重的是抽样方式：`## Experimental validations of selected m6A regulators` 一节说明这三个是"which were highly expressed and with corresponding module highly methylated in HepG2 cells"，即按预测信号的强弱与实验便利（HepG2 有 eCLIP 数据）挑选的，属于对最强预测的验证。用最强预测的命中率去概括全部 32 个，方向必然是乐观的；若 32 个中有相当部分处于阈值边缘（FDR 0.2 的门槛下预期 20% 为假阳性），真实精确率只会低于 2/3。MOV10 的失败被处理为"a false positive discovery"，这是诚实的，但它同时说明框架给出的名单里确实混有假阳性，而作者没有据此重新估计名单整体的错误率。

### 模块与调控因子的相关，用的是同一批 25 个细胞系

整条推理是：先由 25 个细胞系的 m6A ratio 建共甲基化网络，得到 41 个模块；再在同一批 25 个细胞系上计算 1442 个 RBP 的表达与模块特征基因的相关；最后把相关显著且 CLIP/motif 富集者称为调控因子。前两步共用同一组观测，因此"相关"这一环没有独立数据支撑，只有第三步的 CLIP/motif 共定位提供了外部信息，而它本身也是数据库注释而非新实验。真正独立于建模数据的证据只有敲低实验，涉及的调控因子是 3 个。换言之，32 个名单里 29 个的证据完全由建网时所用的同一批数据循环构成。这在方法学上不是致命的（共甲基化本身是假设，不是结论），但摘要把它表述为"successfully identified 32 high-confidence m6A regulators"，读者会以为这 32 个各自都有独立验证。

### 共定位这一关只放过了 22%，而这正是"普遍"一词的实测上限

`## Systematic identification of m6A regulators` 一节给出了最关键的两个百分比：显著相关的 RBP–模块配对中，"22% of the significantly correlated pairs … showed significant enrichment of CLIP-seq peaks in the same m6A modules"，而最不显著的 1000 对中只有 4%（P=5.8×10⁻⁸）。这个对照做得对，结论也应当据此收紧：约 78% 的表达相关性无法被结合证据解释，它们更可能反映谱系共变（某个 RBP 与某个模块都是同一组织来源细胞的标志物），而不是直接调控。文章用这个 22% 来论证"共定位显著富集"是对的，但摘要与讨论仍写"pervasive trans-acting regulation of m6A"——"普遍"这一判断的实测基础，恰恰是那 22%，而不是 588。把 588 当作普遍性的证据、把 32 当作可靠名单，是两个不同层级的结论被并置在同一个句子里。

### 敲低实验里的阴性与阳性结论，证据强度并不对等

MOV10 被判定"不是真正的 m6A 调控因子"，依据是"we did not find the depletion of MOV10 changed the m6A ratios"以及未检出与 writers/erasers 的相互作用。这是一个阴性结果，而阴性结果要成立，必须先证明干预有效：文中没有给出 MOV10 的敲低效率（mRNA 或蛋白水平），也没有给出该实验的检验效能。若敲低不充分，同样的数据既兼容"MOV10 不是调控因子"，也兼容"实验失败"。反方向的 CAPRIN1 结论也有类似问题但方向相反：作者自己注明"the CAPRIN1 CLIP-seq data were obtained from a different cell line"，即用于定义"结合位点"的数据并非来自做敲低的 HepG2，跨细胞系的结合图谱会把一部分真实靶点错分为非靶点，从而同时稀释效应并引入分组错误。

### 癌症模块的三组数字都没有校正，也没有协变量

`## Analyses of the cancer module` 一节的做法是：把模块内所有基因的表达取对数后求均值，作为"基因表达指数"，然后做三件事——在 14 种 TCGA 肿瘤中比较肿瘤与正常组织（13 种显著升高）、在 14 种肿瘤中做 Cox 回归看总生存与无病生存、在乳腺癌与低级别胶质瘤中看与突变谱的相关。三件事都没有提到多重比较校正，也没有提到任何协变量（年龄、分期、性别、肿瘤纯度）。最后一项尤其需要纯度校正：一个模块的表达均值在肿瘤样本中升高，完全可能因为该模块基因在基质或免疫细胞中表达更高，而不同肿瘤的纯度差异很大；同理，与 TP53、PIK3CA、PTEN、RB1 突变"正相关"也可能只是纯度或亚型的代理。Figure 4C 报告了 14 种肿瘤的 HR，正文点名 6 种显著（CESC、KIRC、KIRP、LGG、SARC、LUAD），但 14 次检验里出现 6 次名义显著并不意外，缺少校正时无法判断这是真实信号还是多重检验的产物。

### m6A ratio 是富集比，不是化学计量，跨样本比较尤其脆弱

全文的核心量是"RPKM (IP) divided by RPKM (input)"。这个比值同时受甲基化比例、抗体效率、IP 回收率与转录本丰度影响；作者用分位数归一化处理了全局差异，这能消除整体抗体效率的不同，却不能消除位点特异的差异（例如某个峰在不同细胞里位于不同转录本亚型上）。文章对此有部分自觉（要求 input RPKM>5、去掉半数以上样本为 NA 的峰），但仍把比值的下降直接称为"promoted the installation of m6A"、"down-regulated upon depletion"。在没有绝对定量（如 m6A/A 比值或 spike-in）的情况下，这些动词超出了数据；可以说"IP/input 富集比下降"，不宜说"甲基化修饰减少"。这一差别在敲低实验里同样存在：shRNA 改变转录本丰度与结构，本身就会改变 IP/input 比。

### 结论边界

可以支撑的说法：跨 25 个细胞系的 m6A-seq 数据中，远离终止密码子的峰变异更大；这些峰可聚成共甲基化模块；1442 个 RBP 中有 588 个的表达与至少一个模块的特征基因相关（FDR 0.2）；其中 32 个同时具备 CLIP 或 motif 共定位证据；TRA2A 与 CAPRIN1 的敲低会降低与其结合位点重合的峰的 IP/input 比，且二者与 METTL3（CAPRIN1 还与 METTL14）存在抗 RNase 的相互作用。不能支撑的说法："32 个高置信度调控因子"的精确率、"普遍存在的反式调控"、"MOV10 不是调控因子"、以及癌症模块与预后或突变谱之间的任何因果或临床关联。

### 无法核实（需补充材料）

三个 shRNA 的敲低效率；MOV10 实验的检验效能；每组 Wilcoxon 比较的峰数与基因数；TCGA 分析是否做过多重校正与纯度校正；正常组织样本量在 14 种肿瘤中的分布；CAPRIN1 在 HepG2 中的结合位点是否另行测定。正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
