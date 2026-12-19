# PEDF 通过抑制淋巴管生成阻断鼻咽癌淋巴转移（*Cell Death & Disease*，2021）
证据基础：全文（*Cell Death & Disease*，2021；DOI: 10.1038/s41419-021-03583-1）

## 第二遍：证据强度、偏倚与结论边界

### "PEDF 是第一个被发现的 endogenous lymphangiogenesis inhibitor"的宣称需要更严格的文献核查

Discussion 中写"It proves for the first time that PEDF is also a potent endogenous lymphangiogenesis inhibitor"。但作者自己在 Introduction 里列出的 endogenous lymphangiogenesis inhibitors 包括 endostatin、TSP-1、sVEGFR-2、kallistatin、MMP——而 Introduction 里没有提到 PEDF。问题在于：之前有没有人做过 PEDF 与 lymphangiogenesis 的研究？如果有，作者的"first time"就不准确；如果没有，需要引用系统性的 lymphangiogenesis inhibitor 综述来确认 PEDF 确实是首次被发现。文中引用了"previous studies have shown that the function of PEDF mainly includes anti-angiogenesis, neuroprotection, and regulating lipid metabolism, but no one has studied its relationship with lymphangiogenesis and lymphatic metastasis in tumors"——这个"No one"的判定是否经过了系统性文献检索？

### 患者样本量 22 例 NPC vs 27 例对照的相关性分析统计功效极低

Figure 1 的 tissue microarray 包含 22 例 NPC 和 27 例对照（papilloma + polyp + hyperplasia + inflammation），用 Spearman rank correlation 分析 PEDF 与 LVD 的相关性，得到 r = -0.3269。在 n=22 的 NPC 组中，r = -0.33 的相关性只有约 40% 的统计功效能检测到，意味着有 60% 的概率犯 Type II error——真实存在相关性但未被检测到。但作者在正文里没有报告这个样本量的统计功效，只报告了 p 值（文中没具体写多少，只写 p<0.05），读者无法判断 r = -0.33 是否可靠。

### 动物模型使用 foot-pad 接种 S18 细胞而非原位 NPC 细胞系

动物模型使用 S18 细胞（NPC 细胞系）足垫接种，观察 popliteal lymph node metastasis。但 S18 细胞系的来源——是否来自 NPC 患者？是否保留了鼻咽癌细胞的淋巴转移特性？是否在足垫微环境中能模拟 NPC 的淋巴管生成？这些都没有被讨论。更关键的是，作者使用的 popliteal lymph node metastasis 模型是常用的肿瘤淋巴转移模型，但这个模型是否真的能模拟 NPC 的颈部淋巴转移路径——从鼻咽部到颈部淋巴结是通过颈部淋巴管，而不是通过足垫→腘窝淋巴结这个完全不同的淋巴路径。

### NF-κB 通路是通用调控路径而非 VEGF-C 特异性通路

作者展示了 PEDF 抑制 IKK/IκB/NF-κB 通路、下调 p-P65 核转位、进而下调 VEGF-C 的实验结果（Figure 6）。但 NF-κB 是一个极其广泛的转录调控因子，调控至少 1000 个以上基因的表达——PEDF 通过 NF-κB 调控 VEGF-C 的发现同时意味着 PEDF 可能通过同一通路调控其他数百个基因，这些基因中可能也有促进或抑制淋巴管生成的因子。文中只测了 VEGF-C，没有测其他 NF-κB 调控的淋巴管相关基因（如 FGF-2、HGF、PDGF-A、IGF）——因此 PEDF 对淋巴管生成的"直接作用"可能比文中报告的更复杂，而不仅仅是"通过 VEGF-C"。

### PEDF 下调对 5-year survival 无显著性影响，文中解释"可能因 positive PEDF 比例低"

Discussion 中作者承认"There was no significant correlation between PEDF and patient outcomes in 5-years survival. It may be due to the low proportion of patients with positive PEDF expression (only 8.9%) and the high rate of 5-years survival in NPC patients (69.0%)"。这个诚实的解释恰恰暴露了 168 例患者样本量的不足——如果 PEDF 阳性只有 15 例、且 NPC 患者 5 年生存率高达 69%，那么要检测到 PEDF 对生存的真实影响需要至少 200 例以上的阳性患者样本，而不是 15 例。文中没有报告这个 post-hoc power 分析，也没有承认生存分析的结果"neutral"实际上是数据不足的表现而非 PEDF 对生存真的无影响。

### 无法核实（需补充材料）

"PEDF 是第一个 lymphangiogenesis inhibitor"这一宣称的系统性文献依据；22 例 NPC 样本的 Spearman correlation 统计功效分析；NF-κB 通路中除 VEGF-C 外其他被 PEDF 调控的淋巴管相关基因的检测结果；S18 细胞系的具体生物学特征（转移部位、EMT 状态、EBV 状态）和 foot-pad 模型与 NPC 颈部淋巴转移的关联性论证；168 例患者 5-year survival 分析的 post-hoc power 计算；患者样本是否排除了其他影响 LVD 和 PEDF 的混杂因素（如 HPV 状态、EBV 病毒载量、治疗方案）——这些决定结论能否推广的关键信息，正文均未提供，本批判无法核实。

DeepSeek
