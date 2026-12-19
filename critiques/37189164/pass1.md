# 全表型分析识别出亲源效应依赖的甲基化组与人类衰老速率之间的关联（*Genome biology*，2023）
证据基础：全文（*Genome biology*，2023；DOI: 10.1186/s13059-023-02953-6，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 三个 CpG 数在同一篇文章里并行了三层

`Results` 开头写"The list of 984 POE-CpGs was extracted from Zeng et al."，接着写"Among them, 943 POE-CpGs passed the quality control"，`Methods` 又写"the pre-adjustment did not converge for 9 out of the 943 POE-CpGs, we only included the remaining 934 POE-CpGs"。

三层筛选各有各的理由，本身无可指摘，问题在于摘要写的是"943 POE-CpGs (Ntypical = 560, Natypical = 383)"，而实际进入关联检验的是 934 个（142 个性状 × 934 = 132,628 次检验，这个数字与摘要的 943 不一致）。同时 `Results` 描述亚组时把变量名写错："the atypical POE-CpGs (NQCed_typical = 383)"——括号里的变量名是 typical，数字是 atypical 的 383。读者若要复算富集比例（"the atypical group only accounted for 40.6% of the total POE-CpGs"），383/943=40.6% 对得上，但如果按 934 算是 41.0%。用哪个分母，摘要与结果段没有统一。

### "富集"是用 P 值的秩和检验做的，不是用效应量

`Methods` 写："The Wilcoxon rank sum test was then applied to each phenotype to test whether the P values of the POE-CpG-specific methylation-phenotype associations ranked significantly differently from the P values of associations for the rest of methylome."。

这一步决定了全文"atypical POE 在衰老、智力、父母吸烟上富集"的核心表述，但它比较的是 P 值的分布，不是效应量的分布。P 值是效应量与标准误的比值，而在一个固定的样本量下，标准误由该位点甲基化值的方差决定。两个位点即使真实效应相同，方差大的那个也会给出更小的 P 值。于是"P 值秩更靠前"既可能是效应更强，也可能只是方差更大——这两种解释对结论的含义完全不同，而本文没有做任何区分。

### 熵的差异被报告了，却没有从效能这一侧处理

Fig. 9a 的结果是：atypical POE-CpGs 的 Shannon 熵显著高于全甲基化组、高于 Horvath 与 Hannum 时钟 CpG、略低于 DNAmTL CpG。作者把这当作"这些位点更异质、更容易随年龄丢失信息"的证据。

同一组数字还有另一种读法。Shannon 熵在 beta 接近 0.5 时最大、接近 0 或 1 时最小（`Results` 自己写了这一点），而 beta 接近 0.5 的位点方差最大。在 5081 例的样本里，方差大的位点检验效能最高，最容易越过 4.33×10⁻⁵ 这个阈值。因此"atypical POE-CpGs 的关联更富集"与"atypical POE-CpGs 的熵更高"这两件事，在统计上是同一件事的两种表述的可能，无法从现有分析中排除。要分开它们，需要按方差或熵分层后比较效应量，或用效应量与标准误的联合分布做富集检验。全文没有做。

### 位点清单本身就来自与发现集重叠的样本

`Results` 写"The list of 984 POE-CpGs was extracted from Zeng et al.. Those CpGs ... were identified using overlapping samples with the current discovery dataset."，`Discussion` 的局限性第一条也承认了这一点。

这意味着 984 个位点是"在包含发现集的样本里被选出为异常"的，而现在的全表型扫描又在同一个发现集里检验它们是否与 142 个性状相关。位点选择与关联检验共用样本，选择阶段的抽样波动会被带进检验阶段。作者的应对是用 batch 2 复现（4445 例，与 batch 1 无亲缘关系），这一步是有效的，但它只能保证"关联可复现"，不能修复"这 943 个位点为什么被选中"这一问题——后者恰恰是"POE 甲基化组"这一构念的全部经验基础。

### 模块分析的自由度对不上

`Results` 写"Six and eight 'consistent modules' were identified for the atypical and typical POE-CpG groups, respectively"，即 14 个模块；"Using the discovery dataset, 30 and 5 significant module-PC-phenotype associations were identified"。

`Methods` 给出的检验数是"the Bonferroni method was used in the multiple testing correction (Ntest_discovery = 3199, Ntest_replication = 35)"。14 个模块 × 142 个性状 = 1988 个"模块×性状"对，若每个模块取若干个满足条件的 PC，总数可以到 3199，但正文从未说明每个模块保留了几个 PC、这些 PC 解释了多少方差、3199 这个数是怎么加出来的。而复现阶段只有 35 次检验，与 3199 的比例是 1:91，说明复现只针对已显著的 35 个组合——这一点方法段没有明说，读者要自己反推。

### 年龄分层的组间比较被写成"paired test"

`Methods` 写"For each aging-associated POE co-methylation module, the connectivity among constituent CpGs was measured using the pairwise Pearson correlation ... The connectivity difference between any two age groups was tested by the Wilcoxon rank sum test (paired test)"。

六个年龄组（18–27、28–37、38–46、47–56、57–65、66–94 岁）是不同个体构成的横断面分层，组间不存在配对关系。若真按配对检验做，配对的是什么单位（CpG 对？相关系数？）也没有交代。这一处直接影响 Fig. 7a 的结论——"mean of the absolute correlation: 0.163 (0.156–0.171) for the 18–27y group and 0.315 (0.305–0.326) for the 66–94y group"这两个数之间的差异是否显著、用什么检验得出的，读者无法判断。

### 发现阶段 115 个、复现 98 个、验证 92 个，三个数在方法段的标记互换了

`Results` 的链条是：发现阶段 115 个组合超过阈值 → 复现阶段 85.2% 复现（"Nreplicated = 98"）→ CpG outcome 模型验证 94%（"Nvalidated = 92"）→ 92 个称为"high-confidence associations"。

`Methods` 对应的句子却是："The FDR method was used for multiple testing correction (Ntest_discovery = 98, Ntest_replication = 97)"。98 在结果里是复现数，在这里被标成发现数；97 这个数在结果里从未出现。这两个数字若按字面理解，等于说发现阶段只检验了 98 次、复现阶段 97 次，与"934 × 142 = 132,628"完全冲突。方法段与结果段的编号在此错位，读者无法确定 FDR 是在哪个检验族上做的。

### 无法核实（需补充材料）

984 个 POE-CpGs 在 Zeng et al. 中的筛选阈值与样本重叠比例；934 与 943 两个分母在富集分析中各自的使用位置；Wilcoxon 富集检验是否做过方差或熵的分层；142 个性状之间的相关性结构（15 个类别内部高度相关，未做校正）；24 个"一致模块"各自保留的 PC 数与解释方差，以及 3199 这个检验数的构成；年龄分层比较实际使用的检验与配对单位；交互检验（Pinteraction = 2.2 × 10⁻⁸）的模型设定；以及 batch 1 与 batch 2 之间批次效应的处理方式（两批相隔两年、分别处理）。以上决定了"atypical POE 富集"是生物学信号还是统计假象，正文与补充材料目录中均无。

DeepSeek
