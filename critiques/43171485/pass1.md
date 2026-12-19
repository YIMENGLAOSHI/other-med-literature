# HADHA 乳酸化开关使其由组蛋白去乙酰化酶转为 FAO 激活因子，从而阻止心脏再生（*Science Advances*，2026）
证据基础：全文（*Science Advances*，2026；DOI: 10.1126/sciadv.ady7392，PMC 正文 HTML）

## 第一遍：研究方法与统计

### H4K5R 小鼠所编辑的基因没有交代，而组蛋白 H4 是由多个基因编码的

全文最关键的遗传工具之一是 "H4K5R" 点突变小鼠，Fig. 7L 用它的心脏做 ATAC-seq，Fig. 8 用它在生理状态、心尖切除（AR）与心肌梗死（MI）三种模型里做功能验证，结论落在 "H4K5 去乙酰化重启心肌细胞增殖"。

Methods 的 "Mice" 一节对此只有一句："We constructed the histone H4K5R, HADHA K415T, and HADHA K415R site–directed mutant mice lines supported by the Institute of Guangdong Engineering and Technology Research Center…"。全文没有出现任何具体的 H4 基因名（如 Hist1h4a、H4c1 一类的规范命名），也没有说明编辑了几个拷贝、如何确认同源重组、以及杂合/纯合状态下的编辑效率。

这一点在方法学上不是细节。哺乳动物的组蛋白 H4 由十余个基因编码，其蛋白序列几乎完全相同，而基因组里这些基因分散在不同染色体上。要在心肌细胞中实现"全局的 H4K5 不可乙酰化"，需要同时编辑所有（或至少占主导的）H4 基因拷贝；只编辑一个拷贝，则其余拷贝仍可被乙酰化，ATAC-seq 与 western 上看到的"H4K5ac 下降"就无法归因于这个突变。作者在 Fig. 7C、7E 给出了 H4K5ac 的 western 定量，但同一图注没有说明抗体识别的是全部 H4 还是某个特定基因产物，也没有给出编辑效率。

### 乳酸泵的给药时长在方法与结果里不一致

Methods 写 "Eight-week-old adult mice were implanted ALZET Osmotic Pumps with lactate (0.5 g/kg) for 30 days and intraperitoneally injected with AZD3965 (100 mg/kg per day) and BAY 8002 (80 mg/kg per day)"。

Results 写 "Eight-week-old mice that underwent LAD artery ligation were subcutaneously implanted with an osmotic pump to deliver lactate for 8 weeks"，随后又说 "Eight weeks after MI, lactate content was increased both in serum and heart tissues after lactate-pump delivery"。

30 天与 8 周（56 天）是不同的暴露时长，而这一组实验的全部结论——"增加心肌乳酸加重心功能障碍"以及"无显著差异"的阴性判断——都取决于暴露是否覆盖了观察窗。若泵在 30 天时就已空，后 26 天实际没有额外乳酸负荷，那么"长期高乳酸不改善也不恶化心功能"这一结论的时间基础就不成立。ALZET 泵的型号（决定容积与释放速率）在正文中也没有给出。

同一段还有一处值得核对：Results 说这组实验"观察到收缩与舒张功能、梗死面积、生存率均无显著差异"，并将其归因为 "the low proliferative capacity of ACM at baseline"。这是一个事后解释，而支持它的 ACM 基础增殖能力数据在正文中没有列出具体数值。

### 统计小节缺失，FDR 校正与 Bonferroni 校正被混用

Neuro（应作 Nature 系列）类论文通常有独立的统计小节，本文没有。检验信息散落在各图注末尾，例如 Fig. 2 的 "Statistical analysis: one-way ANOVA with Bonferroni multiple-comparison …"，Fig. 3 的 "unpaired Student's t test [(C) and (K)] and two-way ANOVA with Bonferroni multiple-comparison test [(D), (F), (H), and (I)]"，Fig. 5 的 "one-way ANOVA with q values adjusted for FDR [(I), (J), and (L)] and Mann-Whitney test (two tailed) (F)"。

问题有两层。第一层是用语：q 值是 FDR 校正（Benjamini-Hochberg）的产物，Bonferroni 校正控制的是家族错误率，两者不是同一类指标，而全文在同一批图注里交替使用 "q values adjusted for FDR" 与 "Bonferroni multiple-comparison test"，读者无法判断某个星号到底是 q 还是校正后的 P。

第二层是适用性：在 n = 3 到 6 的样本上做 FDR 校正，可用的检验数很少，q 值的估计极不稳定。Fig. 5I、5J 的 HADHA 酶活（"n = 4 to 5 mice each group"）、Fig. 5K、5L 的 Seahorse（"n = 6 to 8 mice each group"）都用 FDR，Fig. 7A 的分馏定量（"n = 4 each"）也用 FDR。这些比较的组数只有三组，BH 校正与不校正在这种规模下几乎等价，写 "q" 并不增加严谨性，反而让读者以为做了更严格的校正。

### 谱系追踪的分母只有三只小鼠

de novo 心肌细胞增殖的直接证据来自 R26R-Confetti 谱系追踪：Fig. 2F、2G（MCT1 抑制剂处理，成体，4 周）与 Fig. 3D、3H（MCT1 cKO）全部标注 "n = 3 mice each group"。

Confetti 报告基因的读出是"含 ≥2 个同色 RFP+ 或 nGFP+ 心肌细胞的簇"，这是该领域公认的增殖判据，设计本身是对的。但每只小鼠的切片数、每个切片的视野数、以及"簇"的计数是否覆盖整个心室，图注都没有给。以 3 只小鼠为分母，簇计数的组间差异只能靠倍数大小来判断；若某只小鼠的切片质量不佳或标记效率偏低，整组的均值会被显著拉动。

与之相对，同一批实验的其他读数分母更大：Fig. 2K 的 EdU 阳性率 "n = 5 mice each group"，Fig. 2L 的超声 "n = 5 mice each group"，Fig. 2M、2N 的梗死面积 "n = 5 mice each group"。同一模型里，最接近"新生成"这一核心命题的读数反而分母最小。

### 组学分析的参数几乎全缺

本文用了五套组学：乳酸化修饰组（lactylome）、定量蛋白组、能量代谢组、脂质组、以及 ATAC-seq，另有 [U-13C] 乳酸示踪。

Methods 里能看到的参数只有零星几句，例如 ATAC-seq 的差异分析 "Genes with an adjusted P < 0.05 found by DESeq were assigned as differential accessible regions"（写作 "DESeq" 而非 DESeq2，且没有给比对工具、peak calling 参数与重复数）。

乳酸化组的描述更少："Lactylomic profiling identified 1004 unique peptides corresponding to 452 proteins with decreased lactylation, while 11 unique peptides corresponding to 10 proteins shown incresead lactylation in MCT1 cKO hearts"。这里没有说每组几只小鼠、做了几个生物学重复、肽段鉴定的 FDR 阈值、以及"差异乳酸化"的判定标准（是倍数变化还是统计检验）。对一篇以"452 个蛋白乳酸化下降"作为筛选起点的论文，这些数字的来路必须清楚，否则后续挑出 HADHA 的理由就只是"它在 FAO 通路里"。

### 在体剂量、暴露与对照

剂量在 Methods 里是给了的：新生鼠 "AZD3965 (50 mg/kg per day) and BAY 8002 (40 mg/kg per day) by subcutaneous injection"，成体 "AZD3965 (100 mg/kg per day) and BAY 8002 (80 mg/kg per day)" 腹腔注射，并注明 "The concentrations mentioned above were according to previous publications"。

缺的是暴露证据：没有测血浆或心肌的药物浓度，没有测 MCT1 靶点占据（例如用乳酸转运速率作为药效学指标），也没有给出两种抑制剂在心肌中的相对分布。本文所有药理学结论都建立在"降低心肌乳酸"这一间接读数上，而这一读数同时受给药剂量、心肌灌注与 MCT4 代偿的影响。

对照方面，药理学实验用的是溶剂对照，遗传学实验用的是 floxed 同窝对照（MCT1f/f）与 α-MHC-MerCreMer 单转基因对照，这一点做得比多数论文完整——尤其是 Fig. 3B、3D 与 Fig. 3G、3H 都用了 α-MHC-MerCreMer;R26R-Confetti 作对照，把 Cre 本身的效应控制住了。这是本文设计上的一个优点。

### 无法核实（需补充材料）

H4K5R 小鼠编辑的 H4 基因名、拷贝数、编辑效率与纯合状态；乳酸泵的型号、容积与释放曲线（30 天与 8 周何者为准）；lactylome 与蛋白组的生物学重复数、鉴定 FDR 与差异判定标准；ATAC-seq 的比对版本、peak calling 参数与重复数；谱系追踪的切片数、视野数与计数规则；各图 P 值与 q 值的对应关系；AZD3965 与 BAY 8002 在心肌中的浓度与靶点占据；动物随机化与组织学判读的盲法；ARRIVE 条目的执行。以上在正文与可见方法中均未给出，本批判无法核实。

DeepSeek
