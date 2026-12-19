# HMGB2 通过碱基切除修复途径促进胶质瘤放疗抵抗并与不良预后相关（*Translational Oncology*，2024）
证据基础：全文（*Translational Oncology*，2024；DOI: 10.1016/j.tranon.2024.101977，PMC 正文 HTML）

## 第一遍：研究方法与统计

### Table 1 的列名与行合计对不上

Table 1 以"CGGA-mRNAseq_325""CGGA-mRNA-array_301"为列名，但逐个相加并不等于列名所示例数：mRNAseq 列男性 158、女性 95，合计 253；年龄 <42 为 120、≥42 为 133，也合计 253。array 列男性 146、女性 111 合计 257，年龄 123 加 134 同样 257。也就是说两列实际纳入的是 253 与 257 例，而不是标题写的 325 与 301；差额 72 与 44 既没有单列为 NA 行（该表在放疗、化疗、IDH、1p19q、MGMT 各行都设了 NA），也没有在正文任何位置解释。这不是排版误差：如果 72 例因缺临床信息被剔除，那么 `## Results` 中"Kaplan-Meier survival analysis of CGGA-mRNA-array_301 and CGGA-mRNAseq_325 datasets showed that high expression of HMGB2 was associated with poor overall survival"所用的分母究竟是 325/301 还是 253/257，直接决定 p<0.001 的含义。

### 唯一"显著"的影像学变量，四格表缺了五例

Table 2 中厚度（Thickness of enhancing margin）一行的四格为高表达组 8 与 15、低表达组 16 与 8，纵向合计 23 与 24；而同表其余各行（Tumor Epicenter 11+15、nCET margin 18+8、Proportion Enhancing% 23+3、Pial invasion 4+22）均严格合计为 26 与 26。换言之，这张表本身就是 26 对 26 的分组，唯独在给出 P=0.042 的那一行少了 3 例与 2 例。缺失的 5 例被放在哪一格、是否因 MRI 无法判定而被排除、排除后是否仍按原分组计算，正文没有交代。χ² 检验按 8/15 与 16/8 算出的 P 值，与按完整 26/26 补齐后的 P 值可能落在 0.05 的两侧；本文全部影像学结论（"the expression of HMGB2 was higher in patients with… the larger thickness of enhancing margin"）都压在这一个 P=0.042 上。

### ADC 相关只用了 11 例，却在摘要里写成组间规律

`## Relationship between HMGB2 expression and pre-treatment MRI imaging parameters` 一节写明"there were a total of 52 patients with full MRI images… Of these, 11 had diffusion weighted imaging (DWI) and the apparent diffusion coefficient (ADC) values"。于是"P = 0.044, r = -0.63"这一相关系数的实际样本量是 11，而 Table 2 的 52 例分析里根本没有 ADC 这一行。以 11 例估计的 r=-0.63，其 95% 置信区间极宽；作者既未报告区间，也未说明 ADC 的感兴趣区如何勾画（整个肿瘤、强化区还是最低值区域）、是否与 IHC 切片层面匹配。摘要却把结果写成"HMGB2 expression level had an inverse association with ADC mean but positively with the thickness of enhancing margin"，与 52 例的组间比较并列，读者会误以为两者出自同一分析集。

### 生存分析的界值与阈值在方法与结果之间漂移

`## HMGB2 expression and its correlations with clinicopathological features` 写"According to the expression level of HMGB2, 301 cases of mRNA microarray data from CGGA database were divided into high expression group and low expression group"，没有说界值取自中位数、最优截点还是三分位；GSEA 一节则明确"based on the median HMGB2 expression"。IHC 一侧写"All cases were categorized into high expression group and low expression group based on the immune response score"，同样没有给出切分点（评分几分以上算高）。统计节又写"Univariate and multivariate COX regression analysis were used to predict the prognosis at the significant level of P < 0.001"，而 `## Results` 的表述是"an independent prognostic factor of OS in gliomas with univariate ( P < 0.01) and multivariate ( P < 0.01) cox regression analysis"。0.001 与 0.01 两个阈值并存，且界值来源不明，意味着"独立预后因素"这一结论可以在不同切分下被重新定义。

### 集落形成实验的拟合与统计报告不完整

`## Clonogenic survival assay` 写"Appropriate numbers of cells were seeded in 6-well plates… exposed the cells to 0, 2, 4, 6, 8 and 10 Gy… cultured them for another two weeks"，全程没有给出接种细胞数、铺板效率、独立重复次数与每组的孔数。Table 3 只有 K、N、D0、Dq 四行，而正文写"The values of SF2, D0, Dq and N decreased while the SER increased""the radio-resistance increased with the decreased SER and the increased SF2,N,D0 as well as Dq ( P < 0.05)"——SF2 与 SER 这两个被用来定性的参数在表里根本没有数值，P 值也只是"<0.05"而无具体值。更麻烦的是 "decreased SER"与"radio-resistance increased"被并列陈述：若 SER 是增敏比，抗辐射增强时它应当下降而非上升，正文与表格互相矛盾之处没有一处可以复核。

### 64 例被拆成两套互不衔接的分析

`## Patient samples in our center` 写"This study included 64 patients with glioma…Western Blotting was performed in 12 pairs of glioma patients with their adjacent normal tissues…The other 52 patients were used to observe the expression of HMGB2 in tumor tissues by IHC"。12 加 52 恰好等于 64，但这两组人从未被合并：WB 组只用于证明"肿瘤高于癌旁"（配对 t 检验，p<0.0001），IHC 组只用于生存与影像分析。于是同一中心的两批病例在全文里没有任何一次交叉验证——WB 组没有生存数据，IHC 组没有蛋白定量的连续值，所谓"本院外部验证"实际上是两套不同的测量方法与两套不同的样本。更关键的是 12 对组织的构成（Fig. 2G 图注列出 4 例 IDH 突变 II 级星形细胞瘤、2 例 IDH 突变 III 级、1 例 IDH 突变 IV 级、5 例胶质母细胞瘤）里，II 级占三分之一，而这种分级构成与 52 例 IHC 组（Table 1 中 II 级 6 例、III 级 17 例、IV 级 29 例）完全不同，用前者证明"肿瘤高于癌旁"、用后者证明"高表达预后差"，两条结论不能互相加固。

### 统计检验与数据结构不匹配之处

统计节只给了三类检验：两组用 Student t 或 χ²，多组用单因素方差加多重比较，连续相关用 Spearman。但实际数据结构远比这三类复杂：12 对组织是配对设计，Fig. 2G 图注自称用了 paired-sample t 检验（这一点做对了）；IHC 评分是等级资料，却在 Table 2 里全部用 χ² 处理 2×2 与 2×3 列联表，未说明是否使用 Fisher 精确检验，也未说明期望频数小于 5 的格子如何处理——Table 2 中多个格子只有 3、4、5 例（Proportion Enhancing% 高表达组 3 例、Pial invasion 4 例、Deep WM invasion 3 例），χ² 近似在这种情况下不可靠；生存比较未说明是否做 log-rank 与比例风险检验；ADC 与 IHC 评分的相关用 Spearman，正文却把系数写作 r（Pearson 的符号）。三类检验各自的前提都没有交代，读者无法判断哪一处 P 值是在正确前提下算出的。

### 无法核实（需补充材料）

高/低表达的分组界值（CGGA 与 IHC 各自）；Table 1 两列 253/257 与标题 325/301 的差额来源；Table 2 厚度一行缺失 5 例的去向；ADC 分析的 11 例与 ROI 勾画规则；Cox 模型的协变量清单与比例风险检验；集落实验的接种数、重复次数与 SF2/SER 数值；γ-H2AX 每视野计数细胞数与重复次数；olaparib 实验的剂量-反应与重复——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
