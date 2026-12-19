# 靶向细胞因子样蛋白 FAM3D 可降低高血压状态下的血压（*Cell Reports Medicine*，2023）
证据基础：全文（*Cell Reports Medicine*，2023；DOI: 10.1016/j.xcrm.2023.101072）

## 第二遍：证据强度、偏倚与结论边界

### 横断面设计给不出“危险因素”

讨论第一节写 “Circulating FAM3D may be an independent risk factor for hypertension populations, as supported by the multivariable conditional logistic regression analysis”。但这项人群研究的材料是 2011 年 12 月至 2012 年 4 月一次基线调查的血浆，结局是同一时点的高血压状态，没有随访、没有新发病例。病例对照能算的是“现患与暴露的关联强度”，不能算风险。更要紧的是反向因果没有被排除：高血压本身造成内皮损伤与慢性炎症，而 FAM3D 正是在内皮细胞中被诱导表达的（本文自己的数据：AngII 灌注 1 天即可在主动脉内膜检出升高）。因此“FAM3D 高 → 血压高”与“血压高（或内皮受损）→ FAM3D 高”在横断面数据里完全等价。

### 分布重叠决定了它不可能是判别指标

病例组中位数 7.27 ng/mL（IQR 5.33–10.70），对照组 5.54 ng/mL（IQR 4.51–7.15）。两条分布重叠了大半，最高三分位（≥7.89 ng/mL）的 OR 7.34 看似惊人，但这是把连续变量切成极端组之后的必然放大：切点越靠尾端，组间对比越尖锐。若把 FAM3D 当作潜在的生物标志物来评价，需要的是 ROC 曲线、AUC 与在既定阈值下的敏感度/特异度，本文一个都没有。摘要的 “positively associated with odds of hypertension” 在统计上成立，在临床上则是一句没有判别力的话。

### 两条通路在数据里没有被分开

FAM3D 的既有功能是经 FPR1/FPR2 招募单核细胞与中性粒细胞（作者前作，本文引言亦如此定位），本文也报告 FAM3D 缺失使主动脉 CD45+ 细胞浸润减少（Fig 2I）。于是“内皮自分泌 FAM3D → 内皮细胞 eNOS 解偶联”与“内皮 FAM3D → 白细胞招募 → 血管炎症 → 血压升高”这两条路径在本文数据中同时被支持，却没有被拆开。AAV9-Tie2 敲低只能说明 FAM3D 的来源是内皮，不能说明下游走的是内皮细胞内通路还是免疫细胞。要拆开，至少需要在内皮特异性 FPR1/FPR2 缺失的条件下重复，或在缺少白细胞招募的条件下观察解偶联是否仍然发生。

### 受体层面的证据只有一把药理学剪刀

支持 FPR1/FPR2 的证据是：CsH（1 μmol/L）与 WRW4（1 μmol/L）预处理 2 小时后，FAM3D 诱导的 eNOS 单体化与 NO 下降被抑制（Fig 5A、5B），ROS 升高同样被抑制（Fig 5D）。全部是单一浓度的拮抗剂实验。没有剂量-反应，没有 FPR1 或 FPR2 的敲低/敲除，没有受体与配体的结合测定，也没有在体水平的受体阻断。CsH 与 WRW4 都不是高选择性工具化合物，单一浓度下的“抑制”可能来自脱靶或细胞毒性。因此“through FPR1- and FPR2-mediated oxidative stress”这句应降级为“可被 FPR1/FPR2 拮抗剂阻断”。

### BH4 这条机制是推断出来的，没有测

讨论把机制收束为“oxidative stress-induced BH4 depletion might mediate the effect of FAM3D on eNOS uncoupling”。支撑它的是三件事：外源 BH4 能逆转 FAM3D 造成的 NO 下降；ROS 清除剂 NAC 与 NADPH 氧化酶抑制剂 apocynin 能逆转单体化；DAHP（抑制 BH4 合成）取消了 FAM3D 缺失的保护。三件事都与 BH4 相容，但没有一件直接测了 BH4：全文没有 BH4 含量的测定，没有 BH2/BH4 比值，也没有测 eNOS 的 S-谷胱甘肽化或 L-精氨酸水平——而讨论自己列出了这三条并行的解偶联机制。用“might”是对的，但正文其余各处（包括摘要的 “FAM3D directly causes eNOS uncoupling”）用的是肯定语气。

### 血压是唯一终点，硬终点全缺

三个模型的读数都是收缩压/舒张压/平均动脉压，加上脉搏波速度、主动脉外膜胶原、主动脉 CD45+ 比例。没有任何一个实验观察心脏肥厚、肾功能、尿蛋白、血管事件或生存。对一种被提议作为“降压靶点”的分子，这是必要的早期工作，但摘要与讨论把它写成 “markedly ameliorates hypertension” 与 “promising therapeutic strategy”，读者会自然联想到临床获益，而本文的数据只到血压读数与内皮功能。

### 抗体的转化距离

6D7 是小鼠抗小鼠 FAM3D 的中和抗体，剂量 100 μg/30 g（约 3.3 mg/kg），在两种模型中给药期间未测血药浓度、未测靶点占据、未测抗药抗体。作者在局限性中自己写了 “humanization of mouse FAM3D-neutralizing antibodies is required to be accomplished before attempting to translate into human hypertension”，这句话是诚实的，但它与摘要 “may be a potential therapeutic target” 之间的落差应该由摘要来承担，而不是只在最后一节交代。

### 人体那一端完全没有闭合

作者自陈 “whether FAM3D correlates with endothelial function in patients with hypertension has not been explored”。这意味着整条链在人体上只有第一环（血浆水平与高血压相关）与最后一环（血压读数），中间“FAM3D → eNOS 解偶联 → 内皮功能 → 血压”全部来自小鼠与细胞。讨论用 “FAM3D directly caused endothelial dysfunction in human ECs in vitro and hypertensive mice in vivo” 把两端缝在一起，缝线是体外的人源细胞，不是人的血管。

### 无法核实（需补充材料）

是否做过 BH4 含量或 BH2/BH4 比值的测定；FPR1/FPR2 在 HUVEC 中的表达验证与敲低实验；CsH 与 WRW4 的剂量-反应曲线；6D7 的血药浓度与靶点占据；DOCA 与 SHR 模型中的 eNOS 单体化数据；FAM3D 在人体与小鼠中的分子量形式（是否有多聚体或剪切体）；血浆 FAM3D 与炎症指标（CRP、IL-6）的相关性——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
