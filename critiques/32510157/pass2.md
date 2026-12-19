# Hippo-YAP 信号经调控超级增强子形成控制小鼠胚胎干细胞的谱系分化（*Nucleic Acids Research*，2020）
证据基础：全文（*Nucleic Acids Research*，2020；DOI: 10.1093/nar/gkaa482，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 摘要说"导致这些基因上调"，结果说 ES 期多数没有变化

摘要把整条链条写成因果："Mst depletion results in novel SE formation and enhanced liquid-liquid phase-separated Med1 condensates on lineage associated genes, leading to the upregulation of these genes and the distortion of ESC differentiation"。但在 `## YAP directs the formation of new super-enhancers in Mst KO ESCs` 一节里，作者自己的观察是："Intriguingly, for majority of YAP bound SE regulated genes in mouse ESCs, Mst1 and Mst2 depletion did not obviously increase the gene expression at ES stage. However, global upregulation of these genes appeared in day 4 Mst KO EBs"。两句话描述的是同一批基因，结论的方向却不同：在 ES 期没有上调，到第 4 天类胚体才出现上调。摘要省略了这个时间差，于是"新 SE 形成→基因上调→分化偏移"变成一个同步发生的机制，而实验显示的是"先建 SE、后在上调"，中间隔了一次分化过程。这个差别不是措辞问题：如果上调只发生在分化之后，那么 YAP 的作用更接近"priming"（作者在讨论里也用了这个词），而不是摘要所说的直接激活。

### 相分离只有"斑点更大更多"，1,6-己二醇实验只出现在引言里

`## YAP promotes Med1 condensates in Mst KO ESCs through phase separation` 一节的实测端点是 Med1 免疫荧光的 3D-SIM 图像：Mst KO 的 Med1 斑点更大更多，YAP 敲低后减少，YAP 与 Med1 斑点共定位。这些观察与相分离相容，但不能证明相分离：核内大斑点同样可以由转录工厂聚集、抗体聚集或染色质压缩造成。判定液-液相分离通常需要三类证据——对 1,6-己二醇的敏感性、荧光漂白恢复（FRAP）的快速动力学、以及纯化组分在体外形成液滴。引言已经把第一类写得很清楚："1,6-hexanediol, which disrupts the hydrophobic interactions, can lead to collapse of this phase separated structure"，然而正文与图注里没有任何一处做过 1,6-己二醇处理，也没有 FRAP。作者在结果里用的动词是保守的（"may stimulate the change of the 3D SE structure"），但小标题与摘要直接写"through phase separation"，超出了数据。

### YAP 的结合增强与基因上调都是同一上游事件的下游，无法互相解释

全文的因果骨架是：Mst1/2 缺失→YAP 核内蓄积→YAP 在 SE 上结合增强→H3K27ac 与 OSN 协同增加→靶基因表达改变。问题是中间三个环节都只是同一批样本上测到的相关变化：YAP ChIP 信号升高的位点，其 H3K27ac、Nanog、Oct4、Sox2 信号也升高（Figure 3F 的散点），而这些升高又都发生在 Mst KO 这一个扰动之下。Mst1/2 缺失会同时改变 Lats1/2 磷酸化、其它底物的磷酸化以及整体转录状态，因此"YAP 升高与 H3K27ac 升高同步"完全可以由第三个因素（例如整体转录活性或染色质开放性）驱动。真正能切开这一环的是 YAP 缺失实验：作者做了 Mst/YAP 双敲，并显示 YAP 结合 SE 上的 H3K27ac 大幅下降、SE 总数下降（Supplementary Figure S8E、S8F），这是全文最强的一步。但它仍不能区分"YAP 直接维持 SE"与"YAP 缺失导致细胞状态改变、SE 随之重塑"，因为双敲细胞是多克隆筛选后的稳定系，经历了长期适应。全文没有做急性降解（auxin 或 dTAG）来观察 SE 信号在数小时内的变化。

### 通路的上游读数从未测量

文章标题与全篇都把机制归给"Hippo-YAP signaling"，但没有任何一处报告 YAP 的磷酸化状态（p-S127 或 p-S397）、Lats1/2 的磷酸化、或 YAP 的核质分离定量。支持"YAP 核内蓄积"的证据是间接的：Mst KO 后 YAP 结合位点增多、YAP 靶基因上升，以及一句"This is in agreement with the increased nuclear accumulation of YAP in Mst KO ESCs"。没有核质分级 Western、没有免疫荧光核质比定量、也没有 p-YAP/YAP 比值。这使"核内 YAP 超激活"这一中间环节停留在推断层面：同样可以设想 Mst 缺失通过其它通路改变了染色质状态，使总量不变的 YAP 更容易结合。

### Nono–Tbx3–Eomes 这条轴依赖间接证据

这条轴是全文给出的最完整的机制解释：YAP 促进 Nono 的新 SE，Nono 结合 Tbx3 启动子并抑制 Tbx3，Tbx3 激活 Eomes，故 Mst KO 中 Eomes 下降。证据链是：ChIP-seq 显示 Nono 而非 YAP 结合 Tbx3 近端启动子（Supplementary Figure S7A）；Mst KO 中 Nono 升、Tbx3 与 Eomes 降（Figure 4I）；Mst/YAP 双敲中 Nono 降、Tbx3 与 Eomes 升；Nono 敲低使 Tbx3 与 Eomes 升而不影响 YAP。四步都是表达层面的方向一致性，全部以 qPCR 为主，没有 Nono 的互补回补实验（在 Nono 敲低细胞中重新表达 Nono 是否能恢复对 Tbx3 的抑制）。此外 Nono 是一个参与多种核内过程的蛋白，把它作为"YAP→分化"的专一中介，需要排除它对全局转录的影响。

### 结论边界

可以支撑的说法：Mst1/2 缺失的小鼠 ESCs 在类胚体分化中偏向神经外胚层、中内胚层基因下调；Mst KO 中 YAP 结合位点显著增多，且这些位点富集 H3K27ac 与 Nanog/Oct4/Sox2；YAP 缺失降低 YAP 结合 SE 上的 H3K27ac 并减少 SE 总数；Mst KO 中 Med1 斑点增大增多且可被 YAP 敲低逆转。不能支撑的说法：YAP"通过相分离"形成 SE；新生 SE"导致"这些基因在 ES 期上调；Hippo 通路（而非 Mst 的其它底物）是这一表型的通路；以及"novel mechanism"这一优先权式表述。

### 无法核实（需补充材料）

YAP 的磷酸化与核质分布定量；1,6-己二醇敏感性与 FRAP 数据；急性 YAP 降解实验；Nono 的回补实验；双敲克隆的克隆号与筛选过程（文中只说"generated five lines by picking single colonies"）；各 qPCR 的生物学重复是否独立于 ChIP-seq 样本。正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
