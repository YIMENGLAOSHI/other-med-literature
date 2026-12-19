# iNOS 对维持大鼠抗日本血吸虫感染的 Th1/Th2 应答与细胞因子/趋化因子产生是必需的（*PLoS Neglected Tropical Diseases*，2022）
证据基础：全文（*PLoS Neglected Tropical Diseases*，2022；DOI: 10.1371/journal.pntd.0010403，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 核心命题需要小鼠臂，而本文一只小鼠也没有感染

摘要写"Unlike iNOS-KO mice, Th1-associated cytokines were also decreased in the absence of iNOS in rats"，作者总结写"this study demonstrates that the difference in iNOS levels between mice and rats is responsible for the different immune responses and outcomes induced by schistosome infection in both hosts"，讨论末段更写"the results obtained with iNOS-deficient animals (rats and mice) accurately reflect that the difference in NO concentration in the host may lead to different levels of resistance"。三处都把一个"大鼠 vs 小鼠"的比较写成了本文的结论，但实验设计里只有 SD 大鼠与 iNOS-KO 大鼠两组，小鼠的所有数据都来自文献引用。也就是说，本文能证的是"在大鼠体内，iNOS 缺失使 Th1/Th2 双双下降"，不能证"这正是大鼠与小鼠差异的原因"——后者需要同一实验室、同一虫株、同一时间点下 WT 小鼠与 iNOS-KO 小鼠的平行数据。两者之间隔着一个未被检验的桥。类似问题出现在方法一节：`Scanning electron microscopy` 写"Parasites collected from infected mice, WT, and iNOS-KO rats at 7-day post-infection"，小鼠再次出现，而全文没有描述任何小鼠感染实验。

### 系统性敲除把发育期与代偿效应一起敲掉了

iNOS-KO 大鼠是用 TALENs 做的全身敲除，正文只说"These deficient rats are viable, fertile, and do not display any obvious appearance or physical abnormalities"。免疫系统的基线差异却相当大：naïve KO 大鼠的血清 TNF-α、IL-1β、IL-6 与 IFN-γ 已经显著高于 naïve WT（Fig 3A、3B），LN 中 CD4+ T 细胞比例也低于 naïve WT（Fig 2C、2D）。这意味着感染之前两组动物就不在同一基线，感染后的所有差异都可以部分归因于这个基线偏移，而不必是"NO 调控抗虫免疫"。作者在结论里承认了系统性敲除的局限（"we cannot determine which iNOS-expressing tissues or cell subsets are the primary drivers"），但没有处理基线偏移这一更具体的问题：全文没有一处对 naïve 基线做协变量校正，也没有用骨髓嵌合或条件性敲除把"免疫细胞来源的 iNOS"与"其他组织来源的 iNOS"分开。

### 过继转移的对照只有 PBS，救回的是"注射"还是"NO"分不开

Fig 4G–4H 与 Fig 5D–E 的救援实验是全文唯一的因果性干预：把 WT 大鼠腹腔巨噬细胞"1 × 108 cells"经尾静脉在感染后第 0、7、14、21、28、35 天分六次注入 KO 大鼠，对照组只接受 PBS。这个设计缺两个必要的对照：其一，注入 iNOS-KO 大鼠来源的巨噬细胞（同样数量、同样次数）——只有它能说明效应来自巨噬细胞携带的 iNOS 而非巨噬细胞本身；其二，注入热灭活或 iNOS 抑制剂处理的 WT 巨噬细胞。缺了这两个，救援效应可以被"反复注射同种异体细胞引起的免疫激活"解释。此外，正文没有给出受者体内 NO 或亚硝酸盐升高的实测，只在讨论里写"which could elevate the production of NO in vivo"并注明来自前作；也没有追踪供体细胞是否到达脾与肝。一个为期 35 天、六次注射 1 × 10^8 细胞的方案，本身就会显著改变受者的免疫状态，这一点在解释 Fig 4G 的"IFN-γ 与 IL-4 均升高"时必须被考虑。

### 纤维化的方向被写成了单向，而数据是双向的

`iNOS also participates in promoting pulmonary granuloma associated fibrotic processes, but not inflammation, in wild type rats` 一节的数据是：第 7 天 KO 组蓝色胶原染色比 WT 多"an average of 78% increase"（P<0.01），第 14 天 KO 组比 WT 少"a slight, non-significant, reduction (27%)"（P>0.05）。作者据此写"iNOS in rats inhibited the formation of fibrosis in the acute phase and promoted fibrosis in the chronic phase"，这个表述与数据相符；但同一段的收尾写成"these results suggest that iNOS accelerates the pulmonary granuloma-associated fibrotic process in rats"，摘要则写"high levels of NO in rats can promote the development of pulmonary fibrosis induced by egg antigens of S. japonicum, but not inflammation"。摘要省掉了"第 7 天 KO 纤维化更多"这一半，只留下"promote"。问题在于第 14 天那个"促进"本身并不显著（P>0.05，且只是比 WT 少 27%），真正显著的是第 7 天的"KO 更多"，方向恰好相反。于是文章最醒目的那句"NO 促进肺纤维化"，其显著证据指向的是"NO 抑制肺纤维化"。

### 肝纤维化被归因于一个从未测量的虫卵产量

讨论写"the increased fibrosis in the liver of infected iNOS-KO rats may be mainly due to the marked increased egg production and the viability of parasite eggs, which formed larger-sized granulomas and developed into more severe fibrosis"。但全文没有一处报告虫卵计数：没有每对虫的产卵量、没有肝组织每克虫卵数、没有虫卵活力（毛蚴孵化率）。Fig 1C 只给出 7 周与 12 周的 Masson 染色代表图，Fig 1B 只给虫体照片。把肝纤维化归因于"虫卵产量显著增加"，而该变量完全未被测量，等于用一个假设解释另一个观察。同一段还写"we could not determine the protective effect of NO on fibrosis in rats"，与前面那句断言并列，前后不一致。

### 相关分析合并了两种基因型，0.086 的 P 值仍被称为"可能相关"

Fig 6G 报告 TGF-β3 与 Masson 纤维化面积"r = −0.63; P = 0.014"，Fig 6H 报告 TGF-β3 与 α-SMA"r = −0.46; P = 0.086"。两处都把 WT 与 KO 的散点合在一起做 Spearman 相关，样本量约 16（每组 4 只、两个时点）。合并两种基因型做相关，会把"组间差异"读成"个体间相关"：只要 KO 组整体 TGF-β3 低、纤维化高，就会产生负相关，即便组内毫无关系。正文没有做分层（按基因型或按时点）相关，也没有给出散点图以外的统计。P=0.086 那一处作者写"No significant correlation was found"，处理是正确的；但紧接着的"TGF-β3 may be involved in the iNOS-mediated pathway"仍建立在这个不显著的结果与另一个合并相关之上。

### 无法核实（需补充材料）

小鼠平行组的任何实测数据；iNOS-KO 大鼠的基线免疫表型是否随年龄漂移；过继转移后受者 NO 水平与供体细胞分布；虫卵产量与活力的计数；分层相关分析；第 14 天纤维化差异的效应量与置信区间。以上均缺失，而它们各自都能单独改变结论的方向或强度。

DeepSeek
