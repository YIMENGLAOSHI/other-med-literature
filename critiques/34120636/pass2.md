# 加工假基因 RNA 上 N6-甲基腺嘌呤的正向自然选择（*Genome Biology*，2021）
证据基础：全文（*Genome Biology*，2021；22:180；DOI: 10.1186/s13059-021-02402-2）

## 第二遍：证据强度与结论边界

### "新演化出的 m6A motif 是正选择结果"的核心推断仍存在中性替代的可能

这是全文最关键的论断：作者在标题直接用了 "Positive natural selection"，摘要写 "supporting the idea that m6A on the RNAs of pseudogenes is under positive selection"。但这条推断的证据链存在一个缺口：假基因失去功能约束后，其突变速率本就比同源编码基因更高（这是分子进化的基本原理），DRACH 序列的出现频率增加完全可以用中性漂变解释。

作者用反义链 DRACH motif 作为 neutral background，展示有义链获得更多 m6A motif。但反义链不一定中性——反义链转录本可以作为 lncRNA、antisense RNA 或 miRNA 前体参与基因调控，其上的 DRACH motif 也可能受到选择压力的影响。一个更严谨的 neutral control 应该是：（a）在随机假基因位点引入同义突变（不改变氨基酸编码）的对照序列；或（b）基因组上类似 GC 含量、类似重复序列密度的非功能区域。

此外，INSIGHT 的 ρ 估计值 0.2-0.3 意味着 70-80% 的 DRACH motif 不受负选择——这说明假基因上绝大多数 m6A 位点是中性演化的结果，正选择只作用于少数位点。作者没有给出正选择位点的具体数量或比例，而是把"少数位点受正选择"这个结论扩展到了"整个假基因 m6A 水平升高是正选择的结果"。

### 假基因 m6A 功能的体外验证在生理条件下可能不成立

作者证明了 METTL3 敲低使 DSTNP2 和 NAP1L4P1 这两个假基因的 m6A 水平下降，同时它们的稳定性升高。但 METTL3 敲低会导致整个转录组的 m6A 修饰消失——已知 METTL3 敲低会影响 MYC mRNA 的 m6A（导致 MYC 上调）、SOX2 mRNA 的 m6A（影响干细胞自我更新）等几百个基因。观察到的"假基因稳定性变化"可能是下游效应，而非 METTL3 直接作用于假基因 DRACH motif。

如果用位点特异性的 CRISPR-dCas13-METTL3 直接在 DSTNP2 的特定 DRACH 位点引入 m6A 修饰，然后观察假基因的稳定性变化——这才能建立"特定 m6A 位点→假基因降解"的直接因果链。本文没有做这一点。

此外，作者主要用了两种细胞系：GM12878（淋巴母细胞系，经 Epstein-Barr 病毒转化）和 H1（胚胎干细胞系）。这两种细胞系都不代表体内正常体细胞的转录组状态。m6A 在不同细胞类型中的调控靶标差异很大，假基因 m6A 在体外细胞系中是否起同样的作用，需要在至少一个正常组织来源的细胞系中验证。

### ceRNA 机制的推断超出了现有证据

作者观察到 DSTNP2 和它的同源编码基因 DSTN 有类似的表达谱（Fig. 3c），这是 ceRNA 关系的必要条件但不是充分条件。ceRNA 机制成立需要：（1）DSTNP2 和 DSTN 有共同的 miRNA 结合位点；（2）DSTNP2 和 DSTN 都被该 miRNA 调控；（3）DSTNP2 的敲低/过表达通过改变 miRNA 的有效浓度来调控 DSTN；（4）miRNA 水平的改变确实是因果关系而非伴随关系。

正文只展示了 miR-362-5p 在 DSTNP2 敲低后表达上调，没有做 miR-362-5p 的靶标预测（TargetScan/miRBase 是否预测 DSTN 为其靶基因？），也没有做 luciferase 报告实验验证 miR-362-5p 与 DSTNP2 或 DSTN 的直接结合。"部分依赖 miR-362-5p"这句话目前只有相关性证据，没有直接结合证据。

### 交叉读数污染可能系统地高估假基因的 m6A 水平

这是全文最根本的技术性局限。假基因与编码基因的序列同源性在短读长比对中会导致读数交叉分配——即使采用了严格比对策略（perfect match 或已知 SNP 位置的 mismatch），仍然会有相当比例的读数被错误分配。

作者展示的 Fig. S1 是个很好的例证：RPS7P1（假基因）和 RPS7（编码基因）的读数在严格比对后"重新分配"了——原来分配给编码基因的读数被重新分配给了假基因。但这意味着什么？意味着在严格比对策略下，假基因上 m6A 修饰的观察值可能包含了编码基因的真实 m6A 信号，导致假基因的 m6A 水平被高估。作者没有做过任何定量分析来估算交叉污染的比例——例如，在已知 SNP 位置上，假基因和编码基因的 m6A 信号的"真实值"应该可以通过 SNP calling 来区分，正文没有展示这个分析。

### 结论的措辞超出了数据支持

摘要和标题用了 "Positive natural selection of N6-methyladenosine" 和 "cleaning up the unnecessary processed pseudogene transcripts to attenuate their interference with the regulatory network of protein-coding genes" 这样的措辞——但实际上：（1）正选择的推断有中性漂变的替代解释；（2）只有两个假基因被功能验证；（3）交叉读数污染可能系统地高估了假基因的 m6A 水平；（4）"cleaning up"这个功能性结论只在 METTL3 敲低的体外实验中观察到，没有在体内或生理相关条件下验证。

### 无法核实（需补充材料）

严格比对策略下每个假基因的读数交叉污染率；正选择位点的具体数量与比例（有多少假基因、多少 DRACH motif 是"正选择"的候选）；METTL3 敲低后转录组范围 m6A 变化的原始数据（区分假基因/编码基因/lncRNA）；miR-362-5p 与 DSTNP2/DSTN 的直接结合验证（靶标预测与 luciferase 报告实验）；正常体细胞系中假基因 m6A 的生物学效应；体内条件下假基因 m6A 的功能——正文均未提供，本批判无法核实。

DeepSeek
