# 青蒿琥酯通过 lncRNA TUG1/miR-145-5p/HOXA5 轴调控乳腺癌细胞恶性进展（*PLOS ONE*，2025）
证据基础：全文（*PLOS ONE*，2025；20(8): e0329490；DOI: 10.1371/journal.pone.0329490）

## 第一遍：研究方法与统计

### 体外实验无动物验证，"临床潜力"论断缺乏支撑

摘要和结论末尾都写了"highlighting its potential as a promising therapeutic candidate for future clinical trials in cancer therapy"。但全文所有实验都是 MCF7、HCC1395 和 MCF10A 三种细胞系上的体外实验——没有 xenograft、没有类器官、没有患者来源原代细胞。2025 年的研究对"临床潜力"这个词的使用应该非常谨慎——青蒿琥酯作为 FDA 批准的抗疟药，其对乳腺癌的体外抑制作用已有大量报道（Introduction 引用了 [11]-[15] 等多篇），本文的增量贡献主要是提出了 TUG1/miR-145-5p/HOXA5 这条新的分子轴。

在没有动物验证的情况下，"therapeutic candidate for future clinical trials"这句话是站不住脚的。临床候选药物需要在至少两个独立的体内模型中验证抗肿瘤效果，且需要有基本的药代/毒理学数据。

### 青蒿琥酯浓度远高于临床血浆浓度，体外效应可能是非生理剂量

作者在 MTT 实验中选了 30、120、480 μmol/L 三个浓度。青蒿琥酯在人体内的血浆 Cmax 大约是 1-10 μmol/L（WHO 推荐的抗疟剂量 2 mg/kg 静脉注射后 Cmax 约 5 μmol/L）。30 μmol/L 已经是临床 Cmax 的 3-30 倍，120 μmol/L 是 12-120 倍，480 μmol/L 是 48-480 倍。

如此高的浓度在体外可能触发非特异性效应——青蒿琥酯已知是溶血性的、会触发 DNA 损伤，高浓度下观察到的"细胞增殖抑制"可能是这些非特异性毒性而非特定分子通路调控的结果。作者没有报告在接近临床血浆浓度（例如 0.5、1、2、5 μmol/L）下是否能观察到同样的效应——如果低浓度下没有效应，那"therapeutic potential"就大打折扣。

### ceRNA 机制验证不完整，缺少 rescue 实验

这篇论文的核心是"TUG1 作为 ceRNA 吸附 miR-145-5p，解除对 HOXA5 的抑制，青蒿琥酯下调 TUG1 → miR-145-5p 上调 → HOXA5 下调 → WNT/β-catenin 抑制 → 细胞增殖受阻"。完整的 ceRNA 验证链条应该包括：

（1）双荧光素酶报告实验验证 miR-145-5p 与 TUG1 和 HOXA5 的直接结合（作者提到了"dual-luciferase reporter assay"，但正文只写了"miR-145-5 p's ability to target HOXA5 (c = 0.1619)"，这是 RNAInter 的预测值，不是实验验证）；
（2）TUG1 overexpression 能否逆转青蒿琥酯对细胞增殖的抑制（rescue 实验）；
（3）miR-145-5p mimic 能否模拟青蒿琥酯的效应、anti-miR-145-5p 能否逆转 TUG1 overexpression 的效应；
（4）HOXA5 overexpression 能否在青蒿琥酯处理的细胞中恢复增殖能力。

正文只展示了青蒿琥酯处理后 TUG1 下调、miR-145-5p 上调、HOXA5 下调的相关性，没有任何 rescue 实验来建立因果链。

### WNT/β-catenin 与 TUG1/miR-145-5p/HOXA5 的关系未明确

摘要说 HOXA5 下调伴随"WNT, β-catenin, Fizz1, and Arg-1"下调，"implicating the involvement of the WNT/β-catenin signaling pathway"。但：

（1）HOXA5 与 WNT/β-catenin 的关系是平行的还是串联的？是 HOXA5 直接调控 WNT 转录，还是 WNT 调控 HOXA5，还是两者都被 miR-145-5p 调控？正文没有做任何实验来厘清这条信号流；
（2）"Arg-1"与 WNT 的关系是什么？Arg-1（精氨酸酶 1）通常与肿瘤免疫微环境和 M2 巨噬细胞相关，不是经典的 WNT 通路靶基因；
（3）Fizz1（Resistin-like molecule alpha）也不是经典的 WNT 靶基因。

作者把几个不同通路的基因放在一起说"implicating WNT"，逻辑不清晰。

### 三种细胞系中 MCF10A 的使用

MCF10A 是正常乳腺上皮细胞系，作为"正常对照"使用。但作者没有报告青蒿琥酯在 MCF10A 上的毒性——如果 120 μmol/L 对 MCF10A 也导致 40% 的生长抑制，那"特异性抗癌"的说法就不成立。Methods 里说用了 MCF10A "served as a normal reference"，但 Results 里没有展示 MCF10A 的 CCK-8 数据——只展示了 MCF7 和 HCC1395。

### Western blot 与 qPCR 的可复现性

Methods 列了 Table 1 的引物序列（qPCR）和抗体来源（WB），但：

（1）抗体只给了品牌和名称，没有货号；
（2）没有报告 WB 的 n=几次独立重复；
（3）没有展示原始 WB 凝胶图，只给了"normalized to GAPDH"的柱状图；
（4）Artesunate 的来源（GLPBIO）和批次号（Batch No: 1）是明确的——这点比很多中药论文做得好。

### 无法核实（需补充材料）

接近临床血浆浓度（0.5-5 μmol/L）下青蒿琥酯是否仍有抑制效应；ceRNA 机制的 rescue 实验（TUG1 overexpression 能否逆转青蒿琥酯效应）；双荧光素酶报告实验的原始数据；HOXA5 与 WNT/β-catenin 的关系厘清（Co-IP 或 ChIP）；MCF10A 在各浓度下的存活率；原始 WB 凝胶图与 n 值；WB 抗体的货号；动物实验或类器官验证——正文均未提供，本批判无法核实。

DeepSeek
