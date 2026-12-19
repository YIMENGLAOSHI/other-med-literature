# PID 35078991 · 研究方法与统计

## sgRNA 设计受限导致大部分 m6A 位点只有单个覆盖

本文的方法学基石是一个 7999 sgRNA 覆盖 6048 m6A 位点的文库。然而 Methods 中报告了一个关键数字："74.2% of these m6A sites are targeted by single sgRNAs"。这意味着**约 3/4 的位点只有一个 sgRNA 代表**。这个限制来自 ABE 的固有约束——ABEs 要求靶位点位于编辑窗口内（通常 T/A 在 4–8 位，PAM 在 NGG 且位于编辑窗口 3′ 端），而 m6A 的位置（基因组上的 A）决定了 sgRNA 的可设计空间。

单 sgRNA 覆盖带来三个方法学问题：
（1）**无法通过独立 sgRNA 重复验证富集信号**。在传统 CRISPR-Cas9 筛选中，同一个基因设计多个 sgRNA 是判断"富集信号是否靶向特异"的核心手段——如果 5 个独立 sgRNA 都富集，假阳性概率远低于只有 1 个 sgRNA 富集。本文 74.2% 的位点只有单 sgRNA，意味着这些位点的富集/去富集信号无法通过"同基因独立 sgRNA 一致性"来过滤假阳性；
（2）**无法区分"编辑效率不足"和"真阴性"**。文中在 A549 BE3 验证实验中展示了 sgMYC-4 编辑效率极低所以没有富集，说明编辑效率是筛选灵敏度的关键瓶颈。但在 hESC 的 ABE 筛选中，那些"没有富集信号"的 m6A 位点，到底是因为"这个位点确实不重要"还是因为"设计的那个 sgRNA 恰好编辑效率太低"——**无法区分**。如果大多数真阴性位点其实是"编辑失败"，那么报告的 215 个显著位点（78 + 137）可能严重低估了真实的功能位点数量；
（3）**无法排除脱靶效应的影响**。单个 sgRNA 的脱靶是随机的，如果某个位点的富集信号其实来自 sgRNA 的脱靶效应而非真正的 m6A 位点编辑，在只有 1 个 sgRNA 的情况下没有任何独立验证方法。

## MAGeCK 统计分析的参数选择与阈值

本文使用 MAGeCK 的 `test` 命令来计算 CXCR4− vs. CXCR4+ 的差异富集，设定的显著性阈值是：（a）三个 replicate 的平均 MAGeCK normalized read counts > 200（作为低丰度 sgRNA 的过滤条件）；（b）p < 0.05 和 |LFC| > 0.58（fold change > 1.5）；高置信度的阈值更严格：|LFC| > 1 和 p < 0.05。

这里有几个问题：
（1）**三个 biological replicate 是否足够**？MAGeCK 要求至少 2 个 replicate 但推荐更多。本文只有 3 个 replicate，对于差异极小的 sgRNA，统计功效有限；
（2）**p 值的多重比较校正**。MAGeCK 内部会做多重比较校正（Benjamini-Hochberg），但文中报告的"p < 0.05"是校正前还是校正后？Methods 中没有明确说明；
（3）**非靶向 sgRNA 的假阳性率**。文中报告"1.9% 和 1.7% 的 non-targeting sgRNAs 在 CXCR4− 和 CXCR4+ 中显著富集"，这表明 FDR 约 1.7–1.9%。但这个假阳性率是在宽松阈值下（|LFC| > 0.58）得到的，高置信度阈值（|LFC| > 1）下是 0%。这是好的，但"宽松阈值下的 1.9% FDR"意味着那 78 + 137 = 215 个显著位点中，大约 4 个可能是假阳性——如果真阳性率是 98%，这个数目可以接受，但前提是 MAGeCK 的内部校正是可靠的。

## 编辑效率预测的外部验证缺失

文中报告使用 BE-Hive 机器学习算法"预测"了 sgRNA 的编辑效率。但 BE-Hive 是基于 CBE（C->T）数据训练的，**它对 ABE（A->G）的预测准确度未经独立验证**。更关键的是，文中在 A549 细胞中直接 Sanger 测序验证了 sgMYC 系列和 sgTP53 的编辑效率，但在 hESC 中**没有对筛选的 215 个显著 sgRNA 做任何编辑效率的验证**。这意味着：

（a）那 78/137 个富集 sgRNA 的富集信号，是否真的是因为它们编辑了预期的 m6A 位点？还是因为它们恰好编辑了某个脱靶位点、或只是 sgRNA 本身有增殖效应？
（b）31 个（12 + 19）高置信度位点中，文中只做了 3 个（SOX2、SDHAF1、ADM）的验证——其余 28 个的编辑效率如何？

## 筛选中"missense 突变"的过滤逻辑有漏洞

文中承认"32% 的 m6A 位点可能被 ABE 诱导为 missense mutations"，并报告"significant sgRNAs predicted to induce missense mutations had a trend of enrichment"。为了解决这个问题，他们在下游分析中**直接过滤掉了所有预测为 missense 的 sgRNAs**。

但这个过滤逻辑有两个漏洞：
（1）**过滤预测为 missense 的不等于过滤掉了所有"通过非 m6A 机制起作用的 sgRNAs"**。ABE 还可以在编辑窗口内编辑非 m6A 位点的 A，如果那个 A 位于外显子内且编辑会改变编码蛋白，即使它不在 m6A 位点上，也可能导致表型变化。文中只考虑了"m6A 位点被编辑 → 变成 missense"这一种情况，没有考虑"编辑窗口内其他 A 被编辑 → 变成 missense"的情况；
（2）**对于那些保留下来的、预测不产生 missense 的 sgRNAs**——它们是否仍然可能通过改变 m6A 以外的机制起作用？比如改变 splicing acceptor/donor site、改变 RNA 二级结构、或影响 nearby cis-element——这些都不在 VEP 的 default 输出中。

## 无法核实清单

- MAGeCK 报告的 p 值是校正前还是校正后；
- 215 个显著 sgRNA 中有多少被 BE-Hive 预测为低编辑效率；
- BE-Hive 对 ABE sgRNA 的预测准确度是否在 hESC 中被独立验证；
- 215 个显著 sgRNA 的脱靶预测（如 CRISPR-Cas9 Off-Target Prediction）结果；
- 筛选使用的 sgRNA 文库的 MOI（感染 multiplicity）和每个 sgRNA 平均覆盖的细胞数。

DeepSeek
