# 甲病毒 M1 经非结构蛋白 NSP2 破坏骨肉瘤中超级增强子驱动的致癌转录（*Nature Communications*，2026）
证据基础：全文（*Nature Communications*，2026；DOI: 10.1038/s41467-026-75013-9，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### K63 连接的泛素链通常不驱动蛋白酶体降解，而全文用 MG-132 的阻断来论证降解

机制链的后半段是：NSP2 招募 CUL2-RBX1-ELOC，使 RPB1 发生 K63 连接的泛素化，随后 RPB1 被蛋白酶体降解。支撑它的实验是 Fig. 6c 的 IP（M1 感染后 RPB1 泛素化增强）、Fig. 6d 的七个赖氨酸突变体（只有 K63R 改变了泛素化信号）、以及 Fig. 6b 的抑制剂实验（"MG-132 effectively blocked RPB1 degradation induced by M1 virus, whereas NH4Cl had no such effect"）。

这里有一个该领域内的常识性张力：K63 连接的泛素链主要作为信号支架，参与 DNA 损伤应答、NF-κB 信号与自噬，而靶向蛋白酶体的降解信号通常是 K48 连接。若 RPB1 上的泛素链确实只有 K63 连接，那么蛋白酶体抑制剂 MG-132 不应阻断它的降解；反之，若 MG-132 确实阻断了降解，那么介导降解的应当是 K48 或其他连接方式，K63 链只是同时被检测到的伴随修饰。

作者没有讨论这一点。Fig. 6d 的结果也可能有两种读法：一种是真的只形成 K63 链，另一种是形成了混合链而 K63R 突变影响了链的延伸。要区分，需要做 K48R 与 K63R 的双突变、或用链特异性的去泛素化酶（如 AMSH 对 K63 链的特异性）处理后再看降解是否被阻断。缺了这一步，"K63 泛素化导致蛋白酶体降解"这一句在生化上是不自洽的，而它正是摘要里 "triggers K63-linked ubiquitination and degradation of RPB1" 的原话。

### NSP2 与 RPB1 的结合只有共沉淀，没有直接结合的证明

Fig. 7a 是 IP-MS（在 M1 感染的细胞里用抗 RPB1 拉下 NSP1 与 NSP2），Fig. 7c 是双向共免疫沉淀（"Cell lysates were immunoprecipitated with anti-RPB1 or anti-NSP2"），Fig. 7f 是 NSP2 与 CUL2/RBX1/ELOC 的共沉淀。

这三组实验证明的是"在同一细胞裂解液里能互相拉下来"，这在病毒感染背景下尤其需要谨慎：M1 在胞内大量复制，NSP2 是复制酶复合物的组分，病毒感染会重塑宿主核内的蛋白互作网络；一个在感染细胞里出现的共沉淀，可能反映的是复制应激下 RNAPII 与病毒复制工厂的空间邻近，而不是 NSP2 与 RPB1 之间的直接结合。

要把这一步做实，通常需要三样中的至少两样：体外纯化的 NSP2 与 RPB1（或 RPB1 的片段）做 pull-down 或结合动力学；NSP2 的截短体定位结合结构域；以及 NSP2 的核定位信号突变体（作者自己在正文提到 NSP2 是 "the only viral protein containing nuclear localization sequences (NLS1 and NLS2)"）——若去掉 NLS 的 NSP2 不再降解 RPB1，就能证明结合发生在核内且需要 NSP2 入核。三样都没有做。NLS 突变体这一条尤其可惜，因为它是现成的、一次转染就能完成的实验。

### 商业利益与研究结论的方向一致，正文未讨论

`## Competing interests` 一节写 "G.-M.Y. and W.-B.Z. hold equity in"（该句在本批文本中被截断，未显示公司名称），而 Methods 明确写 "The M1 virus was provided by Guangzhou Virotech Pharmaceutical Co., Ltd"。也就是说，被评价的病毒产品来自一家与本文件者存在股权关系的公司，而本文的结论是"该病毒对骨肉瘤有效、机制明确、可作为候选疗法"。

披露本身是合规的，问题在于正文没有对这层关系做任何方法学上的补偿说明：没有说明病毒批次的制备与滴度测定是否由第三方完成，没有说明疗效判读（肿瘤体积、肺转移结节计数）是否由不知晓分组的人员完成，也没有说明数据是否经过独立复核。Fig. 2 的动物实验写 "mice were randomly divided into two groups"，但没有盲法说明；肺转移结节计数（Fig. 2h）是人工判读，这类读数在有明确商业预期时最容易偏向阳性。

这一点不构成对结果的否定，但它决定了读者应当以什么标准看待这批数据的强度。尤其在"安全性"这一块——Fig. 2i 的九种器官 H&E 与 "prolonged and continuous virus administration did not cause overt toxic side effects"——由一个与产品利益相关的研究组做出的安全性判断，需要有独立病理学家的盲法复核才有分量。

### 单细胞层面的效应与细胞死亡难以分开

时间顺序上，作者处理得比多数论文认真：RNA-seq 取 6、12、24 小时三个时间点，ChIP-seq 与蛋白组取 12 小时，H3K27ac 的全局下降与 RPB1 的降解都在这个窗口内被观察到，而细胞死亡要到 24 小时才明显（Fig. 3b 的电镜形态）。

但"转录抑制"与"细胞走向死亡"之间的因果方向仍未被拆开。M1 是溶细胞性病毒，感染 12 小时时胞内已经发生 ER 肿胀（Fig. 3a 的时间序列）、蛋白翻译被病毒接管、宿主转录被普遍抑制。在这样的背景上观察到 H3K27ac 下降与 RPB1 减少，最简约的解释是"宿主细胞进入濒死状态后的全局转录关闭"，而不是"病毒通过特异性降解 RPB1 选择性关闭超级增强子"。

要区分，需要一个"病毒复制但细胞未死"的条件。现成的做法有两个：用紫外线灭活的 M1（能进入、不能复制）看 RPB1 是否降解；或用仅表达 NSP2 而不复制的体系——作者其实做了后者（Tet-on NSP2，Fig. 7g–i），并且看到超级增强子相关转录下调，这是全文最有力的一组还原实验，应当被放在更靠前的位置。可惜的是，紫外线灭活病毒这一组对照没有做，因此"复制本身是否必需"仍未回答。

### 超级增强子的"选择性"依赖一个未校正的统计口径

Fig. 4f 的核心比较是：感染后 ALL（全部增强子相关基因，n = 15,805）、TE（典型增强子，n = 15,672）、SE（超级增强子，n = 133）三组的表达变化，用单因素方差分析。作者据此说 "the expression of driver genes associated with tumor-related super-enhancers was selectively suppressed after M1 virus infection"。

三组的基因数相差两个数量级，而单因素方差分析在这种极不平衡的设计下对 P 值的贡献主要来自大样本组；更关键的是，"选择性"这个判断需要的是效应量的比较（SE 组的中位下降幅度是否大于 TE 组），而图注只给了 P 值。SE 组在不同细胞系里只有 133 与 944 个基因，这个规模下中位数的稳定性有限。

还有一个更根本的问题：如果 M1 感染导致宿主转录的全局抑制，那么所有增强子相关基因都会下降，超级增强子因为驱动高表达基因、对 RNAPII 供给更敏感，下降幅度自然会更大。这种"敏感性差异"不需要"选择性靶向"来解释。要证明选择性，需要看那些不依赖超级增强子的高表达基因（如管家基因）是否同样下降——如果它们不降，选择性成立；如果同样降，只是程度不同，那么"选择性"就只是"剂量效应"的另一种说法。

### 生物标志物的主张建立在一个循环上

摘要写 "identify RPB1 as a candidate biomarker for virotherapy response"，正文的支撑是 Fig. 5j："osteosarcoma cell lines with high POLR2A expression were more sensitive to M1 virus infection"，用 Pearson 相关，n = 11 株细胞系。

这 11 株细胞系正是 Fig. 1e、1f 里用来论证"骨肉瘤比其他肿瘤更敏感"的同一批细胞、同一批存活率数据。也就是说，同一组 11 个点先被用来支持"骨肉瘤整体敏感"，后被用来支持"RPB1 高的更敏感"。在 11 个样本上做相关，相关系数的 95% 置信区间极宽；而两株被反复使用的细胞（U2-OS 与 SJSA-1）在全文所有机制实验里都是主角，它们既是"敏感"的代表，也是"RPB1 依赖"的代表。这种代表性上的重叠会让相关性看起来比实际更稳。

真正的生物标志物主张需要独立验证：另一个中心的细胞系 panel、患者来源的类器官或异种移植、或至少一批未参与本文机制研究的细胞系。全文都没有。摘要用 "candidate" 一词是恰当的，但 "identify RPB1 as a candidate biomarker" 仍然比 "提示 RPB1 可能与敏感性相关" 强了一档。

### 体内证据的边界

作者在讨论里自己列了三条限制，写得很实在："The in vivo evaluation was limited to one human osteosarcoma xenograft model and one syngeneic murine model"、"the in vivo activity was demonstrated under an intensive daily intravenous dosing schedule"、"the contribution of antiviral and antitumor immunity was not dissected in depth"。这三条都是真的。

需要补充的是它们的具体含义。第一，SJSA-1 异种移植在 BALB/c 裸鼠上进行，而裸鼠没有 T 细胞——对一个以"溶瘤病毒 + 免疫激活"为背景的疗法，这是最不利的模型（只测到病毒直接溶瘤的部分）；同源的 K7M2/BALB/c 模型补上了这一块，但它只在补充图里出现，主图的全部疗效与安全性数据都来自裸鼠。第二，给药是 "once daily for 14 days"、每次 3.72 × 10⁷ CCID50，这个强度在临床静脉给药中难以实现（连续 14 天每日输注），而作者没有换算人体等效剂量或讨论给药可行性。第三，肿瘤负荷的起点是 "approximately 200 mm³"，属于较小的瘤，而临床骨肉瘤就诊时瘤体往往更大、且已有微转移。

与模型边界相配的还有一处表述：摘要写 "OS cells exhibit heightened sensitivity to M1 infection"，讨论里承认 "not all osteosarcoma cell lines were sensitive to M1 infection, indicating that response heterogeneity will need to be better defined"。两句并存没有错，但摘要那一句没有带上"多数"或"部分"的限定。

### 与既有文献的关系处理得较好，但"首次"的用法偏多

讨论用整段把本文与既往 M1 研究作了区分：既往在胶质瘤、胰腺癌、肝癌、黑色素瘤等以 ER 应激与线粒体凋亡为主，本文在骨肉瘤以超级增强子抑制为主；并且用 Fig. 3e 的相关性（11 株细胞系的 ER 肿胀程度与细胞毒不相关）来支撑"不是经典 ER 应激通路"。这个论证结构是清楚的，也是本文最有说服力的部分之一。

问题在"首次"的密度。"we, for the first time, investigated the infectivity of M1 virus in osteosarcoma cells"、"This study is the first to reveal that M1 virus exerts anti-tumor effects in osteosarcoma primarily through an epigenetic mechanism"、"In this study, we, for the first time, identified the role of NSP2 in inducing the degradation of the RNA polymerase II functional subunit RPB1 protein"——三处"首次"分别针对不同范围，但都没有给出检索边界（哪个数据库、什么时间、什么关键词）。"首次"是一个可核查的断言，写的时候应当附带核查范围，否则读者无法验证，也无法判断作者是否漏掉了更早的报道。

DeepSeek
