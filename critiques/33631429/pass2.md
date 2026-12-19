# DEBKS：检测差异表达环状 RNA 的工具（Genomics, Proteomics & Bioinformatics，2022）
证据基础：全文（Genomics, Proteomics & Bioinformatics，2022；DOI: 10.1016/j.gpb.2021.01.003）

## 摘要的两句宣称作两件事

摘要写 "DEBKS is efficient and accurate in detecting circRNAs with differential BS events"。"accurate" 由三处支撑：模拟数据的 TPR/AUROC、IDC 数据中与既往文献方向一致、以及 5 个 circRNA 的 qPCR。这三处都不是对"准确"的独立测量——模拟的真值来自作者自己的生成模型，方向一致只说明大体趋势不反，qPCR 覆盖率不足一成。真正被证明的是"在作者设定的比值框架内，DEBKS 优于 CircTest 与 FET"，这与摘要读起来的意思有距离。

## 环状 RNA 长度在真实数据里是估计值

DEBKS 相对同类方法的关键改进是对小 circRNA 做有效长度校正（Il 与 Ic）。这个改进在模拟中成立，因为模拟数据里每个 circRNA 的长度是已知的。真实数据中长度必须由 CIRI-full 或 CircAST 预测，而作者自己在 Results 里报告：用 CIRI-full 计算亚型 CJC 时，"DEBKS possessed low accuracy for detecting DECs at the isoform level"，原因是 CJC 定量不准。这就把整条论证推向一个尴尬处：长度校正的收益依赖准确的长度，而准确的长度在真实数据里恰不可得。作者没有测"长度估计误差对 ψ 与检出率的影响"这一敏感性分析。

## 宿主基因影响的结论与自己的数字相反

Discussion 用两个相关系数支持"受宿主基因影响更小"：circRNA 表达 log2FC 与宿主 log2FC 的 r = 0.53（P < 2.2×10^-16），而 circRNA Δψ 与宿主 log2FC 的 r = 0.06（P = 4.7×10^-4）。第二个相关虽然弱，但 P 值远小于 0.05，意味着在 3080 个 circRNA 中"Δψ 与宿主表达变化无关"这一零假设被拒绝。作者把它读作"影响小"，而统计上它是"有影响，只是弱"。这个区别关系到 DEBKS 能否声称"独立于宿主转录"，答案应是"部分独立"，不是"不受影响"。

## 工具定位与适用边界的表述

摘要说适用于 "two rRNA-depleted RNA sequencing (RNA-seq) sample groups"，Discussion 进一步限定为需要有线性转录本、排除无线性对应物的基因间 circRNA（估为总量 10% 以下）。这些限定写在讨论里而不是摘要，读者按摘要选用工具时可能踩到边界。同理，"streamline the discovery" 这一措辞暗示端到端流程，但 CJC 仍需用户先用 CIRI2、CIRCexplorer2 等工具生成，DEBKS 只做整合与检验。

## 与 DESeq2 的比较不是在比同一件事

作者用 DESeq2 在 CJC 上做差异分析，得到 ADAR 与 MCAO 数据零检出、IDC 数据 34 个（与 DEBKS 重叠 47%），并计算"DEC 的宿主基因是 DEG 的比值比"（DESeq2 为 7.33，DEBKS 配对模型为 1.08）。这一组分析设计得不错，说明的是"计数法受宿主表达牵连"，而不是"DEBKS 更准"。两类方法回答的问题不同：一个问"circRNA 分子数是否变化"，一个问"环化比例是否变化"。把前者判为劣，需要在同一生物学问题上比较，而文中没有这样的共同终点。

## 缺哪一组数据结论才完整

要支撑"可用于真实数据的差异环化检测"，至少需要：一个带正交验证（如 RNase R 处理 + qPCR 全候选验证）的中等规模数据集；深度降采样曲线；以及一个独立队列复现 IDC 中 377 个事件的一部分。三者都缺时，文章的结论应停在"在模拟与三个数据集上表现良好"。

DeepSeek
