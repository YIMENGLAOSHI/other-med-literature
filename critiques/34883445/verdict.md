# 生活方式与遗传因素修饰人类甲基化组上的亲源效应（*EBioMedicine*，2021）
证据基础：全文（*EBioMedicine*，2021；DOI: 10.1016/j.ebiom.2021.103730，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **"热点"富集分析把筛选标准当成发现重述了一遍（第一遍发现，最要害）**：`Results` 写"We ranked all mQTL-modifier-CpG trios ... by P values of the POEmQTL x Mod interaction. We found that the POEmQTL x Mod interactions targeting the three modifiable-POE-regulated CpGs ranked significantly higher than interactions targeting POE-CpGs ... (P< 2.2 × 10−16, Mann-Whitney U test)"。这三个 CpG 之所以入选，正是因为它们的交互 P 值最小；再检验"最小的三个是否排在最前"，结论在定义上必然成立。修饰因子的富集（TET2 的 P = 1.62×10⁻¹²、SIRT1 的 P = 6.22×10⁻¹⁵）同理。这两处 P 值不构成独立证据，而它们在摘要与讨论的语气里被当作"热点 CpG 与热点因子"的证明。

2. **cg21252175 的复现结果与它自己的 MAF 和样本量无法调和（第一遍发现）**：Table 1 显示该 trio 的发现集为 N = 1607、Est = 3.77、P = 1.54E-06，复现集为 N = 647、Est = 13.80、P = 7.76E-11。复现集样本只有发现集的四成，P 值却小五个数量级，唯一来源是系数放大近四倍。而 Table 2 的脚注写明该 mQTL 的"MAF=0.01"，并说"there was not enough data for this test in replication samples"，把杂合子人数推给 `Table s11`。一个在 647 人里仅有十余名杂合子的位点，报出 7.76×10⁻¹¹，需要作者交代该检验的有效自由度与参数定义，否则这一行不能被引用。

3. **三个 CpG 与 1% 到 2% 的方差，被写成了可用于个体化干预的普适原则（第二遍发现）**：标题是"the Human Methylome"，交付的是 399 个独立 POE-CpG 中的 3 个（约 0.75%）；交互项解释的甲基化方差是"1.0% to 2.2%"。讨论却写"for any clinical application relating to CpGs subjected to modification effects, it would be necessary to consider both genotype and environmental exposures when tailoring any intervention"。从三个位点、百分之一二的方差到临床用药建议，中间没有独立队列、没有等位特异性甲基化测量、没有干预数据。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**。如需引用，只能这样写："在 Generation Scotland（2315 名同时具备全血甲基化与亲源相位基因型的参与者）中，对 2372 个 POE-mQTL-CpG 对与 101 个候选修饰因子做交互检验，四个 trio 在发现集与另一批甲基化样本中均达显著：cg18035618（GNAS）的 POE 分别被 lifetime smoking status 与 SIRT1 预测表达修饰，cg22592140（MEST）被 KDM1A 预测表达修饰，cg21252175（ZNF609 3′UTR）被 TET2 预测表达修饰；交互项解释的甲基化方差为 1.0%–2.2%。该结果提示部分亲源效应位点可能受环境与遗传背景调节，但样本量小、位点少，'热点'分析为事后比较，cg21252175 的复现统计量与其 MAF 不相容，需谨慎对待。"

理由：先看它做对的地方，这些不是修辞。第一，框架是新的：把 POE（两个杂合子方向之间的甲基化差）作为一个可以被交互的变量，而不是一个静态的印记标记，这个思路在同类文献里少见，且模型定义清楚（Table 中给了 additive/dominance/parent-of-origin 三套编码）。第二，多重校正做到了两层：全局置换加 trio 特异置换，再叠 FDR，对一个扫了 24 万次交互的研究而言，这个强度是必要的。第三，作者做了几项配套的敏感性分析并都写进了正文的结论：去掉 ORM 主成分结果一致（`Table s9`）、加入 DommQTL×Mod 项贡献很小（`Table s3`）、把预测表达换成单 SNP 后交互仍在（Table 2）。第四，一项本该被隐藏的结果被如实写出——把 SNP 加入模型后，基因表达层面的交互降到不显著，作者说"suggesting the leading role of POEmQTL x SNP underlying the significant interaction effect from genetic modifiers"。这句自我限制在同类论文里不常见。

数据可得性、资助方角色、利益冲突三节都写得具体。尤其利益冲突里逐项披露了 Illumina 的咨询费，而本文用的正是 Illumina 芯片，这种披露是必要且到位的。

压住评级的是三处。第一处是论证的循环性（热点分析），它是本文"这三个 CpG 特殊"这一层最强主张的全部依据。第二处是 cg21252175 那一行的统计量无法与其 MAF 和样本量相容，而这一行的复现 P 值是四个 trio 里最小的，最容易被引用。第三处是结论的尺度：三个位点、百分之一二的方差，被推到临床干预的原则层面。

还有两点需要给使用者标出。其一，发现集与复现集是按甲基化批次（2016 与 2019）划分的，批次与时间完全重合，任何批次相关的技术漂移都会同时改变修饰因子分布，交互项无法把二者分开。其二，亲源推断是整个论证的地基，而准确率只有"with high accuracy"一句话，没有定义、没有验证方式；一旦 POE 符号有系统错误，交互项会被稀释而不是产生偏倚——也就是说，这类错误不会制造假阳性，但会让真实的交互被低估，本文的效应量因此可能偏小。

**无法核实清单**

- 四个 trio 各自的杂合子人数与交互检验的有效自由度（`Table s11` 不可得）；
- cg21252175 复现集 P = 7.76×10⁻¹¹ 与 Est = 13.80 所对应的参数与尺度；
- 发现集 1663 与 1607 之间、复现集 652 与 645 之间的人员流失原因；
- 置换次数（P 值出现 1.00×10⁻⁵ 的下限）；
- 全局置换与 trio 特异置换如何组合，以及 FDR 与 Bonferroni 的实际用法；
- 亲源推断的准确率与验证方法；
- 两个甲基化批次的芯片与试剂批号；
- ORM 主成分的数目与解释方差；
- 三个 CpG 在其余 396 个 POE-CpG 中的效应量分位；
- 三个位点的等位特异性甲基化直接测量；
- 戒烟者的分层结果与吸烟的时序证据；
- 79 个表型各自的样本量（`Table s8` 不可得）；
- ORCADES 的伦理批准编号；
- 是否存在预印本、勘误或版本更新。

**最关键的三条修改建议**

1. 删掉或重做"热点"分析：把三个 CpG 按 P 值排序后再检验其排序，是循环的。可改为在独立的三人组队列（或本队列中未参与筛选的样本）里，检验预先指定的四个 trio；或者改用不依赖 P 值的量（交互项解释方差、POE 在修饰因子各层的效应量）报告分布，并把三个位点与其余 396 个位点的同一分布画在一起（Fig. 3a 目前只给了三个位点）。

2. 解释或修正 cg21252175 那一行：在 Table 1 增列各 trio 的杂合子人数与有效样本量，说明 MAF 0.01 的位点在 647 人里如何得到 P = 7.76×10⁻¹¹、系数从 3.77 变为 13.80；若这一行来自不同的参数化（例如主效应而非交互），必须改写该行标签并在正文澄清。

3. 收敛结论的尺度：把标题从"the Human Methylome"改为限定表述（例如"at a small set of parent-of-origin regulated CpGs"）；把讨论末段"for any clinical application ... tailoring any intervention"改为对本研究范围的陈述；补一张 STROBE 式的受试者流程图（19994 → 9526 → 7106 → 2315 → 1607/645），并在方法中写明发现集与复现集按批次划分所引入的混杂及应对。

DeepSeek
