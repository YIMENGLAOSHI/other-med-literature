# 抗 HER2 scFv-CCL19-IL7 重组蛋白抑制胃癌体内生长（*Scientific Reports*，2022）
证据基础：全文（*Scientific Reports*，2022；DOI: 10.1038/s41598-022-14336-1）

## 结论汇总

**三条核心问题**

1. **"HER2 特异性"的核心证据缺失——只展示了 HER2+ NCI-N87 的 cytotoxicity，没有同时展示 HER2- SGC7901 的结果（第二遍发现，最要害）**：作者自己在 Methods 里培养了 SGC7901（HER2 negative gastric cancer cell line）作为对照，但全文没有给出任何 SGC7901 的 cytotoxicity 数据。如果 HCI 真的是 HER2 specific，它在 HER2- 细胞上的毒性应该远低于 HER2+ 细胞——这个关键对照的缺失使"specific lysis effects on HER-2-positive"成为无法验证的 claim。

2. **HCI 三个结构域各自的功能从未被拆解验证（第二遍发现，重要）**：scFv 靶向 HER2、CCL19 招募免疫细胞、IL7 激活 T cells——这个设计逻辑优雅，但全文只给出了"immune cell infiltration"和"tumor growth inhibition"这两个整体效应，没有拆解：CCL19 是否真的招募了 DCs？IL7 是否真的激活了 T cells？靶向 HER2 是否增强了 tumor accumulation？在 NOD/SCID PBMC 重建模型中，DCs 的 engraftment 和功能很差，如果体内没有 DCs，CCL19 部分就完全无效。

3. **Methods 中动物实验的每组 n 值、给药途径、independent biological replicates 等至少 10 个关键参数全部缺失，无法独立复现（第一遍和第三遍共同发现，重要）**：Scientific Reports 允许 Methods 部分相对简略，但本文缺失的是决定"实验结果是否可靠"的核心参数——动物样本量、独立重复数、给药途径、重组蛋白的表达和纯化效率。没有这些，即使其他研究者想复现，也无法从现有文本中得到合理的实验条件。

**可信度评级与判断**

评级：**低**。判断：**不建议引用其"该重组蛋白可作为后续临床药物"的结论；如需引用，只能写作"本研究设计了一个 anti-HER2 scFv-CCL19-IL7 fusion protein，在 NOD/SCID PBMC humanized model 中观察到对 NCI-N87 xenograft 生长的抑制，但关键对照（HER2- 细胞系、CCL19/IL7 功能拆解、样本量）均缺失"。**

理由：正向面——HCI fusion protein 的设计逻辑（HER2 靶向 + CCL19 趋化 + IL7 激活）符合当前 immunotherapy 领域的前沿思路，融合蛋白构建、表达、纯化的基本实验链条完整，PBMC human immune system 的重建是合理的体内模型选择。负向面——HER2 特异性的关键对照缺失、三功能域各自的作用没有验证、动物实验 n 值/给药途径/独立重复数等核心参数完全缺失、Western blot 图像质量差（无 ladder/loading control）、伦理批准号和原始数据存档均缺失。一篇论文要支撑"可作为后续临床药物"的 claim，至少需要：HER2 特异性被充分验证（包括 HER2- 细胞对照和 HER2 knockout rescue）、体内 biodistribution 显示 tumor accumulation、三个结构域的功能被拆解、动物实验有合理的样本量和独立重复。本文在这些方面几乎全部不足。

**归属仅到院系/医院级**

本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**无法核实清单**

- 动物实验 xenograft model 的每组 n 值、给药途径、dose-response 和半衰期；
- HER2 negative SGC7901 细胞系的 cytotoxicity 实验结果（验证 HER2 specificity）；
- 肿瘤内浸润免疫细胞的具体分型和量化（CD3/CD11c/CD56/IFN-gamma）；
- HCI fusion protein 的表达水平（mg/L culture）、纯化效率、正确分子量的 SDS-PAGE/Western blot 验证；
- 独立生物重复数：细胞毒性实验、ELISA、IHC、动物实验各自的 n 值；
- 所有流式细胞术、ELISA、IHC 的抗体 clone、dilution 和 gating 参数；
- 动物和人类血液 donor 的具体伦理批准号；
- HCI fusion protein 的 in vivo biodistribution（是否真的 accumulated in HER2+ tumors）；
- NOD/SCID 小鼠重建后的 immune system 中 DCs 和 active T cells 的量化数据；
- 全文所有原始数据（肿瘤生长曲线、流式 FCS files、Western blot 原始图像）的存放位置——正文无 Data Availability 声明；
- "HCI" vs "HIC" 命名混乱的澄清。

**最关键的三条修改建议**

1. **补上 HER2 negative 对照实验**：在同一批实验里同时测 NCI-N87（HER2+）和 SGC7901（HER2-）的 HCI cytotoxicity——如果 HCI 真的是 HER2 specific，SGC7901 的细胞死亡率应该远低于 NCI-N87。如果两者差不多，说明 HCI 的作用不依赖 HER2 scFv，可能是 CCL19 或 IL7 的非特异性效应。

2. **增加三个结构域的功能拆解实验**：① 去掉 scFv 做 CCL19-IL7 fusion protein（无靶向），看 tumor inhibition 是否下降——验证靶向作用；② 去掉 CCL19 做 scFv-IL7 fusion protein，看 immune infiltration 是否消失——验证趋化作用；③ 去掉 IL7 做 scFv-CCL19 fusion protein，看 T cell activation 是否下降——验证激活作用。只有这三个拆解实验都做了，"三个结构域协同增强疗效"的 claim 才能成立。

3. **补齐所有 Methods 里缺失的关键参数**：最紧急的是动物实验的 n 值和给药途径（否则整个体内实验的结果都无法判断可信度）、HCI fusion protein 的表达/纯化效率和正确分子量验证（否则连"重组蛋白构建成功"都无法确认）、以及伦理批准号（否则涉及人类血液 donor 的实验有合规风险）。

DeepSeek
