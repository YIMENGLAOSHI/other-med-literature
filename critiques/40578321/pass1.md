# clusIBD：面向低质量样本、基于非定相基因型数据的稳健 IBD 片段检测（*Genomics, Proteomics & Bioinformatics*，2025）
证据基础：全文（*Genomics, Proteomics & Bioinformatics*，2025；DOI: 10.1093/gpbjnl/qzaf055，PMC 正文 HTML）

## 第一遍：研究方法与统计

### Table 1 的判定列是空的，分级规则实际上无法复现

「Relatedness classification」一节把整套分级逻辑交给 Table 1：「Following a decision-making process similar to KING, we inferred the degree of relatedness for each pair of individuals using the criteria in Table 1, and pairs with were assigned as unrelated.」可见文本中的 Table 1「The expected values of kinship coefficients and inference criteria for different relationships」只有两列有内容——「Degree of relatedness」与「Expected θ」（从 1/2 依次减半到 1/256，最后一行 Unrelated 为 0）——第三列「Cutoff」整列没有任何数值，而正文那句「pairs with ____ were assigned as unrelated」里的阈值也是空的。

这不是排版瑕疵，而是方法论文的要害。全文所有准确率、召回率、一致率（包括 31.37 %、14.07 %、65.71 % 这些被反复引用的核心数字）都建立在「某对样本被判成第几级」之上，而判级依赖三个 cutoff：一级与二级之间、各级之间、以及与「unrelated」之间。这三个 cutoff 取什么值、是否随错误率调整、是否与 KING 的默认值一致，文中一处都没有写。读者拿到代码可以读源码，但论文本身无法自证其分级标准；如果 cutoff 在真实数据上被放宽，准确率会随之变化，而文中没有任何敏感性分析。

### 阈值取三个候选中的最大值，其中 15 % 分位缺乏依据，且与「同卵双生 100 % 正确」自相矛盾

算法核心是给 Rohg 定一个阈值。「clusIBD algorithm」一节给出三个候选：KDE 双峰之间的谷底 tvalley；单峰情形下取「the 15th quantile (t15th) of the Rohg values obtained for each pair of individuals with only one peak」；以及由杂合率推算的 tuniversal。「The final threshold is the highest value among tvalley, t15th, and tuniversal.」

三处问题。其一，15 这个数字没有任何推导：为什么是 15 % 而不是 10 % 或 20 %，作者只说「theoretically only 15% of the genome can be identified」，这是把实现上的默认值反过来当成理论值——正确顺序应是先给出「单峰情形下可识别比例」的解析上界，再据此选分位点。其二，取三者最大值意味着系统性地偏向「少报 IBD」，这会压低召回、抬高精度，而文中只报告了召回与 accuracy 的组合结果，没有把这一偏置单独量化。其三，逻辑上说不通的地方在于：作者承认在同卵双生、亲子、同一个体这类「全基因组同质」的情形下「only 15% of the genome can be identified」，也就是 θ 会被低估到 1/2 的一半以下，按理应被判成二级而非同卵；但结果节又写「The recall rates for each type of relationship were 100% (18/18) ... for identical individuals」，18 对同一样本全部判对。若真只有 15 % 的基因组被识别，这 18 对是如何越过 cutoff 的，文中没有解释。

### 「随机抽取若干样本」估计杂合率，没有种子、没有样本数，结果不可复现

tuniversal 的估计方式是：「we randomly select several samples from the input data before the general analysis and calculate the heterozygote rate (He) for each window per sample」。「several」是几个？抽样是否分层？随机种子是多少？三者全无。这不是吹毛求疵：KDE 与随机抽样共同构成算法中唯一的随机成分，而全文没有一处报告重复运行的结果或运行间方差。一个以「robust」为核心卖点的工具，其阈值却依赖一次未记录的随机抽样，意味着同一份输入在不同机器上可能给出不同的阈值，进而给出不同的 IBD 片段与不同的亲缘判定。

与之相连的是 KDE 的前提。双峰判定要求同一对样本同时含 IBD 段与非 IBD 段，且两峰可分辨；但在本文最看重的两类真实数据上，这个前提都不成立。人工低质量样本是「六个供者组成的一个多代家系」，18 份样本两两之间「were related to each other」（作者自己在解释 IBDseq 失效时写了这句），全部 153 对没有一对是真正的无关个体；古 DNA 那 30 份同样来自一个五世代家系，另加 8 名「unrelated」，但经过滤后只剩 30 人。在这种「几乎人人相关」的样本里，Rohg 分布不会有清晰的双峰，KDE 只能落到单峰分支，即退化为 15 % 分位规则。作者用一句「we also see only one peak」带过，没有给出这些真实数据上阈值到底落在哪里、与模拟数据相差多少。

### 基准比较对自家方法扫参数、对竞品用默认值

「IBD segment detection」一节明确写「The default options for all four methods were used throughout the analyses, unless otherwise specified」，但「unless otherwise specified」在 clusIBD 这一侧被用得非常充分：窗宽从默认的 150 个 SNP 一路扫到 300 与 500，古 DNA 的一致率因此从 0.50 % 升到 3.02 %，再升到 14.07 %，作者自己的措辞是「approximately 6 and 30 times higher than with the default settings」。也就是说，本文最亮眼的古 DNA 结果来自一次参数扫描，而 IBIS、TRUFFLE、IBDseq 始终停在默认值。

这构成典型的基准偏置。一个工具在参数扫描中取最好的一档，与竞品在未调优的一档比较，得到的差距不能归因于算法本身。更严重的是，作者在讨论中恰恰用「IBIS 允许用户提高可接受错误率但并非 error-aware」来论证「simply increasing the acceptable error rates ... increases the risk of false positives」——这个论证只有在双方都经过同等调优时才成立。若要支撑「clusIBD 在高错误率下更优」，至少应给出竞品在其最优参数下的包络曲线。

### 真实数据里没有真阴性，31.37 % 的「准确率」缺少基线，也没有置信区间

「Kinship inference of poor-quality DNA」一节报告：「clusIBD achieved the highest accuracy (31.37%), followed by TRUFFLE (18.30%), IBIS (8.50%), and IBDseq (0%)」。同段给出的配对构成为「36, 18, 9, 18, 27, 18, and 9 pairs of first- to seventh-degree relationships, respectively, as well as 18 pairs of identical samples」，这八项相加恰为 153 对，正好等于 18 份样本的两两组合数 C(18,2) = 153——也就是说这个数据集里没有一对无关个体。

由此可以做一个文中没有做、但读者应当做的算术：若一个分类器把全部 153 对一律判为「一级」，它的准确率就是 36/153 ≈ 23.5 %。clusIBD 的 31.37 % 相对这个常数基线只高出约 8 个百分点，而文中把它写成对三个竞品的压倒性优势，没有提供任何基线、随机水平或置信区间。153 对样本上 31.37 % 的二项 95 % 置信区间约为 ±7 个百分点，与 23.5 % 的基线区间相接。缺少这层比较，「highest accuracy」这一表述的说服力被大幅高估。同一节还没有任何重复实验与误差棒：每个数字都是一次运行的点估计。

### 断点偏差随错误率升高而减小，这一反常趋势未被解释

「IBD segment detection」一节写：「Owing to random matches at SNP sites of non-IBD segments, clusIBD (also IBIS and TRUFFLE) tended to underestimate the start positions and overestimate the end ones ... Nevertheless, the median difference between estimated and actual breakpoints for clusIBD was less than 0.5 Mb and the difference decreased with increasing genotyping error rates, resulting in a slightly higher len.accuracy」。

错误率越高、断点反而越准，这在直觉上应当相反：噪声增大只会让边界更模糊。唯一说得通的机制是阈值随错误率一起放宽，使片段被系统性地拉长，而「低估起点、高估终点」本身就是拉长，两者叠加后中位偏差反而缩小。若如此，这就不是精度提升，而是偏置与噪声互相抵消——作者用「resulting in a slightly higher len.accuracy」把它写成优点，却没有做那个能区分两种解释的对照：看偏差的绝对值分布（而非中位数）是否也同步收窄，以及 len.accuracy 的分母（报告长度）被拉长后是否人为变好。

### 无法核实（需补充材料）

Table 1 中三档 cutoff 的具体数值；「pairs with ____ were assigned as unrelated」所缺的阈值；tuniversal 公式中「randomly select several samples」的样本数与随机种子；模拟数据每个长度×错误率组合的重复次数与置信区间；真实低质量数据上 KDE 实际落入哪个分支、阈值数值；古 DNA 中「concordance rate」的分母（435 对还是仅相关对）；IBIS、TRUFFLE、IBDseq 在其最优参数下的成绩；缺失率上限 50 % 对 Rohg 的系统性影响。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
