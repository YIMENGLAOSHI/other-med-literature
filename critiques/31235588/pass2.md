# LINC00673-v4 通过激活 WNT/β-catenin 信号促进肺腺癌侵袭（*Proceedings of the National Academy of Sciences of the United States of America*，2019）
证据基础：全文（*Proceedings of the National Academy of Sciences of the United States of America*，2019；DOI: 10.1073/pnas.1900997116，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 临床相关性只有 r≈0.2，却被写成"临床上也促进通路激活"

Figure 7A 报告的相关系数是「nuclear β-catenin (r = 0.238, P = 0.009), Twist (r = 0.205, P = 0.025), HOXB9 (r = 0.197, P = 0.032), MMP9 (r = 0.191, P = 0.038), and VEGF (r = 0.202, P = 0.028)」。r 在 0.19 到 0.24 之间，意味着 LINC00673-v4 只能解释这些下游指标 4%–6% 的方差。作者据此写「suggesting that in LAD patients, LINC00673-v4 clinically contributes to activation of the WNT/β-catenin signaling pathway」——"contributes to"是因果表述，而 r²≈0.05 的相关性既不能确定方向，也不能排除第三个变量（例如肿瘤分化程度、分期或整体转录活性）同时抬高了 v4 与这些靶基因。更需注意的是，这五个指标彼此之间本来就高度相关（Twist、MMP9、VEGF、HOXB9 都是同一通路的下游），因此五次相关性检验并不是五个独立证据，而更像同一个弱信号被数了五遍；文中没有做多重比较校正，也没有做偏相关分析。

### 迁移与侵袭的差异没有与增殖分开

全部体外功能实验是 Transwell（铺或不铺基质胶）与划痕愈合，读数分别是穿膜细胞数与"伤口"闭合面积。这两类实验都受细胞增殖影响：Transwell 通常在 22–48 小时后计数，穿过去的细胞会在下室继续增殖；划痕愈合的"闭合"既可能来自细胞迁移，也可能来自两侧细胞增殖填充。全文没有报告任何增殖曲线、EdU 掺入、细胞周期或凋亡数据，也没有在 Transwell 中加丝裂霉素 C 抑制增殖。LINC00673 在既有文献中被报道促进 NSCLC 细胞增殖（讨论中自己引用了三篇），因此"v4 促进增殖"是完全可能的；一旦如此，观察到的"侵袭与迁移增强"就可能部分是增殖的副产物。作者在讨论中把这三种表型统称为"aggressiveness"，而没有把它们分开测量。

### 异构体特异性在"位点重叠"的背景下没有被验证

讨论里有一段很关键的话：「The locus of LINC00673 largely overlaps with the locus of LINC00511. Based on the latest version of the Ensembl genome browser …, 106 transcripts have been found to derive from LINC00511, including LINC00673-v1-5」。也就是说，作者自己承认这两个 lncRNA 的位点在注释上大范围重叠、LINC00673 的五个转录本被归入 LINC00511 的 106 个转录本之中。在这个前提下，"v4 特异"的引物、siRNA 与 shRNA 是否真的只作用于 v4，需要直接的实验证明——例如在 v4 敲低后做异构体水平的定量（每个转录本分别测），或做 RNA-seq 看其他异构体是否同时下降。本文只给了「we designed PCR primers … to specifically detect only LINC00673-v4」这一句，引物序列在 SI Appendix 图 S4A 中，正文没有讨论跨异构体的交叉。若敲低同时影响了 v3（第二丰度的转录本，且已有文献报道其促癌作用），那么"v4 特异"的功能结论就需要重新归因。这是本文机制解释中风险最高的一处。

### "分子支架"的直接证据仍然停留在细胞裂解液层面

作者把 v4 定义为"modular scaffold"，证据链是：生物素化 RNA pull-down 加质谱找到 DDX3 与 CK1ε；RNA pull-down 加 western 与 UV 交联 RIP 验证结合；八个截短片段定位到 1,729–2,160 nt 结合 DDX3、1–432 nt 结合 CK1ε；蛋白结构域定位到 DDX3 的解旋酶 ATP 结合域与 CK1ε 的激酶域；co-IP 与 PLA 显示 v4 增强 DDX3–CK1ε 结合；敲低 DDX3 或 CK1ε 阻断 v4 诱导的 TCF/LEF 活性与侵袭。这条链很长，但缺一个关键实验：用纯化的三段组分（体外转录的 v4 片段、重组 DDX3、重组 CK1ε）做结合与激酶活性实验，证明 v4 能直接提高 CK1ε 对 Dvl 的磷酸化速率。没有这一步，"支架"就仍然是"在细胞里能同时拉下两个蛋白"的推论——而 RNA 可以借助其他蛋白间接桥接，细胞裂解液中的共沉淀无法排除这一点。作者用 HuR 作为"非特异结合"的阴性对照，这是一个好设计，但它只排除了"v4 随便结合 RBP"，没有排除"v4 通过第三个蛋白桥接 DDX3 与 CK1ε"。

### 拷贝数只能解释五分之一的病例，其余的上调机制没有追问

结果写「increased copy numbers of LINC00673 were detected in 24 specimens (20.1%)」，作者也谨慎地写「gene amplification contributes to up-regulation of LINC00673-v4, at least in a certain fraction of cases」。那么另外约 80% 的高表达病例由什么驱动？全文没有查启动子甲基化、没有查增强子或超级增强子、没有查上游转录因子（例如 WNT 通路本身是否能反过来转录激活 v4，从而形成一个正反馈环），也没有查 RNA 稳定性。这不只是一个"补实验"的问题：如果 v4 是被 WNT 通路转录激活的，那么本文"v4 激活 WNT"的因果方向就需要重新讨论，而作者在讨论中恰恰提出了"v4 与 WNT 形成正反馈"的可能性却没有验证。

### 无法核实（需补充材料）

敲低后各异构体的分别定量或 RNA-seq；纯化三组分（v4 片段 + 重组 DDX3 + 重组 CK1ε）的结合与激酶实验；增殖曲线与 EdU；Transwell 是否加丝裂霉素 C；v4 上调的其他机制（甲基化、增强子、转录因子、RNA 稳定性）；WNT 通路对 v4 转录的反向调控；偏相关与多变量模型；五个下游指标的多重比较校正。以上正文与图注均未提供，本批判无法核实。

DeepSeek
