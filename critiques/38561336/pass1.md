# PID 38561336 · 研究方法与统计

## O-GlcNAc 修饰位点的唯一性假设缺乏验证

本文的核心机制主张是"CTCF 的 T668 位点被 O-GlcNAcylation 修饰，这个修饰抑制了 CTCF 与染色质的结合"。但全文围绕**仅一个 O-GlcNAc 位点**（T668）开展所有功能研究。以下三个问题未被处理：

（1）**T668 是否是 CTCF 上唯一的 O-GlcNAc 位点？** LC–MS/MS 鉴定到的 O-GlcNAcylation 肽段（TNQPK）位于 CTCF 最后一个锌指结构域（ZF-11）和 CTD 之间的衔接区。但 CTCF 有多个丝氨酸和苏氨酸（整个 C 末端区域约 672–727 位富含 S/T），且衔接区正是 O-GlcNAc 修饰的常见区域——有可能存在多个 O-GlcNAc 位点竞争或协同调控 CTCF 功能。文中只报告了一个肽段，没有做更深入的 MS/MS 碎片分析来确认该区域是否只有这一个 O-GlcNAcylation 位点。

（2）**T668A 突变是否真的消除了 CTCF 的所有 O-GlcNAcylation？** 文中用 RL2 抗体做 IP-WB，WT_CTCF 有 RL2 信号而 MUT_CTCF 信号减弱，但没有报告减弱了多少（百分比）。如果 T668 突变后 RL2 信号仍有残留（因为其他 S/T 位点仍被修饰），那么"O-GlcNAcylation-deficient CTCF"这个称呼可能不准确——正确的表述应该是"T668 O-GlcNAcylation-deficient CTCF"。

（3）**Arginine methylation 的功能完全未被探索**。文中报告 CTCF 有 MMA、ADMA、SDMA 三种精氨酸甲基化修饰，甚至还做了 AdOx（精氨酸甲基化抑制剂）的验证（Supplementary Fig. 2g），但完全没有进入功能研究。如果 CTCF 的 arginine methylation 同样参与染色质结合或 3D 结构调控，那么文中将观察到的"染色质结合变化 + Hi-C 变化"全部归因于 O-GlcNAcylation 就可能引入混淆。

## Hi-C 分析的统计方法模糊

文中用 Hi-C 评估 WT_CTCF vs. MUT_CTCF 的 3D 染色质变化，报告"356 个 loop domains 被增强、375 个被减弱"。但以下关键参数未披露：
- Hi-C 的分辨率（文中 Fig. 4 使用了 500 kb 展示染色体 2，但真正的差异分析是在什么分辨率下做的？loop calling 通常在 5–10 kb 分辨率）；
- Hi-C 的重复（两个 cell clone 是否都做了独立的 Hi-C？如果只有 1 个 clone，如何排除 clone-specific 差异）；
- 差异 loop calling 的统计方法（diffHiC、Hi-C loop comparison、还是自定义方法？p 值阈值是多少）；
- "enhanced" 和 "weakened" 的定量定义（contact frequency 变化多少倍才被定义为 enhanced/weakened）。

## ChIP-seq 分析的 spike-in 归一化方法

文中使用 spike-in normalized ChIP-seq 比较 WT_CTCF 和 MUT_CTCF 的 CTCF 结合。这是正确的方法（避免因细胞间 CTCF 蛋白总量差异导致的误导）。但文中没有报告 spike-in 的来源（如 Drosophila S2 细胞）和 spike-in DNA 的加入比例，也没有说明 spike-in DNA 是否与 CTCF 一起经过了 IP 步骤。

## 无法核实清单

- LC–MS/MS 是否鉴定到 CTCF 除 T668 外的其他 O-GlcNAc 位点；
- MUT_CTCF (T668A) 的 RL2 信号减弱百分比；
- Hi-C 的独立重复次数和分辨率；
- 差异 loop domains calling 的统计阈值；
- spike-in 归一化的具体参数。

**归属仅到院系/医院级**。本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

DeepSeek
