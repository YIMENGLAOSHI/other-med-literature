# circTmeff-1 在小鼠吗啡成瘾记忆形成中的作用（*Cells*，2023）
证据基础：全文（*Cells*，2023；12: 1985；DOI: 10.3390/cells12151985）

## 第一遍：研究方法与统计

### RNA-seq 差异分析的样本量严重不足

作者在 NAc 组织的 RNA-seq 中只使用了 n=3 个生物重复/组（Methods 写"n = 3 samples per group"）。circRNA 差异分析比线性 mRNA 更不稳定——circRNA 的总体表达量通常较低（因为 backsplicing 的效率远低于正常剪接），n=3 在 DESeq2 这种基于负二项分布的分析框架下，估计离散度（dispersion）的精度极低，大量 circRNA 会被误判为"差异表达"或被过滤掉。

正文只展示了 circTmeff-1 一个 circRNA，没有展示差异分析的完整流程：用什么阈值筛选（log2FC ≥ ? + FDR ≤ ?）、筛到了多少个候选 circRNA、为什么只选 circTmeff-1 做深入验证。这个选择过程完全不透明——如果只是选了 qPCR 验证时差异最大的那一个，那就是典型的"数据挖掘后挑选显著结果"的选择偏倚。

### circTmeff-1 的 knockdown 效率未报告

作者用 AAV 载体在 NAc core 和 NAc shell 中分别敲低 circTmeff-1（Methods 写"adeno-associated viruses"用于 knockdown），但全文没有给出：（1）AAV 的血清型（是 AAV2/9 还是其他？不同血清型在 NAc 中的转导效率差异很大）；（2）注射的病毒滴度和体积；（3）knockdown 效率的 qPCR 验证结果（knockdown 后 circTmeff-1 的表达量下降了多少？有没有同时干扰到线性 Tmeff-1 mRNA？）。

circular RNA 与它的同源线性 mRNA 共享大部分序列，用常规 siRNA 或 AAV-miRNA 很难做到特异性靶向 circRNA 而不影响线性 mRNA。Methods 提到"circRNA-specific shRNA"但没有说明设计原理——是靶向 backsplicing junction 的独特序列吗？如果是，那应该用 divergent primer 做 qPCR 来特异性检测 circRNA，而用 convergent primer 检测线性 mRNA 来证明没有干扰。正文的 qPCR 设计方法也没说。

### 行为测试的样本量与统计方法

每种行为测试（CPP、Light-Dark Box、Locomotion、Barnes Maze）的每组小鼠数量没有在 Methods 中统一给出——Results 部分才零散出现，比如 knockdown 实验中"n = 12 for each group"。CPP 的评分是"post-training time − pre-training time"，但作者没有报告：（1）在 T0 预测试中剔除了 CPP > 150 s 的小鼠——这个阈值是怎么定的？标准做法是剔除 CPP 差异超过总时间 15-20% 的小鼠；（2）CPP 评分的统计方法——如果是重复测量（同一组小鼠 pre vs post），应该用配对 t 检验，正文没说用了什么检验；（3）多重比较校正——同时做了吗啡、可卡因、甲基苯丙胺、食物四种 CPP，每种都有 NAc core vs shell 两个位点的 knockdown，至少 8 组比较，没有报告校正。

### GO/KEGG 富集分析只是推断，没有通路功能验证

作者用 RNA-seq 数据做了"circTmeff-1 可能调控的靶基因"预测（正文没说用什么方法——circRNA-miRNA-mRNA 网络？还是基于序列互补性？），然后 GO/KEGG 富集到了 MAPK 和 AMPK 通路。但全文没有做任何通路功能验证：

（1）如果 circTmeff-1 调控 MAPK，那敲低 circTmeff-1 后 p-ERK/p-JNK/p-p38 应该变化——正文没有做 Western blot；
（2）如果 circTmeff-1 通过 miRNA 海绵机制调控下游，那应该预测它吸附了什么 miRNA、再验证 miRNA 的靶基因——正文完全没有做 miRNA 层面的分析；
（3）AMPK 通路与成瘾记忆的关联已经有大量文献（AMPK 激活促进突触可塑性），但作者没有讨论 circTmeff-1 是否通过 AMPK 激活来介导成瘾记忆。

"可能通过 MAPK 和 AMPK 通路"这个结论目前完全基于富集分析的相关性推断，没有任何直接实验证据。

### circRNA 身份验证的细节

Methods 写"circRNAs were identified as those with at least one unique backspliced site"，但没有说：（1）用的是什么工具识别 circRNA（find_circ？CIRI？circularRNA_Explorer？）；（2）阈值是多少（每个 backsplice site 至少支持多少 reads？）；（3）是否用 divergent primer 做了 PCR 验证 circTmeff-1 的环状结构。CircRNA 的假阳性识别是这个领域的常见问题，需要 divergent primer + Sanger sequencing 来最终确认。

### 无法核实（需补充材料）

RNA-seq 差异分析的完整参数（阈值、软件版本、过滤规则）；AAV 载体的血清型、滴度、注射参数；circTmeff-1 knockdown 的 qPCR 验证结果（circRNA vs 线性 mRNA 两个层面）；行为测试每个组的精确样本量与统计方法；circRNA 靶向机制的实验验证（miRNA sponge？直接结合蛋白？）；circTmeff-1 环状结构的 divergent primer 验证；GO/KEGG 富集分析的输入基因列表与软件参数——正文均未提供，本批判无法核实。

DeepSeek
