# lncRNA HULC 多态性与中国南方人群复发性自然流产易感性相关（*Frontiers in Genetics*，2019）
证据基础：全文（*Frontiers in Genetics*，2019；DOI: 10.3389/fgene.2019.00918，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 纳入标准写"两次以上"，表格却把"2 次"算进了 2–3 组

「Study Subjects」对病例的定义是「Recurrent spontaneous abortion was diagnosed as more than two spontaneous abortions with the same husband (unknown cause, 5–20 weeks gestation)」。"more than two" 的字面含义是三次及以上；而 Table 1 的流产次数分档是「2–3」361 例（59.18%）与「≥4」249 例（40.82%），"2–3"这一档明确把只流产两次的女性纳入了病例组。两处必有一处错：若按方法所写只收≥3 次，则 Table 1 的"2–3"应改为"3"；若实际收的是≥2 次，则方法应写"two or more"。这不是措辞挑剔——纳入的阈值直接决定病例组的疾病负荷，而本文随后又按流产次数分层并报告"≥4 次"亚组的保护效应（Table 3），阈值一改，分层的人数与 OR 都要重算。同一段还有一处口径问题：样本为「610 hospital-based cases」，全部来自「Guangzhou Women and Children Medical Center」的住院病例，而对照来自何处、是否同为门诊常规体检人群，正文只写「817 healthy controls were recruited」而未说明招募途径，两组的来源可比性无法判断。

### 结果正文把参照组写错了，0.745 这个 OR 不属于它所声称的比较

结果段写「Compared with the rs1041279 CC/GC genotype, the variant GG genotype was significantly associated with a reduced risk of recurrent spontaneous abortion (GG vs CC: adjusted OR = 0.745, 95% CI = 0.559–0.993, P = 0.0445)」。这句话前半段以 CC/GC 为参照，后半段的括号却写成"GG vs CC"。查 Table 2：rs1041279 的 CC 175/246（参照，OR=1.00）、GC 347/422（OR=1.156）、GG 88/151（OR=0.815，P=0.2199）；真正给出 0.745 的是另一行——「GC/CC 522/668（1.00）」对「GG 88/151（0.745，0.559–0.993，P=0.0445）」。也就是说，0.745 来自 GG 与"GC 或 CC"合并组的比较（隐性模型），而不是 GG 与 CC 的比较；后者的 OR 是 0.815 且不显著。摘要写的是「GG vs. GC/CC」，是对的，正文写错。这个错误之所以要紧，是因为 rs1041279 的显著性完全依赖把 GC 并入参照组：一旦按正文所写的"GG vs CC"去读，这个位点就不再显著，而它正是三个"保护性位点"之一。

### Table 4 的"统计功效"是用观察到的结果反算的，且与 P 值方向相反

Table 4 的脚注写「Calculated the statistical power using the number of observations and the OR and p values」——用观察到的 OR 与 P 值去算功效，这在方法上叫事后功效（post hoc power），它不提供任何关于研究设计是否合理的信息，只是把已经得到的 P 值换一种写法。更值得追问的是数值本身：rs17144343 的 GA vs GG（OR=0.494，P=0.0003）标出的功效是 0.082，GA/AA vs GG（OR=0.531，P=0.0006）标出的功效是 0.129；而 rs7770772 的 GC vs GG（OR=0.743，P=0.0118）标出的功效是 0.811。也就是说，全篇最显著的关联（P=0.0003）对应最低的"功效"（8.2%），而较弱的关联对应 81% 的功效。这在统计上不可能同时成立——功效随效应量与样本量单调上升，同一个 610/817 的样本里，OR 更远离 1、P 更小的比较功效不可能更低。唯一说得通的解释是该列实际算的是"检出 OR>1 的功效"（方向相反），而表头只写"Statistical power"。无论哪种情况，这一列都不能按字面使用。

### 分层表把病例按流产次数拆开，对照仍是全部对照

Table 3 的「No. of abortion/%」两行最能说明问题。以 rs1041279 为例，2–3 次一行写「306/668 55/151」——病例侧 306 + 55 = 361，恰为 Table 1 的 2–3 档人数；对照侧 668 与 151 相加为 819，正是 Table 2 中全部对照的 CC/CG（668）与 GG（151）总数。≥4 次一行同样写「216/668 33/151」，对照侧还是 668 与 151。病例被切成两半，对照却始终是全体：这样的 OR 不是"该亚组与同源对照"的比值，而是"该亚组与一个混入了另一半病例对应参照的全体"的比值。rs7770772、rs17144343 与合并列（2–3 次写「163/316 198/503」、≥4 次写「128/316 121/503」）全都沿用了这一写法。对照组没有流产次数这一变量，作者因此无法对称分层，但可以改用把流产次数作为有序变量的趋势检验或纳入交互项的 logistic 回归；两者都没做，于是 Table 3 的六个亚组 OR 的分母含义是含混的。

### 四个 tag SNP 的连锁不平衡与单倍型没有进正文

方法写「TagSNP was selected based on pairwise linkage disequilibrium (LD) information to maximize representation (r2 > 0.8)」，结果又说「Linkage disequilibrium (LD) between four candidate SNPs are shown in Supplementary Table S1」，紧接着一句「The strength of linkage disequilibrium (LD) with the two SNPs was calculated by the online SHEsis software」——"the two SNPs"与四个位点的设计不符，疑为从前稿遗留。问题不在于这句话本身，而在于正文没有报告任何一对位点的 r² 或 D′，也没有做单倍型分析。四个位点分布在启动子（rs1041279、rs7770772）、外显子（rs1328868）与 3′-UTR（rs17144343），若其中三个"保护性"位点处在同一个 LD 块内，那么三次显著就是一个信号被数了三遍；若彼此独立，则需要在讨论中解释为什么一个 lncRNA 的三个不同功能区同时出现同向的保护性变异。缺 LD 结构，读者无法在这两种解读之间做选择，而 Table 2 把三个位点的 OR 并列呈现，默认了它们相互独立。

### 无法核实（需补充材料）

"more than two"与 Table 1 "2–3"档的实际纳入阈值；病例的招募途径（住院或门诊）与对照的招募途径是否同源；Supplementary Table S1 的 LD 矩阵；单倍型频率与单倍型—疾病关联；Table 4 "Statistical power"列的计算方向与公式；基因分型的 call rate 与失败样本数；病例组 Hardy–Weinberg 平衡；FPRP 分析中先验概率取 0.1 的依据；两组体质指数、吸烟、既往活产数与末次妊娠时间；筛查总数与拒绝参与人数。以上正文与表格均未提供，本批判无法核实。

DeepSeek
