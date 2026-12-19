# RYBP 调控胚胎干细胞命运决定中 TrxG 与 PcG 组分的选择性基因组结合（*The EMBO Journal*，2026）
证据基础：全文（*The EMBO Journal*，2026；DOI: 10.1038/s44318-026-00788-y，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **统计层级全线错位：细胞被当成 n、数千个基因组位点被当成独立样本、关键表达量只有两个重复（第一遍发现，最要害）**：Fig. 1M、2E、2F、2H、4B、4D、5E、6K 的图注一律写 "Two-tailed Welch's t test" 并附 "cell numbers (from left to right) are: n = 171, n = 112" 这类分母，把同一皿细胞里的单个细胞当作独立观测；Fig. 1L 更写成 "number of foci … are 32, 41 and 25"，连分母是细胞还是斑点都没说清。ChIP-seq 一侧，Fig. 2J、4F、4G、4H 写 "one-tailed Wilcoxon. n values are 2331"、"n values are 4463"、"n values are 5393"、"n values are 1934"，把数千个高度相关的基因组区间当独立样本做秩和检验——在这种数据结构下 P 值由区间数决定，与效应量几乎无关。与此同时，Fig. 1I、4F、4G、5D、5G、6C 的核心表达量写 "n = 2"（Fig. 6C 直接写 "all n values are 2"），n = 2 无法计算标准差，也就没有误差棒。Methods 的统计节只有两句 "All statistical analyses were conducted using R software (version 3.6.1). The figure legends provide detailed information on the replicates and testing methods used for each figure"，把重复次数完全下放给图注，而图注本身只写 n = 2。

2. **摘要的"中内胚层命运"与自己的数据方向不符，STAT3 排除 RING1B 的结论建立在一个全局性的人工融合蛋白上（第二遍发现）**：摘要写 "promoting ESC differentiation towards mesendoderm fate"，Synopsis 也写 "inhibiting ESC differentiation towards mesendoderm fate"；但 Appendix Fig. S5F–H 显示 RYBP 缺失后外胚层（Gfap、Blbp）、中胚层（Mesp1、Twist1）与内胚层（Gata4、Sox17、Eomes）标志全部显著升高，正文原话是 "several germ layer-related genes was significantly increased"。中内胚层那一组用的是 Activin A 定向诱导体系（"25 ng/mL Activin A for 5 days"），任何促进分化的扰动都会在这个体系里抬高相应标志——那是体系的方向，不是 RYBP 的选择性。机制侧，Fig. 2I 到 2L 的核心实验是把 STAT3 直接融合到 RYBP 上强制表达，结果是 RING1B 全基因组沉积受损、丢失 "more than 4,000 RING1B peaks"、H2AK119ub1 整体下降。一个全局性的 RING1B 丢失，与"STAT3 在特定位点排除 RING1B"是两种现象；作者在讨论里承认 RYBP 缺失使 STAT3 在"RYBP bound and RYBP non-bound loci"上都下降，这恰恰指向间接效应（RYBP 丢失→分化→OCT4/SOX2/NANOG 网络改变→STAT3 离开），而这条替代解释没有被检验。

3. **APEX-DNA-seq 的判定阈值由它自己要验证的数据拟合而来，且公式在文本中残缺（第三遍发现）**：Fig. 3 先用 APEX 标记算出每个区域的富集分数，再按分数高低挑探针做 DNA FISH 测距离，然后用三次多项式拟合距离与分数，取拐点 0.2924 作为"位于 RYBP 凝聚体内"的阈值，最后用这个阈值把基因组分成 RYBP-WDR5 与 RYBP-WDR5-RING1B 两类并比较其组蛋白修饰与基因功能。阈值来自同一批观测，后续全部二分类结果都带着这个拟合自由度。Methods 里这个公式被印成 "y = 2.42–17.1x + 45 × 2-38.8 × 3"——按字面是一个一次式加两个常数，没有三次项，也就不存在拐点；合理还原应为 45x²−38.8x³，但那已是推断。同一份文本里，文内引用一律只剩 "(Porcu et al,; Prados et al,)" 这种没有年份的形式，读者无法在正文内定位任何一条文献。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**，如需引用，只能这样写：在小鼠胚胎干细胞中，RYBP 与 TrxG 组分 WDR5、PcG 组分 RING1B 共定位于核内凝聚体；RYBP 缺失（4-OHT 诱导 2–4 天）伴随 WDR5 与 RING1B 在 RYBP 结合位点的 ChIP 信号下降、H3K4me3/H3K27ac 与 H2AK119ub1/H3K27me3 相应减少，以及 DNA 修复基因（Pold1、Brca1）下调、γH2AX 灶增多；RYBP 缺失还提高 MERVL-GFP 阳性细胞比例并加速拟胚体的多向分化。不宜引用"RYBP 决定 TrxG/PcG 的选择性基因组结合"这一因果句式，也不宜引用"促进中内胚层命运"这一方向性结论。

**归属仅到院系/医院级**：本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

理由：方法学的原创性是本文最强的部分。APEX-DNA-seq 把邻近标记从蛋白扩展到 DNA，并用单细胞 FISH 独立验证"富集分数高的 DNA 离凝聚体更近"，这条思路本身是可发表的工具性贡献；3D-FISH 对 Hist 簇与 Pcdh 簇的定位、体外纯化蛋白液滴与 FRAP、ΔIDR21 相分离破坏突变体、以及从 ChIP-seq 到 qPCR 再到 γH2AX 灶的多层验证，构成了一个相当完整的证据栈。给"中"而非"高"，原因不在工作量而在统计与推断的层级：把细胞当 n、把数千个相关位点当独立样本、把 n = 2 当作定量证据，这三件事合起来使几乎所有 P 值失去意义；而摘要的两处核心句式（"选择性结合"与"中内胚层命运"）都超出了数据能支撑的方向。之所以不是"低"，是因为主要结论（RYBP 影响 WDR5/RING1B 的位点富集、影响 DNA 修复基因与 2CLC 转变）在多个正交体系里都出现了同向的、幅度不小的变化，这类一致性不太可能完全由统计口径造成；而 Fig. 4 的 ChIP-qPCR 与 Fig. 5、6 的功能实验提供了独立于测序的支撑。

**无法核实清单**

- 各图 n 的层级（细胞、斑点、视野还是独立实验批次）与独立实验次数
- ChIP-seq 与 RNA-seq 的重复数、重复间相关性、是否做过 IDR
- MACS2 的对照设置（input 还是 IgG）、黑名单过滤、peak 合并的具体规则
- 公共数据集 GSE136584 与 GSE96107 的重处理参数与基因组版本（本文一律用 mm9）
- 0.2924 阈值的原始拟合数据、拟合优度与正确公式
- APEX-DNA-seq 的 FISH 距离原始表与探针清单（正文只指向 Appendix Table S1）
- 成像定量（斑点数、foci 数、共定位系数）是否盲法
- STAT3-RYBP 融合蛋白的表达量与其对 PRC1 复合物组装的整体影响
- 4-OHT 处理 4 天时细胞是否已启动分化（决定"直接靶点"与"分化继发"的分界）
- RNA-seq 处理流程的软件版本
- 通讯作者与资助来源（文本中未标出）

**最关键的三条修改建议**

1. 重做统计层级：把每一张以细胞数为分母的图改为以独立实验批次（≥3 次独立诱导/独立染色）为 n，在批次层面做检验或使用嵌套模型；ChIP-seq 的组间比较改用基于生物学重复的差异分析（DiffBind、csaw 或 DESeq2），并报告效应量与下降位点占比，不再对数千个区间做 Wilcoxon；n = 2 的表达量读数补到 n ≥ 3 并给出误差棒，或明确标注为"代表性实验"而不作统计。

2. 把"选择性"这一核心命题测实：在同一实验内做 RYBP 结合位点与非结合位点的配对比较（而不是全局 western 加 peak 计数）；用内源 STAT3 的急性降解（auxin 或 dTAG）替代 STAT3-RYBP 融合蛋白，观察 RYBP 位点上 RING1B 是否特异性上升；补 24 小时与 48 小时两个早期时间点，确认 STAT3 离开染色质发生在分化标志升高之前。

3. 修正阈值与表述：给出 0.2924 的原始拟合数据、拟合优度与可复现的公式，并用一批未参与拟合的独立 FISH 探针做外部验证；把摘要与 Synopsis 中的"towards mesendoderm fate"改为"accelerates multi-lineage differentiation"，或补一组阻断分化的对照（例如在 2i/LIF 条件下比较中内胚层标志）以支持方向性；同时补全文内引用的年份与出处。

DeepSeek
