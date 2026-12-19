# M2b 巨噬细胞外泌体减轻 DSS 诱导的结肠炎（*Frontiers in Immunology*，2019）
证据基础：全文（*Frontiers in Immunology*，2019；DOI: 10.3389/fimmu.2019.02346）

## 第一遍：研究方法与统计

### 十组各六只，检验却只朝一个方向做

Methods 的 "Statistical Analyses" 只写了一句 "One-way analysis of variance (ANOVA), followed by the Dunnett's post hoc test were used to analyze the various groups"。Dunnett 检验的适用前提是"多个处理组对一个对照组的比较"，本文若以 DSS + PBS 为参照，它能回答的只有"各处理是否优于未处理的结肠炎"，回答不了"IL-1β-exo 是否优于 IL-13-exo"。而 Results 反复写 "lower than those in groups treated with the exosomes of other macrophage phenotypes and macrophage cells"，Table 5 也把十个组的均值并排列出，读者需要的是处理组之间的两两比较。以论文自报的检验方法，这张表里最关键的排序结论没有被检验过。Table 5 每组 n = 6，十组共 60 只小鼠，正文没有样本量依据、没有随机化方法、没有剔除标准。

### 剂量写成 "50 mg per mouse"，颗粒数一次没出现

"Exosomes purified from different macrophage phenotypes (M0, M2a, M2b, and M2c) were administered via i.p. injection (50 mg per mouse) from days 1 to 8"。50 mg 的蛋白当量在单只小鼠身上不具备可行性，这几乎必然是把 µg 误写为 mg；但读者无法据此还原真实剂量，也就无法估计剂量-反应关系。更实质的问题是：全文没有任何一处给出外泌体的颗粒数（NanoSight 只给了 "a peak of 72 nm" 的粒径分布），也没有给出颗粒数与蛋白量的比值。四种极化的巨噬细胞产出的囊泡量不同，若按等蛋白量给药，各组的实际囊泡数可能相差数倍，"M2b 更有效"就可能只是"M2b 组囊泡更多"。

### Table 5 的均值与文中两个 P 值算不通

Treg 一节写 M2b 外泌体组为 "12.7 ± 0.7%; P < 0.05"，M2c 外泌体组为 "13.5 ± 3%; P < 0.001"，对照均为 DSS + PBS 的 "9.3 ± 1%"。Methods 声明数据以 mean ± SEM 表示，n = 6。按 SEM 计算，M2b 组与对照的差值 3.4、差值标准误约 1.22，t ≈ 2.8，对应 P 约 0.02；M2c 组差值 4.2、差值标准误约 3.2，t ≈ 1.3，对应 P 约 0.2。也就是说，离散度更大的 M2c 组不可能给出比 M2b 组更小的 P 值。若把 ± 读作 SD，两组分别给出约 P < 0.001 与 P ≈ 0.008，排序同样与原文相反。两种读法都无法复现文中标注的显著性，这一处需要作者给出原始数据与所用的确切检验。

### 外泌体鉴定停在三个阳性标志上

"Exosomes were isolated ... using an exosome isolation kit (Invitrogen)"，属聚合物沉淀法，会共沉淀蛋白聚集体与非囊泡颗粒。鉴定只做了负染电镜形态、"CD63, CD9, and CD81" 三个阳性标志与 NanoSight 粒径，没有阴性标志（如 calnexin、GM130），没有蛋白酶 K 保护试验，也没有报告电镜视野中的颗粒计数。对一篇以腹腔注射囊泡为干预手段、终点是免疫指标的研究，还有一项缺席更关键：细菌内毒素。腹腔注射的微量 LPS 足以改变 DSS 结肠炎的炎症水平，而全文没有测内毒素含量，也没有做多黏菌素 B 或 TLR4 缺陷小鼠的对照。

### 给药窗与造模窗完全重叠，这是预防不是治疗

"DSS ... to mice over 8 days (days 1–8)"，而外泌体 "from days 1 to 8" 同步给予，细胞组只在 "day 1" 给一次。摘要与讨论使用的是 "treatment"、"therapeutic potential" 一类措辞，但设计上干预与造模同时开始，测到的是"能否减轻正在形成的炎症"，不是"能否逆转已成立的炎症"。全文没有治疗性给药（如 d3–d8 才开始）、没有停药后的恢复观察、没有慢性 DSS 循环模型，因此无法判断效应是否依赖早期干预时点。

### Treg 只报了比例，摘要写成了数目

Methods 写 "The numbers of Tregs in the spleens were quantified and expressed as percentages of the CD3e+ CD4+ CD25+ Foxp3+ cell population"，Results 与 Figure 5 报的也是百分比（9.3%、12.7%、13.5%），摘要却写 "The number of regulatory T (Treg) cells in the spleens of mice with colitis ... increased"。比例升高与数目增加在脾脏细胞总数变化时并不等价，而 DSS 结肠炎伴随脾脏增大，这一点恰恰需要细胞绝对数才能排除。此外 Treg 取的是脾脏，不是结肠固有层，而干预声称的作用部位在结肠。

### 无法核实（需补充材料）

- 外泌体的实际给药剂量单位与每只小鼠的颗粒数；
- 四种极化巨噬细胞的表型鉴定（Arg1、iNOS、Mrc1、IL-10 等）与囊泡产量；
- 外泌体制剂的内毒素含量与无菌检测；
- Table 5 各组的 SD 或 SEM、确切 P 值与所用比较结构；
- 每组 6 只的样本量依据、随机化与造模前的分层；
- 是否设有去囊泡上清、热灭活外泌体或空白载体对照；
- 结肠固有层 Treg 的流式结果与脾脏细胞绝对数；
- 治疗性给药窗口、慢性 DSS 模型与停药后恢复的数据；
- 血清 IL-4 蛋白水平（全文只测了结肠组织的 mRNA、蛋白与免疫组化）。

DeepSeek
