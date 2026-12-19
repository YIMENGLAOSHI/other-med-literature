# PKM2 聚集驱动衰老过程中的代谢重编程（*Nature Communications*，2024）
证据基础：全文（*Nature Communications*，2024；DOI: 10.1038/s41467-024-50242-y）

## 第三遍：写作、报告规范与可复现性

### 标题里就有一个拼写错误

文章标题印作"PKM2 aggregation drives metabolism reprograming during aging process"。reprogramming 少了一个 m；同时"metabolism reprograming"在语法上应为"metabolic reprogramming"。标题是一篇论文被引用时唯一必然被复制的部分，这个错误会随每一次引用扩散，也让检索"reprogramming"这一常用词时漏掉本文。同一问题在摘要首句附近还有一处："the speciﬁc proteins involved and whether dissolving them could alleviate aging remain unclear"之后的整段叙述里，"age-related"与"aging-associated"交替使用，未统一。

### 化合物没有任何化学信息

这是全文最影响可复现性的地方。Methods 关于化合物只有一句交代："The structures of these compounds were veriﬁed by nuclear magnetic resonance hydrogen spectroscopy (1H NMR) and nuclear magnetic resonance carbon spectroscopy (13C NMR), and their purity was greater than 95%."正文没有给出 K35 与 K27 的化学式、分子量、结构图、合成路线，也没有给出 NMR 谱图或纯度色谱。

对一篇把 K35 与 K27 定位为"promising lead compounds"的论文，这意味着任何读者都无法合成、购买或独立验证这两个分子；Supplementary Fig. 7m–o 只有对接构象，Fig. 5b 只有荧光图像，都无法替代结构表征。药物发现类工作的最低复现要求（结构、纯度、批次）在这里整体缺席。

### 衰老相关综述性表述与图注之间的组织错位

Results 的"Compounds K35 and K27 delay aging…"一节先写"18-month-old C57BL/6 J mice were divided into three groups and treated with vehicle, K35, or K27 for four months followed by an evaluation of senescent markers, behavior, and lifespan"，紧接着写"After administering for six months, these mice were sacriﬁced for lung or liver which was prepared as frozen sections to perform SA-β-gal staining"。同一段里出现四个月与六个月两个时长，未说明哪个是行为学终点、哪个是取材终点，也未说明中途是否停药。

取材器官的表述也不统一：正文写"K35 and K27 signiﬁcantly reduced SA-β-gal staining of bronchiole cells and kidney cells of aged mice"，而 Fig. 6l 与 6m 的图注明确写"frozen lung sections"，且该节图注只涉及肺；肝与肾的组织学结果落在 Supplementary Fig. 10c, d。读者从正文无法判断肾脏结果究竟在主图还是在补充材料。

### 软件版本与参数记录不完整

Methods 给出的软件包括 AutoDock Vina、AutoDock Tools 1.5.6 rc3、Schrodinger Maestro、PyMOL、NanoTemper 亲和力软件、Prism 9、ImageJ。其中"pictured using PyMOL 1.3.× afterwards"里的"×"是一个未填的占位符，版本号不完整；ImageJ 未给版本；对接参数只写"All remaining parameters were kept as default"，未给网格盒尺寸、打分函数与最优构象的选择标准。

受体准备写得很细（去溶剂、去 HETATM、加极性氢与 Kollman 电荷），这是加分项；但对接结果本身只是 Supplementary Fig. 7m–o 的示意，且未给对接分数。MS 分析只有"Mascot"一词，未给搜库参数、FDR 阈值与修饰设置；GSEA 一段写"the P-value was calculated with a 1000-round permutation"，未说明用哪个 R 包、哪种排序指标。

### 统计报告把责任完全交给图注，而图注并不完整

"Statistics and Reproducibility"只有四句：均值±SEM、Prism 9、P<0.05、"Information on the statistical tests used, precise P values, sample sizes, and n values are provided in each ﬁgure legends"，以及"All experiments were repeated at least three times with similar results"。

实际执行并不一致。Fig. 2c 无 n，Fig. 2a–2h 其余面板同样无 n，Fig. 3 全图无 n（只有"repeated thrice on separate days"），Fig. 4 有 n 但技术重复与生物学重复混排，Fig. 6 的 n 从 4 到 15 不等且未说明来源。"precise P values"只在部分面板出现：Fig. 1f 给了 P = 0.0107，Fig. 2i 给了 P = 0.0225 与 P = 0.0379，Fig. 6j 给了 0.0153 与 0.0169；另有若干面板只给星号档位，未给具体值。一条统一承诺无法覆盖二十余个面板。

### 伦理声明用词与批号

Methods 首句是"Animal experiments were proven by the Institutional Animal Care and Use Committee of Peking University Health Science Center"。proven 应为 approved；更重要的是没有给出伦理批准编号。与之相对，动物来源写得较清楚（8 周龄雌性 BALB/c、8 周龄雄性 C57BL/6 J、18 月龄小鼠购自 Aniphe Biolab），但 18 月龄队列的性别未交代，而寿命与衰老表型的解读对性别敏感。

随机化只有一句"the mice were randomly assigned to each group to minimize the effects of little difference between them"，未给随机方法；盲法未提及；转棒实验写"Time below 60 s were discarded"，属排除规则，但被排除的次数与动物数没有报告。

### 数据可得性的强项与弱项

强项明确：测序数据存入 GEO（GSE268773），"The uncropped and unprocessed scans of all the blots are supplied in the Source Data ﬁle"，各图也标注了"Source data are provided as a Source Data ﬁle"。这在同类论文中属于较规范的做法。

弱项同样明确：化合物本身、筛选库的组成、初筛与复筛的完整数据、以及各化合物的 EC50/KD 原始曲线均未提供；对接的受体与配体文件、分析脚本也未提供。对一篇以"发现可成药的解聚剂"为核心卖点的论文，最需要公开的恰是这一层。

### 无法核实（需补充材料）

K35 与 K27 的化学结构、分子量、合成路线与纯度数据；筛选库的化合物数量与初筛命中率；对接的网格参数与打分；18 月龄队列的性别与来源批次；伦理批准编号；随机化方法与盲法执行；转棒实验的排除次数；Fig. 2c 与 Fig. 3 的动物数；自然衰老与加速衰老两套实验的给药时长（四个月或六个月）；Reporting Summary 的实际内容。以上均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 peer_reviewed 记录，无法据此确认评审类型。所据文本为出版方 PDF：页脚为"Nature Communications | (2024)15:5761"与 DOI，首页有 Received 9 May 2023、Accepted 4 July 2024，符合期刊排版版本的形态。正文提到"Nature Portfolio Reporting Summary linked to this article"，该文件不在本文本内，内容无法核实。期刊的评审模式（单盲或透明评审）正文未交代。文内未见预印本、勘误或更正声明；从接收到出版间隔约两个月，是否存在修订版本或后续更新，仅凭此 PDF 无法核实。

DeepSeek
