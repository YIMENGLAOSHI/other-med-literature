# 中枢神经系统孤立性纤维性肿瘤的分子图谱、亚型与治疗脆弱性（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-63039-4）

## 第一遍：研究方法与统计

### 同一批样本在四个位置给出四种样本量

摘要写"189 cases … integrating 94 whole genome sequencing, 88 transcriptomics, 7 single-nucleus RNA sequencing and 3 spatial transcriptome sequencing"；Methods 写共收集 197 份 FFPE 标本（天坛 122、三博 34、皖南一附院 41）；Results 的 RNA-seq 一节写"96 rRNA-depleted SFT tissue samples, including 84 CNS SFTs and 8 peripheral SFTs after removing four low-quality samples"——84 加 8 等于 92，不是 96；而 Figure 3I、3J、4C 的去卷积又统一写"total sample n = 88"。189、197、96、92、88 五个数字之间没有任何过渡说明：197 如何变成 189，92 如何变成 88，均未交代。这不是排版瑕疵，而是读者无法复原分析集的问题。

### 空间转录组的例数出现三个互斥的说法

摘要说 3 例；Figure 4A 图注写"Proportion of distinct cell types in three spatial samples"；同一张图的 Figure 4B 图注却写"A total of six samples were included: one grade I, two grade II, and one grade III"——括号里 1+2+1 是 4 例，与"six"不符，也与"three"不符。空间部分承担了"细胞状态与缺氧/血管渗漏区域对应"这条结论（Results 与 Discussion 都依赖它），例数都说不清，区域对应的可信度随之打折。

### RTK 突变"与分级相关"没有检验

Results 写"RTK mutations … correlate with tumor grade"，给出的唯一证据是 Grade 1 36.84%、Grade 2 56.82%、Grade 3 64.52% 三个比例。文中没有给这三个比例的分母，也没有做趋势检验（Cochran–Armitage 或 logistic 回归），更没有校正混杂（部位、大小、取材年份）。三个比例单调上升本身不构成统计学证据，尤其当 Grade 1 组只有十几例时，一个病例的移动就能改变 5 个百分点。

### 免疫组化只用 t 检验，且子集来源不明

Figure 1E 的 p-ERK、p-S6、p-AKT 三套 H-score 分别在 Grade 1/2/3 间比较，图注注明 p-ERK 为 12/16/9 例、p-S6 为 13/15/9 例、p-AKT 为 9/12/11 例，检验写"Student's t-test, two-sided"。三个组两两比较至少三次，图注既未说明比较的是哪一对，也未做多重校正；三套标志物的例数各不相同，说明并非全部 94 例 WGS 样本都做了染色，但正文没有说明这 28–37 例是按什么规则抽出来的（随机？组织可用性？），选择偏倚无法评估。H-score 由人工判读（Methods 给出 0–300 的公式），未提盲法与双人独立评分。

### 4000 个化合物、2 株原代细胞、单浓度

Methods 写筛选用 Selleck 1466 与 TargetMol 2566 两个库、终浓度 10 µM、384 孔板；Results 与 Figure 5A 显示初筛只用了 CBSFT6940 与 CBSFT6596 两株原代培养。两株细胞、单浓度、单次读数，没有任何重复数、Z′ 因子或板间一致性指标，也没有对 4000 次比较做 FDR 控制。随后 Figure 5B 用卡方检验比较"整体抑制率 >90% 的化合物中 TKI 的占比"，这个检验的观察单位是化合物而不是细胞株，统计上可行，但它回答的是"库里 TKI 更常见有效"，与"SFT 对 TKI 敏感"是两个命题。

### 三个化合物撑起"FER 是共同靶点"

Figure 5C 用 1 µM 单浓度、76 种激酶做脱靶谱，发现 ceritinib、pyrotinib 抑制 FER 而 tucatinib 不抑制，据此提出"FER 是共同靶点"。观察单位是 3 个化合物，其中 2 个有效、1 个无效，这不足以把 FER 从 76 个激酶中区分出来：同一组数据里必然还有其他激酶呈现同样的"两有一无"模式，文中没有给出这种枚举，也没有做激酶活性与细胞 IC50 的相关分析（n 太小，本也做不了）。真正把 FER 钉住的是后面的 shRNA 功能实验，但那属于另一条证据线。

### IC50 的 n 在 13 与 6 之间跳动

Figure 5E 写 IC50 的 n = 13（tucatinib 为 6），Figure 5D 的剂量—反应曲线又称"biological replicates n = 3"。13 株原代培养各自做 3 复孔，与同一株做 3 次独立实验，是两种完全不同的设计；"biological replicates" 在这里指孔还是指株，图注没有澄清。原代培养本身在第 7 代前后衰老（Results 明说"most cultures ceasing proliferation after about 7 passages"），不同实验用的传代数不同，IC50 的批间差异有多少来自传代、多少来自药物，无法拆分。

### 统计段把动物实验的模板套在了人队列上

"Statistics and reproducibility" 写："No statistical methods were employed to predetermine sample sizes. No data points were excluded from analyses. Group allocations were randomized. Investigators were not blinded during outcome assessments." 这是一段适用于干预性动物实验的模板。本文是回顾性人肿瘤队列，患者不可能"随机分组"；而"No data points were excluded"与 RNA-seq 一节"removing four low-quality samples"直接冲突。同段还写"Unless otherwise stated, Student's t-tests were performed"，与图注中大量出现的 Wilcoxon、卡方、ANOVA 并不一致。

DeepSeek
