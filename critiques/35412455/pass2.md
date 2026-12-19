# 整合异构体水平 eQTL 的条件基因关联框架 eDESE 发现精神分裂症新易感基因（*eLife*，2022）
证据基础：全文（*eLife*，2022；DOI: 10.7554/elife.70779，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 基因列表大小不同，绝对数比较掩盖了比例上的劣势

「Potential susceptibility genes identified by eDESE:isoform were supported by more published studies」一节写：「135 genes for S-PrediXcan, 170 genes for eDESE:gene and 247 genes for eDESE:isoform had at least one search hit」。这三个数字对应的基因列表大小分别是 391、633 与 854。换算成比例：135/391 = 34.5%，170/633 = 26.9%，247/854 = 28.9%。也就是说，按"被文献支持的比例"排序，S-PrediXcan 反而最高，eDESE:isoform 只比 eDESE:gene 高两个百分点。本文用绝对数做比较，得出的结论是"eDESE:isoform 的基因得到更多文献支持"，而比例恰恰指向相反的方向。同一节还有一处相关：eDESE:dist 的 67/205（32.7%）对 MAGMA 的 170/619（27.5%），这一组比例的方向对 eDESE 有利，但作者在同一段里混用了绝对数与比例，读者很难分辨哪一句依据的是哪一种。

### "更多 GO 富集条目"在很大程度上是列表变大的副产品

Table 4 与相关段落的核心论证是：eDESE:isoform 的基因富集到更多"神经元、树突或突触信号"相关的条目，而 S-PrediXcan 的基因常常富集不到任何条目（表中多处写成「-」）。但富集分析的检出能力随列表长度上升：391 个基因与 854 个基因在同样的背景集下做超几何检验，后者的功效天然更高。作者自己在另一处的观察恰好印证了这一点——「the 55 genes commonly identified by the three models were enriched with no GO term. Furthermore, the 240 unique genes identified by S-PrediXcan were also enriched with no GO term」，而「the 524 unique genes identified by eDESE:isoform were enriched with a considerable number of GO terms」。55 个基因富集不到条目，524 个基因富集到很多条目，这两件事首先反映的是样本量而非生物学。要做公平比较，应当把三组基因随机抽到同样大小后重复富集，或报告在相同列表长度下的富集结果。

### 全文没有独立的实验验证，也没有外部队列复现

作者在局限性中写：「these potential susceptibility genes identified by eDESE lacked systematically experimental validation」。这句话是诚实的，但它意味着本文对"新易感基因"的全部支撑都是计算层面的：GO 富集、PubMed 文本计数、DGIdb 的药物—基因互作、WGCNA 共识模块富集。这四项都属于"生物学合理性"的旁证，而不是"该基因与精神分裂症存在真实关联"的独立证据。尤其文本计数这一项存在结构性偏倚：被研究得越多的基因，PubMed 命中越多，而 eDESE:isoform 因为列表更大、包含更多已知基因，自然更容易命中。真正的验证应当来自独立 GWAS 的重复、独立 eQTL 资源中的复现，或实验（如 iPSC 神经元中的表达与表型）。本文的基因列表放在 Supplementary file 1ag 与 1h 中"供后续研究评估"，这是一个合理的姿态，但它把验证的责任完全转移给了读者。

### "五个脑区"是用投票法选出的，而不是推断出来的

组织优化的做法是：先由 eDESE:dist 得到十三个脑区全部显著；再由 eDESE:gene 与 eDESE:isoform 分别判断"脑（十三个区作为整体）"是否显著；最后取三种模型都判为"是"的脑区，得到五个。作者把这称为「the principle of 'wisdom of the crowds'」。这里的问题是：投票的规则（必须三票全票通过）是人为设定的，换一个规则（两票通过）会得到完全不同的脑区集合；而 eDESE:gene 在十二个脑区都判"是"、eDESE:isoform 只在五个判"是"，最终结果的形状实际上由 eDESE:isoform 单独决定。作者用"skeletal muscle 与 skin 未被判为显著"来说明这一流程有判别力，这是一个有用的阴性对照，但它只说明"流程不会把所有组织都判为显著"，不能说明被选中的五个就是真实的责任组织。更要紧的是，讨论中承认「four of the five optimized brain regions … were also reported by the Schizophrenia Working Group of the Psychiatric Genomics Consortium」——四个脑区与既有共识重合，这既是支持，也意味着"新发现"的部分只有一个脑区。

### 审稿人提出的两条核心质疑，正文只用一段局限收束

文本附带了完整的审稿记录。Reviewer #3 提出两点：其一，「conditional analysis may not be the best approach for this type of problem」，并给出"基因顺序决定结果"的具体反例；其二，「I remain unconvinced that the tests are calibrated under current choice of c」，并指出「optimal choice of c depends greatly on LD and effect size, and for variants with small effects (OR < 1.4 …) the range of optimal c is wide」，建议改用 c=1.8。作者对第一点的回应是承认"条件分析不适合 fine-mapping"，并说明本文用基因选择性表达分数来排序以缓解；对第二点的回应是"c=1.8 会导致更高的假阳性率，所以我们选了更保守的 1.432"。这两条回应都写在审稿回复里，正文只在局限段加了"c 值仍是经验性的"一句。读者若只读正文，不会知道这两条质疑的存在与分量；而它们恰好指向本文方法的两处软肋——基因顺序敏感性与 c 的校准。

### 无法核实（需补充材料）

在相同列表长度下重做 GO 富集的结果；按比例而非绝对数比较的文献支持率；独立 GWAS 或独立 eQTL 资源中的复现；两票规则下的脑区集合（敏感性分析）；基因顺序随机化后的条件分析结果；c 值敏感性分析（1.2、1.6、1.8 下的基因数）；eQTL 阈值改为更严格（如 p<1e-5）后的基因数与富集结果。以上正文均未提供，本批判无法核实。

DeepSeek
