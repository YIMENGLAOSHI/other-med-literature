# 全表型分析识别出亲源效应依赖的甲基化组与人类衰老速率之间的关联（*Genome biology*，2023）
证据基础：全文（*Genome biology*，2023；DOI: 10.1186/s13059-023-02953-6，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### "atypical" 是一个"没有检出"的类别，不是被证实的实体

全文最重要的分类是 typical 与 atypical。`Background` 给出的定义是操作性的：typical POE-CpGs 指"specific regulatory SNPs (POE-mQTLs) have been identified"，atypical 指"have no identified POE-mQTLs, and they are not enriched in known imprinted regions"。

也就是说，atypical 的定义是"我们没有找到 mQTL"。作者自己列了两种可能："either small POE-mQTL (imprinting) effect not yet detected due to the lack of power, or early familial environmental effects introduced by the parents"。第一种可能是纯粹的统计现象——位点仍受遗传印记调控，只是样本量不足没检出；第二种才是本文要论证的生物学机制。

全文的结论完全押在第二种上（"the atypical POE-influenced methylome and aging"），却没有做任何能区分两者的分析：没有报告这些位点上 mQTL 检验的效能，没有报告效应量的上界，也没有在更大样本的 mQTL 数据里复检。一个由"未检出"定义的类别，被当成了一个有独立生物学身份的类别来讨论，这是本文最根本的构念问题。

### 标题与摘要说的是"速率"，测的是横断面的残差

标题写"the rate of aging"，摘要写"the rate of aging"，结论写"adult aging"。而"衰老"这一侧的操作化定义是：`Methods` 把 PhenoAge 与 DNAmTL 分别对年龄和年龄平方做回归，取残差作为 acceleration；正文再把这个残差读成"偏快或偏慢的衰老"。

残差是横断面的位置量，不是速率。它测的是"同龄人之间谁的表观年龄更大"，而不是"谁的衰老更快"——后者需要同一个体在两个时点的变化量。作者在 Fig. 8 里做了年龄分层，看到 cg01331772 的甲基化只在 18–27 岁随年龄上升、中年之后不再相关，而在老年组才与 DNAmTL acceleration 相关，于是用"关联模式随生命阶段变化"来解释。这确实比单一的横断面相关更细致，但每一层内部仍是横断面的，层与层之间的差异同时包含队列效应与选择效应，无法分离成"速率随年龄变化"。

### 最强的信号是吸烟，而吸烟不是早年暴露

`Results` 的关联构成是：父母吸烟暴露、生活方式、智力、衰老四个类别贡献最多；单个性状里"Smoking status and DNAmTL acceleration were the most associated phenotypes"。举例的位点也集中在已知的吸烟相关 CpG 上：cg14391737（PRSS23）、MYO1G 的三个位点、CYP1A1/CYP1A2 的七个位点。

这些位点在既往的甲基化关联研究里被反复报告为吸烟标志物，本文自己也承认"was in line with the previous MWAS papers that identified cg14391737 as a smoking- and lung-cancer-associated CpG"。问题在于：本文的因果叙事是"早年事件 → 表观组 → 成年健康与衰老"，而贡献最大的暴露是成年期的本人吸烟。母系吸烟才是早年暴露，父母生育年龄也是早年变量，但"Smoking status"（本人）在 Fig. 3c 里排在最前。

于是"atypical POE 甲基化组富集于早年暴露"这一结论，实际上是把"这些位点对吸烟敏感"与"这些位点对母系吸烟敏感"合并计数后得出的。前者与早年无关，后者才是本文要的。`Results` 没有把这两类暴露的贡献拆开，Fig. 3a 的类别排序把"parental smoking exposure"与"lifestyle"并列，读者无法判断去掉本人吸烟后还剩多少。

### 结局是甲基化派生的时钟，暴露也是甲基化

circularity 的风险在三处出现。第一处，PhenoAge 与 DNAmTL 都由一组 CpG 的甲基化值加权算出，本文再用单个 CpG 的甲基化去和这两个时钟的残差做关联——凡是参与时钟构建的 CpG，与时钟残差的关联是算法保证的，不是发现。作者提到"There were only 10 CpGs labeled as both POE-CpGs and clock CpGs"，用这个数字来降低担忧，但 10 个足以产生影响，且没有做剔除这 10 个位点后的敏感性分析。

第二处，Fig. 10 的置换检验显示 atypical POE-CpGs 与四个时钟的组成 CpG 相关性显著高于随机抽取的同规模 CpG 集。这条结果被写成"intrinsically connected"的证据，但它同时也可以被读成"这两组 CpG 有共同的方差来源（例如都富集于活跃调控区、都对细胞组成敏感）"。置换检验保持了"整体相关结构"（"keeping the overall correlation structure of the true POE-CpG set"），却无法排除这种共同结构。

第三处，`Methods` 在生成模块 PC 时把年龄、年龄平方、性别、吸烟、细胞比例都预先校正掉了，唯独在检验衰老表型时不校正年龄与年龄平方。这个处理是对的，但它意味着"模块 PC 与 DNAmTL acceleration 的关联"是在一个已经被大量校正过的残差空间里做的，效应量的可解释性很弱。

### 横断面的"随年龄连接度上升"无法与生存偏倚分开

Fig. 7a 的核心数字是模块内平均绝对相关从 18–27 岁的 0.163（0.156–0.171）升到 66–94 岁的 0.315（0.305–0.326）。作者用这个来说明"模块在老年期变得更加自我连接"。

`Discussion` 的局限性第二条承认了生存偏倚，并给了一个辩护："the methylation connectivity of that module has already started to increase at young age (Fig. 7)，which suggests that the overall increasing trend is less likely to suffer from the survival bias issue"。这个辩护只对趋势的起点有效，对趋势的陡度无效：若高龄组是经过选择的幸存者，组内异质性会下降，而组内异质性下降本身就会抬高任意两个位点之间的相关系数——这与"连接度随年龄上升"是同一个现象。文中没有报告各年龄组的甲基化方差或 beta 值分布，无法判断这一条。

### 从苏格兰人群到"人类"的外推只有一句话

`Discussion` 的局限性第一条写"The associations we reported were discovered and replicated in a Scottish population"，这是诚实的。但摘要与结论都写"in humans"，标题也是"in humans"。

样本是 GS:SFHS 的 9526 名苏格兰成年人，全血 DNA、18 至 94 岁。全血甲基化受白细胞组成支配，作者校正了六类主要血细胞比例，但局限性第三条承认"the proportions of rare cell types can vary substantially across age groups but are difficult to estimate"。这一条对衰老研究尤其致命：老年人的造血克隆构成与年轻人不同，克隆性造血本身就会改变全血甲基化图谱，而这一效应与"表观遗传漂移"在数据上难以区分。全文没有做排除克隆性造血的敏感性分析。

### 早年暴露的证据只有两个变量

被当作"early exposures"的只有母系吸烟与父母生育时的年龄，两者都来自"data linkage with historic Scottish birth cohorts for a subset of GS:SFHS participants"。子集多大、链接成功率多少、母系吸烟是回顾性问卷还是出生记录，正文都没有给。

而"early development of origin"这个假说要成立，需要的是出生体重、孕期营养、童年逆境、社会经济地位等一整套变量，以及它们与成年甲基化的时序关系。本文有 142 个性状，其中早年暴露只有两个，作者在局限性第四条也承认了这一点（"our analyses on effects from early environmental exposures on POE-CpGs were largely limited to parental smoking"）。承认归承认，摘要的"provide new evidence for the 'early development of origin' hypothesis"仍然超出了这两个变量能承载的分量。

### 无法核实（需补充材料）

atypical 位点上 mQTL 检验的效能与效应量上界；剔除 10 个共享时钟 CpG 后的敏感性分析；剔除本人吸烟相关位点后的富集是否仍成立；各年龄组的甲基化方差与 beta 分布（用于判断连接度上升是否由异质性下降引起）；克隆性造血的排除（如基于体细胞突变的 CHIP 判定）；出生队列链接的子集规模与母系吸烟的采集方式；142 个性状中"父母寿命"的来源与准确性；以及 batch 1 与 batch 2 之间的批次效应是否在两批合并后重新处理过。这些决定了本文的"早年起源"叙事能否成立，正文与补充材料目录中均无。

DeepSeek
