# 青蒿琥酯通过 lncRNA TUG1/miR-145-5p/HOXA5 轴调控乳腺癌细胞恶性进展（*PLOS ONE*，2025）
证据基础：全文（*PLOS ONE*，2025；20(8): e0329490；DOI: 10.1371/journal.pone.0329490）

## 第二遍：证据强度与结论边界

### "therapeutic candidate for future clinical trials"的论断远超数据支撑

青蒿琥酯是 FDA 2020 年批准的抗疟药，其在乳腺癌中的体外抑制效应已有大量文献（Introduction 引用了 [15] 中 MCF7 和 MDA-MB-231 的 CCK-8 结果）。本文在三种细胞系上重复了类似观察，增量贡献主要是提出了 TUG1/miR-145-5p/HOXA5 这条新的分子轴，并用 Western blot 观察到 WNT/β-catenin 靶基因的变化。

但"future clinical trials"这个临床化暗示需要的证据链条包括：（a）至少两种体内模型的抗肿瘤效果；（b）药代动力学和毒理学的初步数据；（c）临床血浆浓度下的体外有效浓度匹配。本文三个条件都不满足——全是体外细胞实验，没有动物，浓度远高于临床 Cmax（30-480 vs 1-10 μmol/L）。这种措辞在 2025 年的论文中是典型的"临床化过度"——审稿人应该会要求修改。

### ceRNA 机制是相关性推断，缺乏直接证据

lncRNA TUG1 作为 miR-145-5p 的海绵、进而调控 HOXA5 表达——这条逻辑链条的关键环节都没有实验验证：

（1）miR-145-5p 与 HOXA5 的结合：Introduction 引用"RNAinter (c = 0.1619)"作为预测值，这个 c 值是 RNAInter 数据库的一个置信度参数，但正文没有展示自己做的双荧光素酶报告实验结果——如果只是数据库预测，那 binding 的实验证明是缺失的；
（2）miR-145-5p 与 TUG1 的结合：同样没有实验验证；
（3）TUG1 → miR-145-5p → HOXA5 的因果关系：只展示了青蒿琥酯处理后三者的方向相关性（TUG1↓ → miR-145-5p↑ → HOXA5↓），没有做 rescue 实验（敲低 TUG1 + 过表达 HOXA5 能否逆转青蒿琥酯的效应）。

ceRNA 假说在 lncRNA 研究中非常常见，但严格验证需要至少一个 rescue 实验。本文缺失这一步，整个机制就停留在"假说"阶段。

### HOXA5-WNT 的关系混乱

摘要里说 HOXA5 下调伴随 WNT/β-catenin 靶基因下调，但 Arg-1 和 Fizz1 都不是经典的 WNT 通路靶基因——Arg-1 是 M2 巨噬细胞标志物，Fizz1 是 IL-4/IL-13 诱导的分泌蛋白。把这三个（HOXA5、WNT靶基因、Arg-1、Fizz1）放在一起说"implicating WNT/β-catenin"，逻辑上混乱。

更关键的是：HOXA5 与 WNT/β-catenin 的调控方向到底是什么？是 HOXA5 作为转录因子直接激活 WNT 靶基因，还是 WNT 调控 HOXA5 表达？正文没有做任何实验（ChIP、luciferase assay 或 WNT 抑制剂）来厘清这一点，只是凭推测说 HOXA5 在上游。

### 体外结果在体内的可推广性存疑

青蒿琥酯在细胞系中的 IC₅₀ 通常在 10-100 μmol/L 范围（因细胞系而异），但体内血浆 Cmax 只有 1-10 μmol/L。如果要让体内达到体外有效浓度，需要改变给药方式（纳米载体、脂质体、口服制剂）或联合用药——但正文完全没有讨论这些实际可行性问题。

此外，MCF7 是 ER+ 的 Luminal A 型乳腺癌，HCC1395 是三阴性乳腺癌——两种亚型的治疗靶标不同，但作者没有讨论 TUG1/miR-145-5p/HOXA5 轴在不同亚型中的普遍性。如果这条通路只在特定亚型中有效，那临床推广范围就受到限制。

### 与已发表研究的增量贡献不清晰

Introduction 已经引用了多篇青蒿琥酯在乳腺癌中的研究（[11] GPX4 inhibition、[12] AXL inhibitors、[15] MCF7/MDA-MB-231 IC₅₀），以及 TUG1 作为 miR-145-5p sponge 的研究（[19]-[21]）、HOXA5 与 tamoxifen resistance 的研究（[22]）。但 Discussion 里没有明确讨论本文的增量贡献是什么——是"首次在乳腺癌中把青蒿琥酯、TUG1、miR-145-5p、HOXA5 四个点串起来"还是"首次发现青蒿琥酯可以调控 TUG1"？这个定位决定了论文的新颖性价值。

### 无法核实（需补充材料）

接近临床血浆浓度（≤5 μmol/L）下的 CCK-8/EdU 结果；双荧光素酶报告实验的原始数据；TUG1 overexpression 后细胞表型变化；rescue 实验（TUG1 + HOXA5）的结果；HOXA5 与 WNT 的调控方向厘清；原始 WB 凝胶图；MCF10A 的完整 CCK-8 数据；动物实验或类器官模型的数据；多中心或独立验证的数据——正文均未提供，本批判无法核实。

DeepSeek
