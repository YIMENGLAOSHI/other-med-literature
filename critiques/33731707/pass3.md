# PEDF 通过抑制淋巴管生成阻断鼻咽癌淋巴转移（*Cell Death & Disease*，2021）
证据基础：全文（*Cell Death & Disease*，2021；DOI: 10.1038/s41419-021-03583-1）

## 第三遍：写作、报告规范与可复现性

### 缺少统一的实验重复数和统计报告规范

全文所有体外实验（除 qPCR 写了"assayed in triplicate"）的独立生物重复数（n 值）都没有在正文或图注中报告。动物实验的 n=5 在 Figure 2 图注中出现了一次，但 Methods 里动物实验部分写的是"n = 5"还是其他地方？也没有。统计报告方面，所有图注都写"results are presented as mean ± SD"，但没有：① 具体的 n 值；② effect size（Cohen's d 或 r）；③ 多重比较是否做了校正（Figure 3 同时测了 4 个不同浓度 × 2 个时间点的 CCK8，应该做 two-way ANOVA 而非多个 t 检验）。

### 报告规范未声明

全文未声明遵循任何报告规范（STREGA、ARRIVE、MDAR 等）。动物实验部分只写"approved by the medical ethics committee of Sun Yat-Sen University"，没有写伦理批号。Methods 里的动物实验部分写"All the animal experiments were conducted in accordance with the Guidelines for the Use of Laboratory Animal at Sun Yat-Sen University"——但没有写 ARRIVE checklist 是否随投稿提交。

### 章节结构的小问题

Discussion 里出现了"our results have provided strong evidence"和"the mechanism ... needs further exploration"这两个略显矛盾的表述——一边声称 strong evidence，一边承认关键机制（PEDF 作用于 hLECs 的受体是什么？PEDF 如何下调 NPC 细胞的 VEGF-C 的完整通路？MAPK 通路下游 marker 的具体变化？）还没有明确。这种"strong evidence + needs further exploration"并存的写法在 Cell Death & Disease 上很常见，但削弱了"first time discovery"的力度。

### 图注的一致性

Figure 2 的动物实验图注写"n = 5"，Figure 3 的体外实验图注只写"n = 5"的都没有出现——这意味着 Figure 3 里每个图的 n 读者需要自己去找 Methods 确认，但 Methods 里也没说。这种图注的不一致性影响了阅读体验。

### 伦理声明

Methods 里患者样本部分写"approved by the medical ethics committee of Sun Yat-Sen University"，动物实验部分又单独写了"All the animal experiments were conducted in accordance with..."——但两次都没有给出具体的伦理批号。Frontiers 期刊要求具体伦理批号，Cell Death & Disease 应该同样要求。

### 数据可得性声明缺失

全文没有 Data Availability Statement 部分。Western blot 原始数据、IHC 原始图像、ELISA 原始数值、动物实验的 individual 数据点——这些决定独立复现的 raw data 在哪里存放完全没有说明。

### 无法核实（需补充材料）

所有体外实验的独立生物重复数和统计报告（n 值、effect size、多重比较校正方式）；NF-κB inhibitor/activator rescue 实验的独立重复数；Western blot、IHC、ELISA 的原始数据存放位置；患者样本和动物实验的具体伦理批号；S18、S26、5–8 F、6–10B 四株 NPC 细胞系的来源、EBV 状态、EMT 状态、转移部位；rPEDF 浓度选择的 dose-response 实验数据；NF-κB 对 VEGF-C 转录的 CHIP/luciferase 实验的具体参数——这些决定独立复现能否实现的信息，正文均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中未记录 peer_reviewed 字段。所据文本为出版方 PDF 抽取（含期刊排版页眉 "Luo et al. Cell Death and Disease (2021)12:295" 和 Received 日期未在页眉出现），可确认是最终出版版本（Publication 信息未在全文 PDF 页眉明确给出，但 DOI 指向 2021 年在线发表）。Cell Death & Disease 期刊的同行评审类型为开放评审（Open Peer Review），但正文中未明确声明。全文未提及预印本、勘误、更正或后续版本更新信息。

DeepSeek
