# PID 38472195 · 研究方法与统计

## 因果论证链条的关键环节缺失

本文声称"激肽释放酶抑制素（Kallistatin）在肝癌患者血清中升高，且 Kallistatin 促进肝癌细胞增殖、迁移和干性，通过激活 Wnt/β-catenin 通路"。这个因果链有三个环节存在证据缺口：

**环节一：临床血清中 Kallistatin 升高是肝癌的"因"还是"果"？**

文中报告了 127 例肝癌患者 vs. 50 例健康对照的血清 Kallistatin 水平——肝癌组显著高于对照组。但这是横断面观察，无法区分"Kallistatin 升高导致了肝癌"还是"肝癌生长过程中诱导了 Kallistatin 升高"。文中在讨论中承认"it remains unclear whether Kallistatin is a cause or consequence of HCC progression"，但在摘要和结论中又说"Elevated Kallistatin promotes the occurrence and progression of hepatocellular carcinoma"——后者的措辞暗示了因果方向，但实际证据只是相关性。

**环节二：Kallistatin 激活 Wnt/β-catenin 的直接机制不明**

文中报告"rhKallistatin 处理后 β-catenin 核转位增加、TCF/LEF 报告基因活性升高"，且 Kallistatin 处理 + Wnt 抑制剂 ICG-001 后增殖效应被抑制。但 Kallistatin 是一个分泌蛋白——它如何被肝癌细胞摄取、通过哪个受体/通道进入细胞、又是如何激活 Wnt 通路的？这三个关键步骤完全没有被探索。如果 Kallistatin 的作用机制不明，那么"Kallistatin 是 Wnt/β-catenin 通路的上游激活因子"这一结论就只是相关性层面的推断。

**环节三：体内功能证据不充分**

文中构建了 Kallistatin 过表达的肝癌细胞系（HCCLM3-KS）和敲低系（Hep3B-shKS），并在裸鼠皮下种植瘤中观察到过表达促进、敲低抑制。但这里有两个问题：（1）只使用了皮下种植瘤模型——HCC 的原发肿瘤生长环境（纤维化肝、免疫抑制微环境）与裸鼠皮下差异很大；（2）没有在免疫健全的小鼠模型中做验证——裸鼠没有 T 细胞，而 Kallistatin 已知具有免疫调节作用，这可能是它影响肿瘤的另一个途径。

## 统计方法的局限性

### qPCR 和 Western Blot 的半定量性质

全文 Kallistatin 表达的定量完全依赖 qPCR 和 WB 的相对密度（以 GAPDH 为内参）。qPCR 没有做标准曲线，无法报告绝对拷贝数；WB 的密度定量依赖 ImageJ 的手动框选，精度有限。如果要用 Kallistatin 作为诊断标志物，绝对定量才是金标准。文中在临床部分用了 ELISA，这是正确的，但没有报告 ELISA 试剂盒的灵敏度、特异性和批间差异。

### 统计检验的一致性

文中动物实验使用"one-way ANOVA followed by Tukey's post hoc test"，细胞实验使用"two-tailed Student's t-test"——这是合适的。但临床部分血清 Kallistatin 水平的比较使用了独立样本 t 检验，文中没有说明数据是否满足正态假设。如果 Kallistatin 的血清水平呈偏态分布（常见于肿瘤标志物），Mann–Whitney U 检验更合适。

## 无法核实清单

- ELISA 试剂盒的制造商、型号、灵敏度、批间差异；
- 细胞实验使用的 rhKallistatin 的来源、纯度、内毒素水平；
- HCCLM3-KS 和 Hep3B-shKS 细胞系的 Kallistatin 表达水平相对于对照的倍数；
- 皮下种植瘤模型中 Kallistatin 是否真的被分泌到肿瘤微环境；
- Wnt/β-catenin 通路的激活是否做了 Wnt3a 中和抗体的对照实验。

DeepSeek
