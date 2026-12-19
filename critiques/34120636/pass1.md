# 加工假基因 RNA 上 N6-甲基腺嘌呤的正向自然选择（*Genome Biology*，2021）
证据基础：全文（*Genome Biology*，2021；22:180；DOI: 10.1186/s13059-021-02402-2）

## 第一遍：研究方法与统计

### 假基因与编码基因读数比对的交叉污染未能完全排除

作者承认"pseudogenes and their cognate protein-coding genes have similar sequences, cross-mapping can happen frequently"，并采用了更严格的比对策略："only allowing perfect matches or mismatches at known SNPs when we aligned the reads to hg19 human genome using HISAT2"。然而，这个策略有两个固有限制：

第一，已知 SNP 数据库（如 1000 Genomes）覆盖的是常见变异，假基因特有的单核苷酸差异如果不在数据库中，读数仍然会被错误分配。Fig S1 清楚展示了这个问题：在 RPS7P1/ RPS7 和 PPP1R14BP3/ PPP1R14B 这两对中，严格比对使读数在假基因和编码基因之间重新分配，但这只是"重新分配"而非"完全消除"——假基因上观察到的高 m6A 水平，可能部分来源于编码基因读数的误分配（编码基因的 m6A 被算到假基因头上）。

第二，作者主要聚焦 GM12878 细胞系，因为它的 SNP 已包含在 1000 Genomes 中。但 H1 hESC 的 SNP 信息不完整，H1 细胞系上的假基因 m6A 数据可能有更大的交叉污染。223 个"可靠 m6A 水平"的假基因中，只有 190 个在 H1 中可检出——剩余 33 个是因为没有读数还是因为交叉污染太严重被过滤掉了？正文没有说。

### "正向选择"的证据链中缺少中性替代率的严格比较

作者用以支持正选择的三条证据：（1）有义链比反义链获得更多 m6A motif（Fig. 2a, P = 1.4×10⁻³⁵）；（2）假基因的 m6A 位点演化年龄比中性位点更年轻（Fig. 2d）；（3）低保守位点有更强的 m6A peak intensity（Fig. 2e）。

但这三条都可以用另一种中性解释：假基因失去功能约束后，突变速率本就比编码基因高，DRACH 序列出现频率的增加可能只是中性漂变的结果。作者用反义链作为 neutral background 有问题：反义链上的 DRACH motif 可能作为 lncRNA 或其他非编码转录本的一部分而受到选择，不一定是中性的。Fig. 2a 显示"sense strand 比 antisense strand 获得更多 m6A motif"，但 antisense strand 的"gain rate"如果是非零的，那 sense strand 的 gain rate 要显著高于 antisense 才能证明正选择——这需要一个统计检验来验证，而作者只报告了 chi-square 比较，没有给出 gain rate 的点估计和 95% CI。

### INSIGHT 估计的 ρ 在假基因上仅 0.2–0.3，远低于 mRNA 3'UTR 的 0.33–0.56

INSIGHT 的 ρ 代表"负选择位点的比例"，值越低表示功能约束越弱。假基因上 ρ = 0.2–0.3 意味着 70-80% 的 DRACH motif 不受负选择——这本身就说明假基因上的 m6A 位点大多是中性的。作者把"较低的 ρ"解释为"m6A 位点 less conserved"，但没有回应一个更直接的推论：如果大部分位点是中性的，那么"正选择"只作用于少数位点，整个假基因 m6A 水平升高的主要驱动力可能还是"失去约束→突变速率升高→DRACH motif 自然累积"这条中性路径，而非作者主张的"正选择驱动"。

### 实验验证只覆盖两个假基因，且 METTL3 敲低的特异性不足

作者选了 DSTNP2 和 NAP1L4P1 两个加工假基因做实验验证，分别证明了 m6A 促进假基因降解、减轻对同源编码基因的 ceRNA 干扰。这两个案例支持了全文的机制假说，但外推性存疑：假基因有 12143 对被纳入分析，实验验证仅覆盖了 0.016%。

更严重的问题是 METTL3 敲低的特异性。METTL3 是人类细胞中唯一已知的 m6A 甲基转移酶催化亚基，敲低它会影响整个转录组的 m6A 修饰水平——作者观察到的"假基因降解变慢"可能是下游效应（例如某个已知 m6A 调控的 RNA 结合蛋白表达变化），而不是 METTL3 直接作用在假基因 DRACH motif 上的直接结果。理想情况下应该用位点特异性的 m6A 编辑（如 CRISPR-dCas13-METTL3 融合蛋白）来直接验证假基因上特定 m6A 位点的功能，但本文没有做到这一点。

### DSTNP2 调控 DSTN 的 ceRNA 机制部分依赖 miR-362-5p，证据链条不完整

摘要里说"the m6A of DSTNP2 regulation of DSTN is partially dependent on the miRNA miR-362-5p"，但正文只报告了 miR-362-5p 在 DSTNP2 敲低后的变化，没有做 miR-362-5p 的过表达/抑制验证——如果 ceRNA 机制是完整的，那么：（a）DSTNP2 和 DSTN 应该有共同的 miR-362-5p 结合位点；（b）miR-362-5p 抑制子应该能部分逆转 DSTNP2 敲低导致的 DSTN 上调。这两点正文都没有展示。

### 统计方法与多重比较

12143 对假基因-编码基因，37 种 m6A 比较，5 种统计检验（chi-square、Wilcoxon、Pearson、INSIGHT、Mann-Whitney U）——至少上千次检验。正文只报告了 P 值，没有提到任何多重比较校正。Fig. 2a 的 P = 1.4×10⁻³⁵ 确实扛得住 Bonferroni，但 Fig. 2h 的 Pearson correlation P = 2.5×10⁻¹² 和 Fig. 2k 的 dN/dS 分组比较 P 值如果在 10⁻⁴ 量级，校正后可能就变成不显著了。

### 无法核实（需补充材料）

严格比对策略下的原始读数分配结果（哪些位点在哪些假基因上的 m6A 数据因交叉污染被排除）；INSIGHT 分析的参数设置（窗口大小、保守性阈值、背景序列选择）；不同细胞系（GM12878 vs H1）的假基因 m6A 数据差异；DSTNP2/DSTN 与 miR-362-5p 的直接结合验证（双荧光素酶报告实验）；METTL3 敲低后的转录组范围 m6A 变化数据；多重比较校正后的完整 P 值表——正文均未提供，本批判无法核实。

DeepSeek
