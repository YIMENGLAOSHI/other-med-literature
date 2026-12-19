# 生活方式与遗传因素修饰人类甲基化组上的亲源效应（*EBioMedicine*，2021）
证据基础：全文（*EBioMedicine*，2021；DOI: 10.1016/j.ebiom.2021.103730，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 标题承诺的是"甲基化组"，交付的是三个 CpG

标题是"Lifestyle and Genetic Factors Modify Parent-of-Origin Effects on the Human Methylome"。候选池来自作者前作界定的 399 个独立 CpG（对应 586 个位点）与 2372 个 POE-mQTL 对，最终落在 Table 1 的是三个 CpG：cg18035618（GNAS）、cg21252175（ZNF609 3′UTR）、cg22592140（MEST）。

三比三百九十九，约 0.75%。摘要写得很老实（"modifiable-POE-regulated CpGs, N=3"），标题却没有这层限定。在以"组"（methylene）为单位的标题下，读者预期的是一个层面的现象，得到的是一次小规模的、经过极严格多重校正后仅存的少数信号。

这不是说三个位点没有价值。GNAS 与 MEST 都是已知的印记基因，两个 CpG 落在印记控制区与亲源差异甲基化区内，这使它们成为合理的候选。但"甲基化组可被修饰"这一命题需要的是分布性的证据——例如交互效应在全体 POE-CpG 中的效应量分布与零分布的比较，而不是三个通过了最严阈值的点。Fig. 3a 给出的是这三个位点的方差分解（交互项解释 1.0% 到 2.2%），没有给出其余三百余个位点的同一分布，因此读者无法判断这三个是"分布右尾"还是"孤立离群"。

### 两处"首次"，都建立在一个自定义的概念上

讨论里出现两次强度很高的新颖性声明。第一次："Here, for the first time, our study reported that smoking could also affect DNA methylation variation indirectly through interaction with a non-additive genetic effect, POE"。第二次："Importantly, for the first time we showed that besides direct effects, these genetic factors could introduce indirect regulatory effects on DNA methylation levels through interactions with POE"。

这两句成立与否，完全取决于"POE×环境交互"这个框架是否此前无人做过。文中给出的文献基础是一例个案研究（lncRNA nc886 的印记状态可被遗传变异、母亲营养与母亲年龄调节），以及作者自己 2019 年的 mQTL 定位工作。以一个个案加一篇自引为背景，声明"首次"，需要一次系统检索来支撑，而文中没有检索式、数据库或截止日期。"首次"的对象也被界定得很窄（"through interaction with a non-additive genetic effect"）——把新颖性寄托在统计项的构造方式上，而不是生物学发现上，这种声明很容易在下一个更细的限定下被推翻。

真正需要被检验的是生物学层面的新意：吸烟是否改变印记基因位点的等位特异性甲基化。这一点本文只提供了一个位点（cg18035618，且只在"current smokers displaying larger contrast"这一层描述上），没有等位特异性的直接测量（没有用焦磷酸测序或亚硫酸盐克隆区分两个等位）。

### 亲源推断是整个论证的地基，准确率只有一句"high accuracy"

POE 的定义要求知道每个杂合子的两个等位分别来自父亲还是母亲。本文的做法是：`GS:SFHS cohort` 一节写"there were 7139 offspring with at least one of their parents genotyped in GS:SFHS, which allowed us to successfully infer parent-of-origin allelic inheritance of all imputed common SNPs in 7106 offspring with high accuracy"，`Population samples` 又写"7106/19994 have the parent-of-origin allelic inheritance of all imputed common SNPs successfully inferred with high accuracy"。

"high accuracy"是全文对这项关键步骤唯一的质量描述。没有准确率的定义（是等位召回率还是个体层面的完全正确率）、没有验证方式（是否与三人组的孟德尔传递一致性比对）、没有错误率对交互检验的影响评估。这项推断的错误会直接表现为 POE 变量的符号错误，而符号错误在交互模型里的后果不是随机噪声，是把真实的 POE 抹平并稀释交互项。

还有一层：只有"至少一位父母被测"的子代才能推断，这就把样本限制在三人组或双人组家庭。这类家庭在苏格兰的世代研究里并非随机样本——参与家庭研究的人往往更健康、更年轻、教育程度更高。2315 人的可分析样本因此是一个双重选择后的子集（有甲基化、有亲源相位），而全文没有对选择偏倚做任何讨论，也没有与 GS:SFHS 全体 19994 人做基本特征比较。

### 交互项解释 1% 到 2% 的方差，结论却给到了个体化用药

`Results` 写"the POEmQTL x Modifier interaction effect explaining between 1.0% to 2.2% of their methylation variation"。讨论的后半段却写"DNA methylation has been proposed as promising regulatory target for pharmaceutical interventions, but for any clinical application relating to CpGs subjected to modification effects, it would be necessary to consider both genotype and environmental exposures when tailoring any intervention"。

从"三个 CpG 上 1% 到 2% 的方差"到"任何涉及这类 CpG 的临床应用都需要同时考虑基因型与环境暴露"，中间没有任何桥。首先，1% 到 2% 的方差解释比例意味着即使完全掌握修饰因子，能预测的甲基化变异也只有这一小部分；其次，这三个位点的效应量从未在独立队列中重复（复现集是同一队列的另一批，同一国家、同一招募框架）；再次，"pharmaceutical interventions"针对甲基化在本文里没有任何实验或干预数据支持。

同一段还给出了一个具体例子："carriers who are also current smokers display the lowest methylation level of the CpG (Figure 5a)"。这是一个分组描述，不是干预效应，也没有剂量或戒烟后的变化数据。把它写成"tailoring any intervention"的依据，是把横断面的分组差异当成了可操作的调节。

### 环境修饰因子的时点未知，横断面数据无法确定方向

作者自己写下了这条限制："the exact time window or developmental stage in which each environmental modifier exerted their influences remains unknown"。这句话的分量比它所在的位置更重。

甲基化与吸烟的关系是双向可通的：吸烟改变甲基化（已有大量证据），而甲基化也可能影响吸烟行为（通过基因表达影响奖赏通路）。本文的交互模型把吸烟放在修饰因子的位置，前提是吸烟在时间上先于甲基化状态。采血与问卷同期（HUNT 系研究的设计），甲基化测于 2016 与 2019，吸烟是"lifetime smoking status"，两者无法排出时序。

更麻烦的是"lifetime"这个变量本身：它把当前吸烟、既往吸烟与从不吸烟合并成一个序次变量，而这三个类别在甲基化上的差异既有剂量效应也有时间效应（戒烟后部分位点会回复）。用一个序次变量做交互，得到的"修饰效应"可能只是三组之间甲基化方差不同（当前吸烟者的甲基化分布更分散，因而杂合子之间的对比看起来更大）。这一点可以由 Fig. 5a 的描述部分印证："the contrast in methylation levels of cg18035618 between heterozygotes of the mQTL is largest in current smoker group"——对比更大，既可能是交互，也可能是方差更大。

### 遗传修饰因子被读成"新的通路"，但它们只是遗传决定的表达水平

三个遗传修饰因子是 SIRT1、TET2、KDM1A 的预测表达水平，由 PrediXcan 从生殖系变异推算。作者对这一点的性质说得准确："they represent the proportion of mRNA variation determined by germline genetic variation, which is constant and stable throughout the life"。

紧接着的推论却越过了这句话。讨论写"Our result revealed a new potential path of variation in this gene to introduce molecular differences"，并在前一段写"our results provided human-study evidence in vivo for the role of these machinery genes in POE-related methylation variation"。一个终生恒定、由遗传决定的表达预测值，与 POE 的交互只能说明"遗传背景改变了 POE 的幅度"，也就是上位效应（epistasis）。它不能说明这些酶在体细胞里对印记维持起了什么作用，也不能说明调控它们的活性会改变甲基化。

Table 2 和那一段"POEmQTL x SNP"分析其实给出了更诚实的版本：把预测表达替换成构建预测模型所用的单个 SNP 后，交互仍然显著，而"the interaction effects at the genetic-modifier-level (POEmQTL x ModifierGenetic) were reduced to a non-significant level, suggesting the leading role of POEmQTL x SNP underlying the significant interaction effect from genetic modifiers we detected here"。这句自陈的含义是：所谓"基因表达修饰 POE"可以完全由一两个 SNP 的统计交互解释，不必涉及表达量。作者把它写成了对机制的"定位"（"The localization of the genetic-based modification effect at regulatory SNPs ... strongly supports this"），但同一段数据同样支持一个更平淡的解释：这是一个局部的上位效应，与 mRNA 水平无关。

### 单一组织、单一年龄段、单一族群，外推到"早期生活应激与晚年健康"缺三级台阶

样本是 18 至 56 岁（"34.5(18-56) in discovery set"），平均 34 岁；组织是全血；人群是苏格兰居民。讨论的落点却是"this newly uncovered class of vulnerable POE-CpGs may play an important role in connecting early life stress, variations in genetic background and later life health issues"。

这三步各有缺口。早期生活应激：文中唯一的早期变量是出生体重、妊娠周数与母系信息（"birth-related phenotypes (birth weight, gestational age, etc.)"），而妊娠周数的关联只到校正后 P = 0.056。晚年健康：样本最年长者 56 岁，HDL 与吸烟是仅有的两个过线表型，没有任何疾病终点。组织：全血中的印记甲基化能否代表脑或代谢组织，文中没有讨论，而 GNAS 与 MEST 在中枢神经系统的作用恰恰是这两个基因最著名的部分。

讨论还写"One of the machinery genes, SIRT1, has been well known for its role in mental health disorders such as depression"，把一个与本文数据无关的文献背景放进结果解释里，很容易让读者以为本文提供了 SIRT1 与精神疾病之间的证据。

### 无法核实（需补充材料）

亲源推断的准确率与验证方法；2315 人与 GS:SFHS 全体 19994 人的特征比较；三个 CpG 在其余 396 个 POE-CpG 中的效应量分位；三个位点的等位特异性甲基化测量；戒烟者的分层结果；修饰因子与甲基化的时序证据；SIRT1/TET2/KDM1A 的实测表达（本文全部为预测值）；ORCADES 与 GS 的族群构成；`Table s11` 中杂合子人数；三个位点在其它组织（脑、脂肪）中的 POE 是否成立。以上几项分别对应"POE 是否被正确编码""样本是否有代表性""三个位点是否特殊""机制是否涉及表达量""外推是否有依据"五个断言，正文均无对应材料。

DeepSeek
