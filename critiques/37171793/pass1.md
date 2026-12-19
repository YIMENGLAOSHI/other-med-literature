# m6A 依赖的 IGF2BP3/MCM5/Notch 轴调控部分上皮-间质转化并促进肺腺癌转移（*Advanced Science*，2023）
证据基础：全文（*Advanced Science*，2023；DOI: 10.1002/advs.202206744，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 24 个 m6A 调控因子的筛选没有多重校正，取交集就成了"唯一"

结果开头写：「Through analyzing expression of 24 well-known m6A writers, erasers and readers in metastatic LUAD tissue, we found that the TCGA LUAD datasets exhibited significant alterations of 4 readers (YTHDC2, HNRNPA2B1, IGF2BP2, and IGF2BP3) in metastatic versus non-metastatic tumors」，接着「In the LUAD dataset GSE126548, only IGF2BP3 is significantly up-regulated in metastatic tumors」。以 24 个基因各做一次组间比较，若 α=0.05 且不做校正，期望的假阳性约为 1.2 个，而 TCGA 一侧恰好筛出 4 个；再用第二个数据集 GSE126548 取交集，剩下 IGF2BP3 一个。这个筛选流程在逻辑上是合理的（用独立数据集做验证），但正文没有报告任何一次比较的具体 P 值与效应量，也没有说明两个数据集的"转移"定义是否相同（TCGA 的 N 分期与 GSE126548 的临床标注未必可比），更没有报告 24 个基因里有多少个在两个数据集中同向变化。读者无法判断 IGF2BP3 是"唯一通过两数据集验证的"还是"两数据集里少数恰好都显著的之一"。对一篇后续全部工作都围绕这一个分子展开的论文，这个上游筛选的可重复性值得更详细的呈现。

### 50 例队列的百分比与 n 对不上

「In a cohort of 50 LUAD clinical samples, 81.8% and 96% of the samples immunostained with strong expression of IGF2BP3, respectively, presented high levels of MCM5 and NICD1, as compared to only 11.1% and 37.5% of LUAD samples with weak IGF2BP3 staining presenting high MCM5 and NICD1 levels」。这组百分比反推出的分母是：强染色组约 11 例（81.8% ≈ 9/11，96% ≈ 24/25 则提示分母为 25），弱染色组约 9 例（11.1% = 1/9）与 8 例（37.5% = 3/8）。四组分母（11、25、9、8）互不相同，合计 53，已超过 50；若强染色组为 11、弱染色组为 9，合计 20，则剩余 30 例既不属于强也不属于弱（可能是中等染色被排除）。正文没有交代中间组的存在与处理方式。Figure 7E 的统计写作「chi-squared test」，在这样小的期望频数下（多格 <5）应当用 Fisher 精确检验。这张图是"IGF2BP3/MCM5/Notch 轴在临床标本中紧密相关"这一结论的唯一直接证据，分母不清使这个相关性无法复核。

### 免疫组化的高低切点是"用生存分析优化"出来的，与统计节的说法冲突

「Immunohistochemistry Assays」写：「Cutoff values for high- and low-expression of protein were chosen based on a measurement of heterogeneity using the log-rank test with respect to overall survival. The optimal cutoff was identified as: the SI score ≥4 was considered as high expression」。而「Statistical Analysis」写：「LUAD patients were divided into two groups according to median value of IGF2BP3, MCM5, METTL3, or NICD1 expression」。两处给出的是两种不同的分组规则（最优切点与中位数），而 Figure 7C 的 99 例队列生存曲线用的是哪一种，正文没有说明。用 log-rank 扫描切点、取 P 值最小的那一个，是典型的"结果依赖型切点选择"：它系统性地放大生存差异，使后续报告的 P 值与风险比偏高。正确的做法是预先设定切点（中位数、预设的 SI 阈值，或在训练集中确定后锁定、在验证集中使用）。本文的 99 例自采队列与两个公共队列都被用来验证同一个切点，等于让切点在三个数据集上共同优化。

### 每组 5 只小鼠的实验被写成百分比区间

在体部分反复出现「n = 5」：皮下成瘤每组 5 只、尾静脉注射每组 5 只、心内注射同样。正文写「when injected intracardiacally, IGF2BP3-overexpressing A549 cells developed systemic metastases in various organs including the lungs, limb bones, and brain, with metastasis incidence ranging from 20% to 60%, whereas vector-control A549 cells basically metastasized in the limb bones of only 20% nude mice」。以 5 只小鼠计，20% 对应 1 只、60% 对应 3 只、40% 对应 2 只；"20% 到 60%"这一区间实际上就是"1 到 3 只"。用百分比表述会掩盖每组只有 5 个观测这一事实，也让读者误以为得到了一个精确的转移率。同样的问题出现在「The number of mice with local invasion was counted. n = 5」：局部浸润是一个二分类结局，5 只小鼠最多只能给出 0/1/2/3/4/5 六种结果，而正文与图注对这样的数据报告了 P 值，没有说明用的是 Fisher 精确检验还是 χ²。

### GSEA 只给 nominal P，t 检验被用于多组与二分类结局

「Gene Set Enrichment Analysis」写「The normalized enrichment score (NES) and nominal p-value were calculated for comparison」——只有 nominal P，没有 FDR q 值。GSEA 的 nominal P 在数千个基因集之间比较时几乎必然出现大量"显著"，而本文用 GSEA 支撑了"IGF2BP3 与 p-EMT 特征正相关、与 AT2 样特征负相关"（Figure 7G）这一临床相关性结论。统计节则统一写「Comparisons between groups for statistical significance were performed with a two-tailed Student's t-test」，但图 1、图 2、图 4 的多数面板涉及三组及以上（vector、过表达、敲低、回补），图 1H 与图 5A 的结局是"发生局部浸润的小鼠数"这一计数。t 检验在这两类数据上都不适用，而图注一律只写"two-tailed Student's t-test"，读者无法知道多组比较是如何拆分的、是否校正。

### 两种转移读数（生物发光与结节计数）之间没有给出换算或一致性

在体转移实验同时用了两类读数：活体生物发光成像（Figure 1I、5B、5K 的「Representative bioluminescence images」）与离体肺表面的结节计数（「lung metastatic nodules」）。前者是半定量的光子通量，受肿瘤深度、黑色素、毛发与曝光参数影响；后者是解剖后的手工计数，受计数者判断影响。正文没有说明像素通量如何量化（是否扣除背景、是否设阈值、是否用同一色标）、结节计数由几人完成、是否盲法、以及两种读数在同一批动物上是否一致。若某组生物发光信号强而结节数不多，读者无法判断是成像伪影还是结节融合。Figure 3G 只写「The number of mice in which the metastatic lesions were detected is summarized」，连"几只中有几只"都不给，两种读数因此都无法被独立核对。

### 无法核实（需补充材料）

24 个 m6A 调控因子各自的 P 值与效应量；两个数据集中"转移"的定义；50 例队列中强/中/弱染色的实际例数与中间组的处理；99 例队列生存曲线所用的切点规则；各公共队列的随访与删失处理；GSEA 的 FDR q 值；多组比较的拆分方式与校正；小鼠局部浸润率的检验方法；心内注射各组各器官的转移例数。以上正文与图注均未提供，本批判无法核实。

DeepSeek
