# 利用气味结合蛋白 1 第一内含子序列鉴定斯氏按蚊实验室种群的生物型（*PLoS ONE*，2022）
证据基础：全文（*PLoS ONE*，2022；DOI: 10.1371/journal.pone.0263836，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 四个标记跑在不同个体上，所谓"标记优劣比较"不是配对比较

Results 一节写"Among 50 samples randomly selected for DNA extraction, 38 samples were sequenced; 9 samples for each of COI and COII, 7 for ITS2 while 13 samples were for AsteObp1"。四个标记的样本量分别是 9、9、7、13，合计 38，恰好等于测序成功的个体数。这意味着没有任何一只蚊子同时被四个标记测过：AnsteObp1 的 13 只与 ITS2 的 7 只不是同一批个体，COI 与 COII 的 9 只也未说明是否重叠。于是"AnsteObp1 比 COI、COII、ITS2 更适合区分生物型"这一核心结论，比较的是四组不同样本在同一批 GenBank 参照序列下的相似度，而不是同一批个体在四个位点上的判别表现。要做后者，必须对同一 DNA 模板做四重扩增并逐一比对；本文的取样安排从设计上就排除了这种比较。更严重的是，38/50 意味着 12 只个体（24%）扩增或测序失败，失败原因、失败个体是否在某标记上系统性偏多，正文一字未提。

### 只有一种生物型，判别力从未被检验

材料只有"the colony of An. stephensi (Hor strain) ... maintained over 6 years"这一笼蚊虫，Discussion 自陈"the test was limited to a single laboratory colony (wild mosquitoes were not available because of strict vector control measures in China)"。判别力（discrimination）的定义要求至少两种型同时在场：只有当 type、intermediate、mysorensis 三种样本一并跑完，才能算出这个标记的敏感度、特异度与错分率。本文只有 mysorensis，另两型的序列全部来自 GenBank（sibling A KJ557463、B KJ557452、C KJ557455），因此得到的"100% 相似于 sibling C、与 A 85%、与 B 75.65%"只是一次与公共数据库的比对，不是一次判别实验。文献中 2015 年已提出同一标记，本文并未在任何程度上检验它区分三型的能力。这一点在同行评审中也曾被指出（见 `## Decision Letter 0` 中 Reviewer #1 的第三问），作者的回应是引用前人研究而非补数据，因此判别力问题在发表版本中依然悬置。

### 用于分析的只有 845 bp 中的 120 bp，且 13 条序列完全相同

`Sequence analysis and phylogenetic tree construction` 一节写"A 120 bp fragment of AnsteObp1 intron I region from sequenced specimens selected from 845 bp sequenced region was used for analysis"，而 Results 写"100% similarity of AnsteObp1 intron I sequence among thirteen An. stephensi specimens"。13 个个体在 120 bp 上完全一致，说明这个位点在本文样本内部没有变异；没有内部变异，就无法估计该片段的种内多态性，也无法判断"与 sibling C 100% 相同"是标记本身的判别力，还是这段序列在三种型之间本来就高度保守。要把 120 bp 当作诊断片段，至少需要给出该片段在三型之间的固定差异位点数与种内变异范围；本文只给了三个型之间的整体相似度（100%、85%、75.65%），没有给出位点级别的诊断表，也没有说明为何从 845 bp 缩到 120 bp、这 120 bp 是如何选出的。

### 形态学那一侧的计数规则前后不一致

Methods 写"about 50 engorged females were randomly isolated ... About 50 eggs were mounted on slide (each time)"，Results 写"A total of 500 eggs were examined. We detected uniformity in all the observed eggs with ridges number 12–13 per egg"。50 只雌蚊、每只一管、共 500 枚卵，隐含每只 10 枚，但正文从未写出这个换算；也没有说明是每只雌蚊取固定枚数还是合并计数。计数部位写成"the number of ridges on eggs (one side)"，而结论句用"per egg"，两者是否同义未交代。更要紧的是判定阈值的文献范围在同一篇里出现了四套：Results 写"about 10–15 (mysorensis), 15–17 (intermediate) and 17–22 egg ridges (type form)"，Discussion 又写"the previously reported range of ridges number (mysorensis) i.e. 11 to 14, 13–14, 10–14"。四套区间的上界从 14 到 15 不等，且 intermediate 的下界 15 与 mysorensis 的上界 15 重叠；本文观测到的 12–13 落在这四套区间的每一套之内，因此"12–13 即 mysorensis"这一判读虽然方向一致，却无法排除它同时落在别的型的下缘。缺少每枚卵的脊数分布（而不是一个区间），就无法评估误判概率。

### 全文没有任何统计检验，两棵不同的树却给出同一个似然值

本文没有做任何统计推断，PLOS ONE 的评审表也把"Has the statistical analysis been performed appropriately and rigorously?"一栏由两位审稿人同时填为 N/A。系统发生部分只交代了"distance Neighbor-joining and maximum likelihood Methods based on the Tamura–Nei model in MEGA7"，没有模型选择依据（无 jModelTest 或 BIC 比较）、没有 bootstrap 重复次数（只在图注写"Bootstrap values >70 shown at nodes"）、没有外群说明。这些缺失使"三个 clade"的拓扑无法评估稳定性。此外，Fig 2（COI 树）与 Fig 3（COII 树）的图注各自写"Final ML Optimization Likelihood: -1252.592081"，两个不同数据集、不同长度的比对（758 bp 与 560 bp）得到完全相同的似然值，在数值上不可能同时成立，说明至少有一处是从另一张图注复制而来。ITS2 树的图注则是 -1104.708501，与它们不同，这反而凸显前两处的雷同不是巧合。

### 无法核实（需补充材料）

每只雌蚊对应的卵数与脊数原始记录；38 只测序个体中四个标记的个体重叠情况；12 只失败个体的原因；AnsteObp1 那 120 bp 的选取标准与三型间的诊断位点表；bootstrap 重复次数与外群；树模型选择过程；引物退火温度以外的扩增效率与阳性对照；饲养小鼠的伦理批准。以上信息在正文与可见补充材料中均未给出。

DeepSeek
