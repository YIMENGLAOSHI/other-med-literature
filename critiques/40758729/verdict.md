# 青蒿琥酯通过 lncRNA TUG1/miR-145-5p/HOXA5 轴调控乳腺癌细胞恶性进展（*PLOS ONE*，2025）
证据基础：全文（*PLOS ONE*，2025；20(8): e0329490；DOI: 10.1371/journal.pone.0329490）

## 结论汇总

**三条核心问题**

1. **"therapeutic candidate for future clinical trials"的临床化过度论断完全缺乏证据支撑（第一遍发现，最要害）**：全文只有三种细胞系（MCF7、HCC1395、MCF10A）的体外实验——没有 xenograft、没有类器官、没有患者来源原代细胞、没有药代/毒理数据。青蒿琥酯的体外浓度（30-480 μmol/L）远高于临床血浆 Cmax（1-10 μmol/L），接近临床浓度下是否仍有抑制效应完全未知。这种"临床候选"措辞严重超出了论文能支撑的证据边界。

2. **ceRNA 机制（TUG1→miR-145-5p→HOXA5）是相关性推断，缺少 rescue 实验和直接结合验证（第一遍与第二遍共同发现，重要）**：全文只展示了青蒿琥酯处理后三者的方向相关性（TUG1↓ → miR-145-5p↑ → HOXA5↓）。没有做 TUG1 overexpression、没有做 miR-145-5p mimic/inhibitor、没有做 rescue 实验（敲低 TUG1 + 过表达 HOXA5 能否逆转青蒿琥酯效应）、没有展示自己做的双荧光素酶报告实验结果（只引用了 RNAInter 数据库的预测值）。ceRNA 机制的因果链完全未闭合。

3. **HOXA5 与 WNT/β-catenin 通路的关系混乱，Arg-1 和 Fizz1 不是经典 WNT 靶基因（第一遍发现，重要）**：摘要把 HOXA5、WNT、β-catenin、Fizz1、Arg-1 混在一起说"implicating WNT/β-catenin"，但 Arg-1 是 M2 巨噬细胞标志物、Fizz1 是 Th2 细胞因子诱导的分泌蛋白，两者与 WNT 通路没有已知的直接关系。HOXA5 在上游还是 WNT 在上游完全没有实验澄清。

**可信度评级与判断**

评级：**中**。判断：**可作为青蒿琥酯调控乳腺癌 lncRNA-mRNA 网络的描述性研究引用，不可作为机制定论或临床候选药物依据引用；如需引用，只能写作"本研究在 MCF7 和 HCC1395 细胞系中观察到青蒿琥酯（30-480 μmol/L）抑制细胞增殖并伴随 TUG1 下调、miR-145-5p 上调、HOXA5 下调以及 WNT/β-catenin 靶基因变化，提出了 TUG1/miR-145-5p/HOXA5 ceRNA 假说，但缺乏 rescue 实验验证、浓度远高于临床血浆水平、且无动物模型支持"。**

理由：正向面——选题方向有意义，青蒿琥酯作为 FDA 批准的抗疟药有安全记录，lncRNA ceRNA 机制的研究思路合理，CCK-8、EdU、Transwell、划痕、TUNEL、WB、qPCR 等实验方法覆盖了细胞生物学的多个层面，试剂（青蒿琥酯）来源清晰且给出了 catalog 和 batch number，细胞系做了 STR 验证，伦理豁免理由充分。负向面——临床化过度（"future clinical trials"）完全缺乏体内证据；ceRNA 机制只停留在相关性，因果链最关键的 rescue 实验缺失；WNT/HOXA5 通路关系混乱；浓度远高于临床血浆 Cmax；没有动物实验或类器官来验证体内可行性。这篇论文是 2025 年刚出版的，接收用了约 8.5 个月（超过 PLOS ONE 通常的 3-5 个月周期），暗示审稿过程中可能有较多争议。

归属仅到院系/医院级。本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**无法核实清单**

- 接近临床血浆浓度（≤5 μmol/L）下青蒿琥酯的抑制效应；
- TUG1 overexpression 后细胞表型变化（CCK-8、Transwell 等）；
- Rescue 实验：敲低 TUG1 + 过表达 HOXA5 能否逆转青蒿琥酯效应；
- miR-145-5p 与 HOXA5/TUG1 的双荧光素酶报告实验原始数据；
- HOXA5 与 WNT/β-catenin 的调控方向（ChIP 或 luciferase assay）；
- 原始 WB 凝胶图与 n 值；
- Western blot 抗体货号；
- MCF10A 在各浓度下的存活率数据；
- 动物实验或类器官模型的结果；
- DMSO 溶剂的最终浓度（<0.1% 才安全）。

**最关键的三条修改建议**

1. **收缩临床化措辞，诚实承认证据边界**：把"highlighting its potential as a promising therapeutic candidate for future clinical trials"改为"these in vitro findings inform future investigations into artesunate's mechanism of action, though in vivo validation is needed before clinical translation can be considered"。同时在 Discussion 中明确讨论"本研究的体外浓度（30-480 μmol/L）远高于临床血浆水平（1-10 μmol/L），体内效果需要进一步验证"。

2. **补做 ceRNA 机制的关键验证**：做双荧光素酶报告实验（将 TUG1 和 HOXA5 的 3'UTR 分别克隆到 luciferase 载体，与 miR-145-5p mimic 共转染，看荧光是否下降）；做 rescue 实验（在青蒿琥酯处理的细胞中过表达 HOXA5，看能否恢复细胞增殖能力；敲低 TUG1 + 过表达 HOXA5，看能否逆转 TUG1 对 HOXA5 的调控）；用 RNA pull-down 或 RIP 验证 TUG1 与 miR-145-5p 的直接结合。

3. **澄清 HOXA5 与 WNT/β-catenin 的关系**：做 WNT 通路抑制剂（如 XAV939）处理，看 HOXA5 表达是否下降——如果下降，说明 WNT 在 HOXA5 上游；如果 HOXA5 抑制剂（如 siRNA/CRISPR）处理后 WNT 靶基因下降，说明 HOXA5 在上游。把结果整合后，再决定 Arg-1 和 Fizz1 是否应该从 WNT 通路的叙述中移除（它们可能是独立的或通过其他通路调控的）。

DeepSeek
