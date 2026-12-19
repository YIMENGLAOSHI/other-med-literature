# 肠道菌群调控日本血吸虫感染小鼠的肠道病理损伤（*Frontiers in Medicine*，2020）
证据基础：全文（*Frontiers in Medicine*，2020；DOI: 10.3389/fmed.2020.588928，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 全文没有出现过小鼠总数，图注一律不写 n

方法一节先写"Mice were randomly divided into two groups (n = 5 per group)"，紧接着又写"mice were divided randomly into four groups (n = 4–5 per group)"；共居实验再写"normal mice and mice infected with 15 cercariae each were housed in one cage or housed separately beginning on the first day of infection (n = 4–5 per group)"。三处 n 分别是 5、4–5、4–5，但全文没有交代一共买了多少只鼠、三批实验是否共用同一批动物、每只鼠在哪个实验里被用掉。Fig 1 到 Fig 7 的七张图注里没有一处写 n，也没有一处写误差棒代表什么。对一个以病理面积、细胞因子阳性面积为终点的研究，缺 n 意味着读者无法判断一次"p < 0.05"背后是 4 只还是 10 只，也无法估算效应量。

### alpha 多样性的方向在正文里自相矛盾

`Changes in the Gut Microbiota in S. japonicum Infected Mice` 一节的原话是"The average OTU numbers were 372 and 302 in nromal group and infected group, respectively. For alpha diversity analysis, Shannon index (3.67) and ACE index (344.11) in the infected group were higher than those in normal group"，随后一句总结"All the data indicated that the diversity of the gut microbiota was reduced in mice with S. japonicum infection compared to normal mice"。前三项里 OTU 数是感染组更低（302 对 372），Shannon 与 ACE 却是感染组更高（3.67 与 344.11），三项指标方向不一致，而结论只取了"降低"这一侧。这不是表述疏忽：Shannon 与 ACE 升高而 OTU 数降低，在菌群研究里是一个有意义的格局（少数类群极度扩张、稀有种减少），本应作为结果讨论；把它压成"多样性降低"，再用"Bacteroides 从 3.04% 升到 23.8%"来解释，等于用一个方向的叙述掩盖了另一个方向的数字。

### 共居实验每个条件只有一个笼子，笼效应与处理完全混杂

`Mice, Infection, Antibiotic Treatment, and Cohousing Experiments` 写"For the cohousing experiment, normal mice and mice infected with 15 cercariae each were housed in one cage or housed separately beginning on the first day of infection (n = 4–5 per group)"。"housed in one cage"这一表述意味着每个实验条件只有一个笼子：同笼饲养组是一笼，分开饲养组是若干笼。在没有重复笼的情况下，笼内的微环境（位置、光照、垫料、笼内社会等级、微生物气溶胶）与"是否共居"这一处理完全共线，统计上无法把处理效应与笼效应分开。这是动物实验设计里公认的陷阱，尤其在以菌群为中介的实验里：不同笼子的菌群本来就不同。要解决只需每个条件设 3 个以上独立笼、每笼 2–3 只，把笼作为随机效应；本文的 n = 4–5 是单笼内的个体数，不是独立重复数。

### 抗生素不是一个"只去掉菌群"的干预

方法给出的组合是"0.2 g/l ampicillin, 0.2 g/l metronidazole, 0.1 g/l vancomycin, and 0.2 g/l neomycin"，从感染第一天起给药、持续 7 周。这个组合确实能大幅耗竭菌群（Fig 2A 的 OTU 数下降，p < 0.001），但抗生素同时是免疫调节剂：万古霉素与甲硝唑会改变肠道 T 细胞亚群与固有免疫的基线，氨苄西林会改变肠道屏障通透性。本文没有无菌鼠或悉生鼠作为对照，也没有"抗生素 + 菌群回补"的组，因此"病理减轻"这一结果既可能来自菌群缺失，也可能来自抗生素对宿主免疫的直接作用。作者在讨论里用"the remission of intestinal histopathological injuries was majorly caused by changes in the gut microbiota rather than by direct killing of the worms or reductions in egg excretion"来排除后两条替代解释——这一步做得对，因为虫负荷与产卵量确实没有变化；但"抗生素对宿主的直接作用"这一条始终没有被排除。

### IL-10 的 qPCR 引物正反向序列完全相同

`Real-Time qPCR Detection` 一节列出的引物中，IL-10 那一对是"IL-10 (forward 5′-GGAAGACAATAACTGCACCCACT-3′ and reverse 5′-GGAAGACAATAACTGCACCCACT-3′)"——正向与反向引物是同一段 23 个碱基的序列。一对完全相同的引物在同一个反应里无法形成有方向性的扩增子，标准 qPCR 条件下不会产生特异性产物。而 IL-10 恰恰是本文两个核心结论之一（"Production of IL-10 (p < 0.01) and TGF-β (p < 0.05) was increased in the intestines"）所依赖的基因。Fig 4C 与 Fig 7C 报告了 IL-10 的 mRNA 结果，如果这对引物是照实现用的，那么这两组数据无法成立；如果是排印错误，那么正文报告的 IL-10 mRNA 变化缺少可核对的引物信息，读者无法重复。

### 鸡蛋计数把同一管匀浆数了六次，当成六个观测

`Determination of Worm Length, Worm Burden, and Egg Burden` 写"the eggs in 10 μl of the resulting suspension were counted under a microscope; counting was repeated six times for each sample"。同一份组织匀浆、同一支吸管、同一个 10 μl 取样体积重复六次，得到的是同一份样本内部的抽样误差，不是六个独立样本；把它当作重复来计算组间差异，会低估生物学变异。正确做法是每只鼠一份匀浆、每份匀浆只取一次（或取多次的均值作为该鼠的单一观测），再以鼠为统计单位。

### 统计方法与终点数量不匹配

`Statistical Analysis` 只写"independent-sample t-tests"与"one-way ANOVA followed by least significant difference (LSD) or Kruskal-Wallis H tests"。四点缺失：一是没有说明何时用参数检验、何时用非参数检验；二是 Kruskal-Wallis 之后没有给事后检验方法（LSD 只能配 ANOVA）；三是没有对多终点做任何校正，而本文至少有五组细胞因子 × 两个组织 × 两套实验（抗生素、共居），加上病理面积、ALT、AST、虫数、虫长、产卵量，比较次数在三十次以上；四是没有给出效应量与置信区间。

### 无法核实（需补充材料）

每组实际动物数与总购鼠数；共居实验的笼数与每笼只数；病理与免疫组化定量的判读者与盲法；IL-10 引物的真实序列；qPCR 的扩增效率与熔解曲线；测序数据的登录号；无菌鼠或菌群回补对照；ALT/AST 的检测批次。以上信息在正文与可见补充材料中均未给出。

DeepSeek
