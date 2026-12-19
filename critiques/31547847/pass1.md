# 具有新活性的重组 Sj16 蛋白经 M2 巨噬细胞减轻日本血吸虫诱导的小鼠肝肉芽肿炎症与纤维化（*Parasites & Vectors*，2019）
证据基础：全文（*Parasites & Vectors*，2019；DOI: 10.1186/s13071-019-3697-z，PMC 正文 HTML）

## 第一遍：研究方法与统计

### "Six 8-week-old male BALB/c mice"，而实验需要八十余只

`Animals and drugs` 与 `Parasite infections` 两节都以同一句开头："Six 8-week-old (20–25 g) male Bagg albino (BALB/c) mice were purchased"。但 `Experimental design` 写第一套实验"S. japonicum-infected mice were divided into 12 groups"，每组"Five mice were assigned to each of the above groups"，即 60 只；第二套"divided into 4 groups"，"Six mice were assigned to each group"，即 24 只；再加上分离腹腔巨噬细胞用的正常鼠。合计至少 84 只，而方法声明的采购量是 6 只。这几乎肯定是"Sixty"被写成了"Six"，但它出现在两个小节的开头、各一次，说明这段文字没有被通读。对读者而言，这个数字决定了后文所有 n 的可信度：如果连动物总数都对不上，图注里"4–5 mice per group"与正文"Five mice"之间的差异就更难判断是笔误还是实际操作如此。

### 同一组统计量被配上两个互相矛盾的 P 值

`rSj16 protein and Sj16 peptide alleviate hepatic granuloma` 一节的报告方式是：先给 rSj16 的效应与检验结果"week 6: χ2 = 30.275, df = 3, P < 0.0001; week 8: χ2 = 25.851, df = 3, P < 0.0001; week 10: χ2 = 16.231, df = 3, P = 0.001"，紧接着给 Sj16 肽的效应"week 6: χ2 = 30.275, df = 3, P = 0.001; week 8: χ2 = 25.851, df = 3, P = 0.043; week 10: χ2 = 16.231, df = 3, P = 0.276"。两组的 χ² 与自由度完全相同（30.275、25.851、16.231，df 都是 3），P 值却分别是"< 0.0001 与 0.001""< 0.0001 与 0.043""0.001 与 0.276"。同一个 χ² 在同一个自由度下只能对应一个 P 值，这是统计学上的硬约束。合理的解释是：这些 χ² 是四组总体比较（Kruskal-Wallis）的结果，而两串 P 值其实是各自的事后比较，作者把总体统计量与事后 P 值混排在同一对括号里。无论哪种，读者都无法从文中重建任何一次检验。

### 又一个不可能的 F 与 P 组合

`Combined treatment with PZQ and Sj16 peptide` 一节写"the production of IL-10 (Fig. 4k; F(3, 19) = 5.585, P = 0.005) and IL-4 (Fig. 4j; F(3, 19) = 8.1, P = 0.861) up-regulated after treatment with PZQ + Sj16 peptide"。F(3, 19) = 8.1 对应的 P 值远小于 0.01，不可能是 0.861；而 P = 0.861 对应的 F 应接近 0。同一句还把这个 IL-4 结果写成"up-regulated"，与 P = 0.861 直接矛盾。类似问题出现在 `rSj16 protein and Sj16 peptide alternatively activate M2 macrophages` 一节："upregulated IL-10 ... (rSj16: F(4, 15) = 15.853, P = 0.025; Sj16 peptide: F(4, 15) = 15.853, P = 0.29)"——同一个 F 值再次配出两个 P 值，其中一个还不显著。三处（granuloma、IL-4、IL-10）合起来说明：本文的统计报告不是抄录自动输出，而是手工整理，且未做一致性核对。

### 支撑"效应不依赖杀虫"的关键数据被写成"data not shown"

`rSj16 protein and Sj16 peptide alleviate hepatic granuloma` 一节写"Treatment with either rSj16, Sj16 peptide or GST did not significantly affect the worm burden or egg counts in infected mice (data not shown)"。这句话是全文因果解释的支点：它把"肉芽肿变小"与"虫少了、卵少了"切割开，从而把效应归给宿主免疫调节。这样一条关键阴性结果只以括号存在，读者既看不到虫负荷的均值与离散度，也不知道用的是灌注计数还是别的方法、每组几只。第二套实验里同样的对照换了个形式出现——"there were no significant differences in worm burden or egg counts between the PZQ alone group and the PZQ + Sj16 peptide group (Additional file 2: Table S2, P > 0.05)"——这一处放进了补充表，说明作者知道该报告，只是在第一套实验里省略了。

### 单一剂量、单一给药途径，没有任何剂量-反应

所有处理都是"50 µg/d"连用 7 天（第一套）或 5 周（第二套），rSj16、Sj16 肽、GST 三种蛋白用同一剂量。没有低剂量与高剂量组，因此无法判断 50 µg/d 是接近饱和还是刚好起效，也无法回答"如果剂量再高一些，week 10 的无效是否会变成有效"。对一个准备推向"与吡喹酮联用"的候选分子，剂量-反应是最基本的药理学信息。同样缺席的是给药途径的比较：全部为腹腔注射，而临床可接受的是口服或皮下；腹腔注射在小鼠上会产生局部炎症，而本文的终点恰恰是炎症。

### Sj16 肽是一个 20 个氨基酸的核定位信号片段，稳定性与入胞未讨论

`Production of Sj16 peptide` 一节写"A section of the key amino acid sequence of this N-terminal nuclear localization signal, krsfrkgrhhiykvmdkyirk, was synthesized as Sj16 peptide"，纯度 >98%，溶于 PBS。一个 20 肽在腹腔内会被血清肽酶快速降解，半衰期通常在分钟级；本文连续给药 7 天或 5 周，却没有任何关于肽在体内的稳定性、腹腔吸收或到达肝脏的检测。它在体外 10 µg/mL 能改变巨噬细胞表型，这部分数据是可解释的；但体内那一部分（肉芽肿缩小、纤维化减少）在缺少药代信息的情况下，无法判断是肽本身还是其降解产物、或注射带来的非特异效应。

### 体外极化的刺激设计缺剂量梯度，内毒素对照只做了一半

`Macrophage isolation and culture` 一节的刺激方案是"LPS (1 μg/ml), GST (10 μg/ml), rSj16 (10 μg/ml), Sj16 peptide (10 µg/ml), LPS (1 μg/ml) + GST (10 μg/ml), LPS (1 μg/ml) + rSj16 (10 μg/ml), LPS (1 μg/ml) + Sj16 peptide (10 µg/ml), or medium alone for 24 h"，八个条件、单一浓度。蛋白类免疫调节剂在 10 µg/mL 这一个点上呈现的表型，无法区分"特异性作用"与"高浓度蛋白的普遍效应"；要说明剂量关系，至少需要三档浓度并给出 EC50 一类的参数。内毒素方面，方法写"The endotoxins of the proteins were removed by treatment with Affinity PakDetoxi-Gel Endotoxin Removing Gel"，这是必要的步骤，但正文没有给出处理后的残余 LPS 水平（例如 LAL 检测结果），而 rSj16 的作用恰恰被描述为"抑制 LPS 诱导的 TNF-α"——如果残余内毒素哪怕只有 0.1 EU/mL，它本身就会改变巨噬细胞的基线表型，并与 LPS 产生叠加或耐受效应。GST 作为对照能部分抵消这一担忧（GST 经过同样的表达与纯化流程），这是一个合理的设计，但作者没有利用它来说明"两批蛋白的残余内毒素相当"。

### 无法核实（需补充材料）

实际购鼠数与各组的最终 n；虫负荷与虫卵计数的具体数值；每次检验对应的比较对象与事后方法；rSj16 与 Sj16 肽在体内的半衰期与肝内浓度；内毒素去除后的残余 LPS 水平；病理定量的判读者与盲法；"two repeat experiments"的两次是否独立批次。以上信息在正文与可见补充材料中均未给出。

DeepSeek
