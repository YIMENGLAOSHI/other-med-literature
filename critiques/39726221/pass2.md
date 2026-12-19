# 线粒体—细胞核通讯在干细胞功能中的作用（*Cell proliferation*，2025）
证据基础：全文（*Cell proliferation*，2025；DOI: 10.1111/cpr.13796，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 一个 "NRF2"，两套完全不同的蛋白

这是全文最容易被误读也最需要纠正的地方。"NRF2" 一节开头写 "NRF2, the second nuclear respiratory factor, is known for its ability to specifically bind to crucial cis‐acting elements in the COXIV promoter"，并明确 "NRF2 is identified as the human equivalent of mouse GABP"，即核呼吸因子 2、GABP 的五聚体复合物。但在 "Metabolic Regulation" 一节，作者写 "initiate a dual mechanism that suppresses self‐renew while promoting differentiation through retrograde signalling mediated by NRF2"，在 "Mitochondrial Dynamics" 一节又写 "alterations in mitochondrial dynamics influence ROS signalling, which in turn regulates self‐renewal and differentiation through NRF2‐mediated mitonuclear communication"。后两处的语境是 ROS 与抗氧化反应，指的是 NFE2L2/KEAP1 通路，与 GABP 毫无关系。全文从未声明这两个 "NRF2" 指代不同蛋白，也没有改用 NFE2L2 或 GABP 加以区分。对熟悉领域的读者这是一个需要自行纠正的陷阱，对不熟悉的读者则直接导致错误认知——同一缩写在一篇文章里承担了两个互斥的分子身份。

### 相互矛盾的代谢证据只并列、不调和

"Metabolic Regulation" 一节的论点是"糖酵解促进干性"："most studies characterise stem cells as predominantly glycolytic"、"glycolysis promotes stemness and inhibits differentiation"。但同一节随后写 "quiescent adult NSCs exhibit higher levels of FAO compared to their proliferating counterparts and mature neurons"，又写 "in ESCs, HSCs, and NSCs, CPT1, the key enzyme for the FAO pathway, is expressed at higher levels than in their differentiated derivatives"，还写 "Some adult stem cells, including NSCs, HSCs, MSCs and hair follicle stem cells, depend on OXPHOS activity to facilitate differentiation"。三组事实与主论点方向相反或部分相反，作者用 "Interestingly"、"Surprisingly"、"Various types of stem cells demonstrate distinct metabolic needs" 三句把它们带过，没有给出统一框架（例如按静息/激活状态、按组织氧张力、按干细胞类型分层），也没有讨论哪一类证据更可靠。综述的核心功能恰恰是在矛盾证据之间建立可检验的秩序；此处只完成了陈列。

### 从"小鼠补充 NAD+ 前体"到"延长寿命"

摘要末句写 "the potential for extending lifespan"。正文中与之对应的证据是 "adding nicotinamide riboside to the diet of mice has been found to boost NAD+ levels, enhancing mitochondrial function partly through the activity of SIRT1. This supplementation also enhances the expression of genes involve in UPRmt and prohibin proteins, which helps prevent senescence in various stem cells ... thereby supporting longevity"，以及 "increasing NAD+ levels through using the dietary supplement nicotinamide riboside, has been shown to mitigate MuSC senescence and extend the lifespan of the mice"。这两句都是小鼠层面的观察，且"extend the lifespan"在文中没有给出品系、性别、给药剂量、给药起始年龄与生存曲线。把这样的证据升格为摘要中的 "potential for extending lifespan"，并把"细胞衰老标志下降"与"寿命延长"当作同一件事，是综述里最常见的一类越界：替代终点（衰老标志、UPRmt 基因表达）与硬终点（寿命、健康寿命）之间隔着一整条因果链，文中没有任何一句承认这段距离。

### UPRmt 与整合应激反应、ER 应激的边界：作者提出了问题，却没有用它约束全文

"Mitochondrial Proteostasis" 之前的 "The UPRmt" 一节有一段质量很高的自省："CHOP is also implicated in ER stress responses and is recognised for mediating apoptosis during severe ER stress, raising questions about its specificity in regulating UPRmt"，并进一步写 "it is still a conundrum that these transcription factors function during mitochondrial dysfunction, as the expression of these transcription factors involve integrated stress response and can be triggered under various conditions, like ER stress, viral infection and amino acid depletion"。这段判断是对的，而且切中要害：ATF4/ATF5/CHOP 同时也是综合应激反应的执行者，因此"UPRmt 被激活"这一读数在多数实验中无法与 ER 应激、氨基酸饥饿区分。问题在于作者随后在干细胞部分完全放弃了这个限定语——"UPRmt also has an important function in HSCs maintenance"、"certain levels of UPRmt signalling may help preserve functions of stem cells during aging" 都写得像 UPRmt 是一个边界清晰的实体。既然自己指出标志物不特异，就应当在引用每一篇"UPRmt 激活"的研究时说明该研究用什么方法排除了 ISR。

### 正常干细胞与肿瘤干细胞：把"共享保护机制"写成治疗机会

"Conclusions and Perspectives" 一段写 "because CSCs share many protective mechanisms with normal stem cells, it is critical to design therapies that specifically target CSCs"，并建议"研究伴侣蛋白与自噬在 CSC 中的特异功能"以获得"不同靶点"。这段逻辑的问题在于：如果保护机制确实共享，那么针对它的抑制剂必然同时损伤正常干细胞，而文中没有给出任何区分策略（肿瘤特异的依赖关系、剂量窗口、递送特异性）。同一段还写 "activation of UPRmt has shown potential to improve stem cell function and delay aging"，即主张"激活"这一通路；而 CSC 段落主张"抑制"同一类保护机制。两者在同一篇文章的同一节内并列，作者没有讨论这对矛盾在治疗上意味着什么——对正常组织要激活、对肿瘤要抑制，需要的恰恰是选择性，而全文没有提供任何选择性依据。

### "干细胞"被当成一个同质对象

全文的标题与摘要都用单数的 "stem cell function"，正文也确实在 HSC、MSC、NSC、ESC、iPSC、MuSC、毛囊干细胞、恶性 CSC 之间自由跳转，却从未讨论这些细胞在分裂频率、微环境氧张力、端粒与 DNA 损伤负荷、代谢柔性上的巨大差异。举一个具体的例子："hypoxia has been demonstrated to boost self‐renewal and pluripotency in HSCs, MSCs, NSCs, and ESCs" 一句话把四种细胞并列，但骨髓 HSC 的生理氧张力与体外培养 ESC 的 20% O2 完全不可比，"boost self‐renewal" 的测量方式（集落形成、移植重建、克隆形成率）也各不相同。同理，"in aged MuSCs, failure of autophagy results in senescence ... this senescence can be reversed by restoring autophagy" 是肌肉干细胞的特异结论，紧接着的 "the re‐establishment of mitochondrial dynamics can restore regenerative functions in fission‐impaired or aged MuSCs" 同样限定于 MuSC，但作者没有提示这些结论不能外推到 HSC 或 NSC。当综述用单数主语统摄七八种细胞时，读者很容易把某一种细胞的结论当作通例。

### 因果语言与"深度影响"的措辞

结论首句 "mitochondria have a profound influence on the fate determination and function maintenance of stem cells"，末段 "Delving deeper into UPRmt and mitonuclear communication opens new avenues for improving aging and various diseases"。这些句子在综述中通常无伤大雅，但本文的证据基础使它们显得过强：全文没有一处讨论剂量—效应、没有一处讨论时间窗（何时干预才有效）、没有一处讨论细胞异质性带来的混杂（同一组织中不同亚群代谢状态不同，文中自己在 MuSC 的 PAX7 高低亚群处提到过这一点）。当"profound influence"与实际提供的相关性证据并置时，读者得到的印象会超出数据。

### 无法核实（需补充材料）

"over 20% of SIRT7‐null mice do not survive beyond their first month" 的原始出处与统计口径；"approximately 35% of embryonic cells" 的测量方法（是否为流式或形态计数）；NAD+ 前体延长寿命的具体剂量与生存曲线；"UPRmt 激活"在各被引研究中的判定标准（是否排除 ISR）；CSC 与正常干细胞保护机制的差异数据；图 1–3 中各节点的原始文献支持——这些决定综述结论强度的信息，正文均未提供，本批判无法核实。

DeepSeek
