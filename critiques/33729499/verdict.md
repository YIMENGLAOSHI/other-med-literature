# 用重复测量评估全基因组 DNA 甲基化在吸烟与肺癌风险之间的作用（*International journal of epidemiology*，2021）
证据基础：全文（*International journal of epidemiology*，2021；DOI: 10.1093/ije/dyab044，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **F 统计量 2.4 的工具变量被用来支持"吸烟对甲基化有因果效应"，而摘要没有保留这一步的强度限定（第一遍发现，最要害）**：`Statistical analysis` 用三个 SNP 组成吸烟遗传评分做一步法 MR，结果段自陈"The genetic score explained 1.8% of the variance in smoking with an F statistic of 2.4"，讨论里也承认"our genetic instrument for smoking was weak"。支撑摘要那句"evidence for a causal effect of smoking on DNA methylation"的，是 76 个位点里 11 个 P < 0.05（随机期望 3.8 个），既未做多重比较校正，也未给出 MR 估计值与置信区间。F = 2.4 下的 2SLS 估计会向观测关联回退、标准误被低估，这一步的因果语言应当整体收回。

2. **"无因果"的结论建立在一个作者自己判为功效不足的第二步 MR 上，阴性结论被写成了通路不存在（第二遍发现）**：13 个位点的 mQTL 只解释"0.6% to 6.8%"的甲基化方差，作者写明"weak instrument bias inclines the association towards the null"与"Our study may not have sufficient power to detect a small effect"，Table 5 的区间普遍宽到 0.80–1.16。在这个前提下，摘要写"no evidence for a causal link"尚可接受，结论段写"DNA methylation modifications in blood did not seem to represent a causal pathway"则把"证据不足"换成了"通路不存在"。全文没有任何最小可检测效应或中介比例的功效计算。

3. **两次肺癌 EWAS 用的是同一批人的两次采血，重叠率只有三成，而摘要与讨论都没有处理这个不一致（第一遍与第二遍各发现一半）**：542 份样本来自 280 人（"a total of 560 pre-diagnostic blood samples that were collected from 280 study subjects on two occasions"）。HUNT2 得到 50 个位点、HUNT3 得到 18 个，两者只重叠 17 个，即 HUNT2 的位点有三分之二在 HUNT3 消失。个体内稳定性本应让重叠率更高，这个数字因此指向批次效应或统计波动，而摘要只报 76 与 16 两个数，完全没有提 50、18 与 17。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**。如需引用，只能这样写："在挪威 HUNT 研究的巢式病例对照设计（140 例肺癌、140 名年龄与性别匹配对照，HUNT2 与 HUNT3 两次采血，间隔约 11 年，EPIC 850K 阵列）中，128 名对照的吸烟 EWAS 检出 76 个 P < 5×10⁻⁸ 的位点，其中 16 个为 EPIC 特有，63 个呈低甲基化；以三个 SNP 为工具的吸烟→甲基化 MR 因工具过弱（F = 2.4）不能作为因果证据；以 mQTL 为工具的甲基化→肺癌 MR 在 13 个位点上均为零结果，但因工具仅解释 0.6%–6.8% 的方差，该零结果不足以排除中等大小的中介效应。"

理由：这是一项设计考量明显高于平均的工作，优点不是修辞而是结构。血液采集在诊断之前，HUNT2 平均提前 15.0 年（范围 11.8–18.0），这一条实质上排除了反向因果这一最常见的质疑；吸烟信息与包年数来自采血时的问卷而非事后回忆，降低了回忆偏倚；七级吸烟表型让剂量-反应得以呈现，Fig. 3 的单调性是真实的；重复测量被用来检验个体内的稳定性，用 cluster-robust 标准误处理了个体内相关；第二步 MR 还专门做了 cis-only 的敏感性分析。讨论的局限性一段写得诚实：beta 值异方差、功效不足、弱工具偏倚、无法分组织学类型，四条都点到，且都指向真实的短板。

数据可得性也写得具体：HUNT 数据经数据访问委员会申请，给出政策链接；mQTL 摘要统计来自已发表的 Generation Scotland 工作。伦理批号（REK 2015/78）与知情同意都在方法开头交代。资助方角色有一句明确声明。这些在同类论文里并不常见。

真正压住评级的是三处：把 F = 2.4 的工具用于因果表述、把功效不足的零结果写成通路不存在、以及两次 EWAS 重叠率只有三成而未加讨论。这三处都不是数据问题，而是解释的尺度问题。前两处可以通过改措辞与补一个功效计算解决；第三处需要用个体为随机效应的模型重做肺癌 EWAS，工作量不大但必须做。

另外两处需要给使用者标出。其一，Table 3 的表注写"Coefficient when DNA methylation beta-value changes from 0 to 1"，表内系数却到 −68.254，OR 又按"per 1% increase"给出，表注与表格用了两套尺度，按表注复算得不到表里的数；引用这些 OR 之前必须先确认结果变量是 beta 还是 M 值。其二，Table 4 的 14 个"中介"里有 5 个位点的相对间接效应区间跨过或触及零（例如 cg14391737 为 0.18，−0.06 至 0.36），加权评分的 61% 区间是 0.17–0.97，这个宽度意味着"六成由甲基化中介"这句话几乎不携带信息。

**无法核实清单**

- 第一步 MR 所用的样本（128 名对照还是全部 280 人）与 11 个名义显著位点的估计值、置信区间；
- 76 个位点各自的效应量标准误；
- 发现集与第二步 MR 的功效计算、最小可检测效应；
- HUNT2 与 HUNT3 在肺癌 EWAS 中如何处理同一个体的两次测量；
- LMRSE 的聚类单位；
- 细胞构成估计所用参考面板与方法，以及调整前后的效应变化；
- 12 个 SVA 代理变量的方差解释比例；
- 18 份未通过 QC 的样本的排除原因与病例/对照分布；
- Table 3 系数的真实尺度；
- 中介分析是否检验暴露-中介交互与顺序 ignorability；
- 加权中介评分的权重来源；
- 16 个新位点在独立人群中的复现；
- 血液甲基化与肺组织甲基化的对应关系；
- 是否存在预印本、勘误或版本更新。

**最关键的三条修改建议**

1. 把第一步 MR 的结论降级并补全数字：在摘要与结论中把"evidence for a causal effect of smoking on DNA methylation"改为"genetically predicted smoking liability was directionally consistent with the observed associations at 11 of 76 sites, but the instrument was weak (F = 2.4)"，并在正文给出这 11 个位点的 MR 估计、置信区间与多重比较校正后的结果；若能用更大的吸烟 GWAS 重建工具（例如把 F 提到 10 以上），再谈因果。

2. 为阴性结论补一个功效框架：报告第二步 MR 在现有工具强度下能排除的最小中介比例（例如"可排除中介比例 > X"），并把这句限定写进摘要；同时把结论段的"did not seem to represent a causal pathway"改为"we could not detect a causal pathway, and the instruments were too weak to exclude a moderate one"。

3. 重做肺癌 EWAS 与表 3 的尺度：把 HUNT2 与 HUNT3 的样本放进同一个以个体为随机效应的模型（或报告两批的个体重叠比例并说明为何分开分析）；改正 Table 3 的系数尺度（明确写 M 值或 logit，并同步修正"per 1% increase"的 OR 解释）；在 Table 4 中标注区间包含零的位点，并把加权评分 61%（0.17–0.97）的限定写进结果段，而不是留给读者自己看区间。

DeepSeek
