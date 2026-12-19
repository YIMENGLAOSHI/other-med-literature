# Hippo-YAP 信号经调控超级增强子形成控制小鼠胚胎干细胞的谱系分化（*Nucleic Acids Research*，2020）
证据基础：全文（*Nucleic Acids Research*，2020；DOI: 10.1093/nar/gkaa482，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **摘要的因果链与结果的时间结构不符（第二遍发现，最要害）**：摘要写"Mst depletion results in novel SE formation … leading to the upregulation of these genes and the distortion of ESC differentiation"。结果节的原话是"for majority of YAP bound SE regulated genes in mouse ESCs, Mst1 and Mst2 depletion did not obviously increase the gene expression at ES stage. However, global upregulation of these genes appeared in day 4 Mst KO EBs"。也就是说，ES 期只建 SE、不上调基因，上调要等到类胚体第 4 天。作者的讨论用了"prime"这个词，方向是对的；摘要却把两个时点压成一件事，把 priming 写成了直接激活。

2. **"通过相分离"没有相分离的证据，差异结合没有统计（第二遍与第一遍共同发现，最要害）**：相分离的实测端点只有 Med1 斑点的 3D-SIM 形态与数量（"about ten Med1 calibrated spheres in Mst KO ESCs and only one sphere in WT ESCs"），全部判据是"mean short diameter > 0.7 μm"与未给出数值的强度阈值；引言论及的 1,6-己二醇在本研究中从未使用，也没有 FRAP。方法与结果两端，ChIP-seq 只有阈值没有重复数："RPKMs of Mst KO ESCs >2-fold higher or 1.5-fold lower than WT"这一对不对称阈值，直接产生了 3442 比 194 的悬殊比例，而"YAP 只改变结合效率不改变特异性"这一核心判断正建立在这个比例上。

3. **报告层面的三处硬缺（第三遍发现，重要）**：全文没有动物伦理批准声明，而研究使用小鼠胚胎与活体交配；YAP 的敲低（shRNA）与敲除（CRISPR 单克隆）在正文中混用而不区分，摘要完全未提 YAP 的干预方式；图号错位——"reduced Med1 sphere number"被标注为"(Figures 3I and 5A)"，而 Figure 3I 是敲低效率的 Western blot。此外，Mst KO 小鼠的繁育描述（"crossing Mst1+/– Mst2–/– female and male C57BL/6 mice"）按字面无法产生双敲胚胎。

**可信度评级与判断**

评级：**中**。判断：**现象可靠、机制表述需修正后引用**。如需引用，只能这样写："该研究显示 Mst1/Mst2 缺失的小鼠 ESCs 在类胚体分化中偏向神经外胚层、中内胚层基因下调；Mst 缺失使 YAP 染色质结合位点增多，新增位点富集 H3K27ac 与 Nanog/Oct4/Sox2，并在 ES 期形成新的 H3K27ac 超级增强子；YAP 敲除可降低这些 SE 上的 H3K27ac 与 SE 总数。基因表达的上调主要出现在分化后（day 4 EB），作者将其解释为 YAP 对谱系基因的 priming。相分离为基于成像的推断，未经 1,6-己二醇或 FRAP 验证。"

理由：这篇的实证部分有分量，且做了几件难得的对照。YAP 与 SE 因子的共占据不是靠单一抗体得出的，而是与 Suz12、Ezh2 这两个非 SE 因子作对比（Figure 2E），这一阴性对照选择得当；Mst/YAP 双敲把"YAP 依赖"这一环从相关推进到必需（YAP 结合 SE 上 H3K27ac 大幅下降、SE 总数下降）；Nono 敲低与 YAP 敲低的方向一致性，为 Nono–Tbx3–Eomes 这条轴提供了至少三步独立的扰动证据；作者还主动报告了 Wnt 通路的阴性结果（"these YAP bound genes showed no obvious expression change … suggesting that the defect … was not caused by these genes"），这种把不符合预期的分支写进结果的做法规矩。不足之处集中在推断的层级：把形态学斑点等同于相分离、把不对称阈值产生的峰数差异当作效率证据、把分化后的表达变化写进摘要当作即时的因果、以及完全没有测量 p-YAP 这一通路读数。这些问题都可以通过补实验与改措辞解决，不涉及数据造假，故评为中而非低。

需要补充的是这项工作的定位问题。文章把结论表述为"a novel mechanism on how Hippo-YAP signaling pathway dictates ESC lineage differentiation"，但真正的机制 novelty 在于"YAP 占据 SE 并维持其 H3K27ac"，这一点在 2020 年前后已有多篇报道 YAP 与增强子/相分离的关系；本文的增量是把这一现象放进 Mst 缺失的 ESC 分化模型。引用时宜把 novelty 限定在"模型内的表型关联"，而不是通路层面的新机制。

另一个需要提醒引用者的点是样本的系统性问题。Mst1/Mst2 双敲 ESCs 是本研究唯一的实验背景，它同时缺失两个激酶，且从胚胎期就缺失，因此任何表型都可能是发育代偿的结果，而不只是 YAP 核内蓄积的直接后果。作者的 YAP 敲除实验部分缓解了这一担忧，但双敲克隆同样是长期培养后的稳定系。对这类工作，最有力的验证应是在野生型 ESCs 中急性激活 YAP（例如表达组成型活化突变体或诱导性核定位），看是否能重现新生 SE；本文没有做这一步，因此"YAP 足以驱动 SE 重塑"这一命题仍未被正面检验。

**归属仅到院系/医院级**：本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**无法核实清单**

- Mst1/Mst2 双敲胚胎的繁育方案与基因型鉴定（按字面交配无法产生双敲）；
- 各 ChIP-seq 与 RNA-seq 文库的生物学重复数与组内相关性；
- 差异结合的统计方法（无 IDR/DiffBind，仅倍率阈值）；
- 对称阈值下的上调/下调峰数；
- ROSE 的运行模式、stitching 距离与各文库测序深度；
- 3D-SIM 的独立实验数、总核数与凝聚体判定的强度阈值；
- p-YAP、p-Lats 或 YAP 核质比的任何定量；
- 1,6-己二醇敏感性与 FRAP 数据；
- 五个 YAP 敲除单克隆的克隆号与各自表型；
- Nono 的回补（rescue）实验；
- 动物伦理批准号与 Mst1/Mst2 敲除小鼠品系来源。

**最关键的三条修改建议**

1. **补上通路读数与相分离判据**：加做 p-YAP(S127)/total YAP 的 Western 与核质分级，证明 Mst 缺失确实经 YAP 磷酸化起作用；对 Med1 凝聚体补 1,6-己二醇处理与 FRAP 恢复曲线，若不补，则把小标题与摘要中的"through phase separation"改为"in association with enlarged Med1 condensates"。
2. **重做差异结合与 SE 调用**：在有重复的前提下用 IDR 或 DiffBind 判定差异结合，并把上调/下调阈值改为对称；报告 ROSE 的模式、参数与各文库深度；把 514/92/99 与 231、以及双敲的 SE 数放进一张汇总表，统一"约 2 倍"的所指。仅这一项就可能改变"效率而非特异性"的结论强度。
3. **补齐报告规范**：加入动物伦理批准号与品系来源；在正文与图注中区分 YAP 的 shRNA 敲低与 CRISPR 敲除，并说明每个结论由哪种工具支持；修正"(Figures 3I and 5A)"的图号、Errb3/Frmad6 的基因符号，并在图注中标明 qPCR 所用的检验与多重比较处理。

DeepSeek
