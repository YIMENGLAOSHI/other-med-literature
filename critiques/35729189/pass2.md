# 抗 HER2 scFv-CCL19-IL7 重组蛋白抑制胃癌体内生长（*Scientific Reports*，2022）
证据基础：全文（*Scientific Reports*，2022；DOI: 10.1038/s41598-022-14336-1）

## 第二遍：证据强度、偏倚与结论边界

### "HER2 特异性"的证据不完整：只做了 HER2 positive 细胞系，没有展示 HER2 negative 对照的结果

文中声称"can induce the specific lysis effects of immune cells on HER-2-positive gastric tumor cells"（Abstract 原句）。但全文的细胞毒性实验只展示了 NCI-N87（HER2+ gastric cancer cell line）的数据，没有同时展示 SGC7901（文中 Methods 也培养了 SGC7901，作为 HER2 negative 对照）的 cytotoxicity 结果。如果 HCI fusion protein 真的是 HER2 specific，它在 HER2- 细胞系上的 cytotoxicity 应该显著低于 HER2+ 细胞系——这个关键对照的缺失使得"specific"这一核心 claim 无法成立。Methods 里写"HCI fusion protein can bind to HER-2 on NCI-N87 cells"（用 PE-labeled MIP-3 beta antibody 检测 CCL19 on cell surface——这里的检测方法本身也有问题，因为 MIP-3 beta 是 CCL19 的别名，这个抗体检测的是 CCL19 而非直接证明 scFv 与 HER2 的结合）。

### CCL19 和 IL7 在 NOD/SCID human immune model 中是否各自发挥功能的验证缺失

HCI fusion protein 的设计逻辑是"scFv 靶向 HER2 → CCL19 招募 T cells and DCs → IL7 激活并增强 T cells viability"。但在体内实验中，作者只观察到了"immune cell infiltration into tumor tissues"和"tumor growth inhibition"，没有拆解三个功能：① CCL19 是否真的招募了更多的 T cells/DCs？需要做 CD3/CD11c IHC 或 flow cytometry 来量化肿瘤内的细胞数量；② IL7 是否真的激活了 T cells？需要做 CD45RO/CD69/IFN-gamma 的激活 marker；③ 靶向 HER2 是否增强了 HCI 的 tumor accumulation？需要做 fluorescent-labeled HCI 的 biodistribution 实验（或 radiolabeled IVIS）。没有这三个拆解，"三个结构域各自发挥功能、协同增强疗效"这个设计前提无法被验证。

### 体内 xenograft 模型的治疗方案与临床相关性

Methods 里的治疗方案是："initial load dose HCI fusion protein: 5 mg/kg, followed by maintenance dose 2.5 mg/kg once a week"。但：① 给药途径是什么？（tail vein injection？intraperitoneal？intratumoral？）——如果是 tail vein，HCI fusion protein 能否稳定循环不被快速清除？（重组蛋白的半衰期问题在 Methods 里完全没有讨论）；② 为什么选 5 mg/kg 和 2.5 mg/kg？依据是什么 dose-response？；③ Trastuzumab 的剂量是"4 mg/kg loading + 2 mg/kg maintenance"——这个剂量是临床上用于 HER2+ breast cancer 的剂量，但胃癌的 Trastuzumab 剂量可能不同，而且 Trastuzumab 是完整的 humanized IgG，有 Fc 段可以发挥 ADCC，HCI fusion protein 只有 scFv 没有 Fc，它的作用机制完全不依赖 ADCC——但作者在 CCK-8 cytotoxicity assay 中同时比较了 Trastuzumab 和 HCI，这种比较在机制上是不等价的。

### 人源化 PBMC 模型的局限性

NOD/SCID mice injection with human PBMC 是短期人源化免疫模型。但：① PBMC 来源是"健康 donors at Hebei Blood Center"——文中没有报告 donor 的数量、性别、年龄、是否有 HLA 配型（与 NOD/SCID 小鼠的 H-2b 完全不匹配，PBMC 可能有 GvHD 风险）；② 重建后的 immune system 中，DCs 的 engraftment 和功能通常很差（PBMC 里的 DC precursors 在 NOD/SCID 小鼠中难以分化成熟 DCs），而 CCL19 正是 DC 的强趋化因子——如果体内没有 DCs，CCL19 的功能就无法发挥；③ PBMC 重建模型中 T cells 处于 semi-naive 状态，没有经过宿主的 antigen priming——这意味着即使 CCL19 招募了 T cells，它们也可能无法识别肿瘤抗原。

### 无法核实（需补充材料）

HER2 negative SGC7901 细胞系的 cytotoxicity 实验结果（验证 HER2 specificity）；肿瘤内免疫细胞的量化分析（CD3/CD11c/CD56/IFN-gamma 的 IHC 或 flow cytometry）；HCI fusion protein 的体内 biodistribution（是否真的 accumulated in HER2+ tumors）；给药途径、半衰期和 dose-response 依据；PBMC donor 的 HLA 配型和重建后的 GvHD 评估；是否检测了 tumor-infiltrating T cells 的 specificity（是否有 HER2-specific T cells）——这些决定"重组蛋白可作为后续临床药物"这一论断能否成立的关键信息，正文均未提供，本批判无法核实。

DeepSeek
