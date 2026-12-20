# 巨噬细胞胞外诱捕网经 S1P–S1PR 轴放大视网膜内皮失巢凋亡（Journal of Translational Medicine，2026）
证据基础：全文（fulltext；DOI: 10.1186/s12967-026-07770-6）

## 一、文本形态与栏目完整度

文本呈 Springer 排版格式，含 Supplementary Information 链接、Publisher's note、Author contributions、Funding、Data availability、Declarations、Ethics approval、Consent for publication、Competing interests 六件套，结构上没有缺栏。摘要按 Objective/Methods/Results/Conclusion 四段写，属该刊惯例。方法学按"生信—动物—电生理—通透性—免疫印迹—免疫荧光—细胞培养—线粒体染色—成管—活性氧—通透性小室—ELISA—NO—qPCR—统计"排列，条目齐整，读者能看出作者知道要报什么。

齐整之下有一个结构性问题：条目列得多，但若干条目只在方法清单里出现名字，没有实质内容。这类"占位式方法段"比缺项更难发现，因为读者容易把"列出来了"当成"交代清楚了"。

## 二、方法描述的空洞处

被点到名字却无实质内容的项目，至少包括：CCK-8（图 2D 唯一的功能筛选终点，方法学无任何细胞活力检测段落）；透射电镜（图 2N、图 4K、图 5L 的线粒体超微结构与长度量化，无固定液配方、无切片厚度、无放大倍数、无每样本计数量）；超氧化物歧化酶活性（图 2J、图 4F、图 6H，无试剂盒来源与单位定义）；细胞色素 C 的胞质定量（图 2C、图 4C，无细胞质分离步骤）；4-HNE（图 4D，无抗体或 ELISA 来源）；sFas、sFasL、MPO–DNA 复合物（图 1J、图 1O–P，ELISA 段只列了 TNF-α 与 IL-6 两个货号 EK182 与 EK1153）；血清 METs 的 qPCR 部分（图 1J，无引物与扩增条件）。

反过来，交代得较好的部分也值得记录，便于区分"可复现"与"不可复现"的边界：qPCR 给了 95 °C 30 s、40 循环的 95 °C 10 s/60 °C 30 s、GAPDH 内参、2^-ΔΔCt、技术三复孔，引物在补充表 2；免疫印迹给了 RIPA（Beyotime P1046）、12,000 rpm 15 min、BCA（Thermo 23225）、PVDF（Millipore）、5% 脱脂奶、HRP 二抗 1:5000、ECL、β-actin 归一、抗体见补充表 1；成管给了 Matrigel 50 µL/孔、5×10⁴ 细胞/孔、8 h、Olympus IX73、ImageJ 计分支点；活性氧给了 DCFH-DA 10 µM、30 min、BD FACSCalibur、FlowJo。这些细节足够让另一个实验室复做。

缺的恰好是最关键的几项：METs 怎么来、电镜怎么做、细胞活力怎么测。

## 三、图注、统计报告与图文一致性

图注普遍标注了 scale bar、统计方法与显著性符号含义，部分面板给了 n。问题集中在三处。

其一，图注与正文对同一面板的指认不一致。图 4 的图注把 (D) 写为 sFas 浓度、(K) 写为透射电镜线粒体长度、(L) 写为 Matrigel 成管，正文却写 (D) 是 4-HNE、(K) 是线粒体数量、(L) 是线粒体膜电位。图注是数据的法定说明书，图注与正文冲突时，读者无法判断该面板测的到底是什么。同类的还有图 2 的 (O)：正文写"SC79 显著抑制 METs 诱导的成管"，若 METs 本身促进成管，则"抑制成管"与"逆转病理"方向相反，句子需要一个"抑制其增强"的限定。

其二，统计呈现只有星号没有量。全文没有一处效应量、置信区间或精确 p 值，纵轴多为 fold change 而基线未标（是相对未处理对照的倍数，还是相对内参归一后的比值，未说明）。对"部分逆转"这种依赖幅度的结论，缺效应量等于让读者自己从柱子高度目测。

其三，图 7 是机制模式图，正文没有对应图注，图中箭头（尤其从"内吞"指向"FAK 抑制"、从"S1PR2"指向"NF-κB"）没有标注证据强度，读者会把推测性连线当成已验证步骤。

## 四、数据、代码与试剂的可获得性

Data availability 只有一句"分析数据可向通讯作者索取"。这篇论文的骨架是公共数据再分析，可复现性要求比一般实验论文更高：29 个失巢凋亡基因签名如何合并成统一基因集（去重规则、基因符号版本）、GSVA 的分组阈值与核函数、limma 的对照矩阵设计、两套数据集是否做过批次校正、GSEA 的置换类型与基因集大小过滤，都需要代码或至少伪代码。文中给全了软件版本（R 4.2.1、limma 3.62.2、clusterProfiler 4.14.6、GSVA 2.0.7、GraphPad Prism 10.1.2、ImageJ），这是难得的透明度，但没有脚本，版本号只能保证"理论上可重建"，不能保证"结果可复现"。

试剂层面，SKI-II 标了 Sigma-Aldrich，其余 SC79、Dynasore、FTY720、MCC950、GSK872 无货号与批号；MitoTracker 与 FITC-Dextran 给了 YEASEN 货号（40742ES50、40741ES50、61224ES08），这是好的；细胞株 HRMECs 没有写来源、代次与支原体检测。最要紧的还是 METs 的原料与制备，缺这一项，任何实验室都无法复制核心暴露。

## 五、伦理批件与人体样本

动物实验在两处给了委员会名称，但名称不一致：方法学写 Animal Ethics Committee of Shanghai Tenth People's Hospital, School of Medicine, Tongji University，声明部分写 Institutional Animal Care and Use Committee of Shanghai Tenth People's Hospital；两处都没有批件编号。名称不一致与编号缺失，在动物伦理审查里属可修正但必须修正的疏漏。

人体层面问题更实。图 1A 若为作者自测的人外周血（健康对照、无视网膜病变糖尿病、糖尿病视网膜病变三组），则必须有人体伦理批件、知情同意与样本来源说明，而全文的 Declarations 只有动物伦理，Consent for publication 写 Not applicable，没有涉及人类受试者的任何段落。若图 1A 完全来自公共转录组，则测量本身不成立（见另一遍的讨论）。无论取哪种解释，都需要一句明确交代。

## 六、基金、利益冲突与署名

利益冲突声明为"作者报告无利益声明"，属标准表述。基金三项：国家自然科学基金 81500727、上海市第十人民医院临床研究中心 YNCR2C004、上海市第十人民医院研究型医师计划 2023YJXYSB009，均注明由 Min Li 获得，与通讯作者主导的格局一致。81500727 是 2015 年立项的面上项目，与 2026 年发表相隔十年，属可在资助延续性上追问、但不构成问题的常态。

作者贡献写的是：Ying Song、Xin Liao、Hui Li、Min Li 构思设计与监督；Ying Song 执行实验；Xin Liao 做分析与"审核数据"；Ying Song、Le Feng、Guodong Liu、Fang Wang 撰写；Xin Liao、Hui Li、Min Li 修改。两点值得注意：全部实验由一人执行，而全文含生信、细胞、动物、电生理、病理五类工作，工作量与可核查性之间需要读者自行权衡；"audited the data"这种措辞在贡献声明里少见，它暗示存在独立的数据审核环节，但正文没有对应的审核记录或统计复核说明。刘国栋（Guodong Liu）在贡献声明中列于撰写与修改，不是设计者、不是通讯作者，与元数据把该文记为单一作者之间存在层级差。

## 版本与同行评审状态

本文发表于 Journal of Translational Medicine，文本含 Springer 定稿版式要素（Supplementary Information 链接、Publisher's note、完整 Declarations），可判断为期刊正式发表的版本（version of record），不是作者接受稿。正文未见 Review history、peer review file 或 open peer review 声明，该刊是否随文公开评审记录无法从文本核实；投稿轮次、审稿人是否要求补做 METs 表征或失巢凋亡直接测定，均无法核实。未见预印本声明，是否曾在 medRxiv 或 Research Square 发布、若有则与定稿的差异如何，也无法核实。补充材料（Supplementary Table 1 抗体、Supplementary Table 2 引物、Figure S1–S2）在正文中被引用，但其内容本身不在本批判可见范围内。

## 七、归属层级

署名与致谢所指单位为同济大学医学院附属第十人民医院（Shanghai Tenth People's Hospital, School of Medicine, Tongji University），文本中没有出现教研室、研究所或科室一级单位。因此本批判的机构归属只能到院系/医院层级，更细的科室归属无法由署名独立核实。

DeepSeek
