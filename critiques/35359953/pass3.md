# IL25 通过上调转录因子 GLI1 增强小鼠结肠炎相关肿瘤发生（*Frontiers in Immunology*，2022）
证据基础：全文（*Frontiers in Immunology*，2022；DOI: 10.3389/fimmu.2022.837262，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 方法节标题把 Western blotting 写成了 Western bolting

Methods 里第七节的标题原文是 "Western Bolting"。同一节正文写的却是 "total cellular protein (30 ug) was subject to western blot analysis"，抗体表与仪器也都指向印迹法。标题里的 bolting（螺栓固定）与 blotting（印迹）只差一个字母，但这是小节标题，是读者与索引系统定位方法的第一入口。

同类问题在全文密集出现：免疫荧光的二抗写成 "Alex Flour 488-Donkey anti-rat IgG"（Alexa Fluor）；流式与切片里的凋亡标记写成 "Tunel"（TUNEL，末端脱氧核苷酸转移酶介导的 dUTP 缺口标记）；动物伦理段写 "approval number: SCXK2019-0209) meted with the China guideline of GB/T 35892-2018"（meted 应为 met，且整句语法不成立）；讨论里写 "IL25 may play a curial role in chemotherapy resistance"（crucial）；人体样本段写 "All procedures were performed under consensus agreements"（应为 informed consent），这个短语在同一作者的另一篇论文里也出现过，属于模板句的残留。

单看每一处都不影响理解，合在一起说明成稿未经过一次逐句校对。对一篇要被人按 Methods 复现的实验论文，方法节的用词精度就是可复现性的一部分——"Alex Flour" 在试剂检索里查不到，"TG assay kit (A111-1-1)" 是否被误写也同样无法从用词上判断。

### 图注里出现了"负负得正"这样的算术比喻

Fig. 7 是全文的机制模式图，其图注原文是 "Proposed model for the roles and functions of IL25 in promoting CRC stemness. IL25 can inhibit p-AMPK and lead to GLI1 accumulation. It also stimulates SHH secretion by the means that minus times minus equals plus, thereby GLI1 binding with SMO. In nuclear, GLI1 can promote stem cell markers and ABC transporters expression."

"minus times minus equals plus"（负负得正）被写进了正式图注，用来解释 IL25 抑制 p-AMPK、p-AMPK 抑制 SHH，因此 IL25 促进 SHH 这一双重否定。作为实验室内部的推演口诀可以理解，作为图注不合适：它不是任何一个可测量的量，读者无法据此核对任何数据点。同一句还有一处方向性错误——"thereby GLI1 binding with SMO"，GLI1 是锌指转录因子，在核内起作用，不与膜上的 SMO 结合；SHH 结合的是 PTCH1，PTCH1 解除对 SMO 的抑制。这句把通路的三级关系压成了一次结合。

模式图在一篇机制论文里承担的是"读完全文后带走什么"的功能。当这张图的说明句同时包含一个比喻与一处通路错误，读者带走的理解就会偏离正文的数据。

### 伦理批号写成了实验动物生产许可证号，人体部分没有批号

Ethics Statement 一节原文是 "The animal study was reviewed and approved by the Institutional Animal Care and Use Committee (IACUC) of Sun Yat-sen University (approval number: SCXK2019-0209)"。SCXK 是实验动物生产许可证的编号前缀（与 SYXK 使用许可证相对），不是伦理委员会的审批号；Methods 的动物段也用了同一个编号，并附上 "GB/T 35892-2018"（这是实验动物福利伦理审查指南的国家标准）。

也就是说，全文给出的动物伦理信息是一个许可证号加一个国家标准号，唯独没有 IACUC 的审批批号与批准日期。Frontiers 的投稿要求里，动物实验须给出伦理委员会名称与批号，本文的这一项实际上没有满足。

人体部分更空。Methods 写 "the use of medical records and histological sections has also been approved by the ethics committee in SYUCC"，Ethics Statement 写 "reviewed and approved by the Sun Yat-sen University Cancer Center"，两处都没有批号。商业组织芯片（HColA150CS02）的伦理责任归属也没有说明——供片方是否取得了原捐赠者的知情同意，本文只字未提。

还有一处概念混用：动物实验段写 "This study was conducted following the ethical principles derived from the Declaration of Helsinki and the Belmont Report"。赫尔辛基宣言与贝尔蒙报告都是人体受试者研究的伦理文件，与 AOM/DSS 小鼠实验无关。这句话放在动物段里，暴露的是伦理模板的机械套用。

### 没有声明任何报告规范，而正文自称符合的部分也没有落实

Methods 里没有 ARRIVE 的字样，也没有 CONSORT、STROBE 之类（本文不涉及临床试验，前两者中只有 ARRIVE 适用）。ARRIVE 的核心条目在本文的缺席情况与上一节所列一致：无随机化、无盲法、无样本量依据、无人道终点、无麻醉与镇痛方案（AOM 腹腔注射、DSS 饮水、结肠取材均涉及操作痛）。

有一处细节可以说明这种缺席的实际后果：Fig. 2 图注写 "IL25KO or WT control mice were given an intraperitoneal injection of AOM on day 1, 2.5% DSS in drinking water for 7 days starting on days 7, 28, and 42, and euthanized on days 70 and 112"。这里说了处死时点，却没有说动物在实验中途死亡如何处理——Fig. 2B 是一条生存曲线，意味着有动物在中途死亡。生存分析里中途死亡的动物是计入事件还是删失、尸检是否确认死因与肿瘤相关，这些决定了 Fig. 2B 的解读，图注与 Methods 都没有交代。

### 图注的自明性：阈值、单位与样本量

Fig. 1D 图注写 "High IL25 expression was considered IHC-Score >6. The patients with CRC were divided into 2 groups according to the intra-tumor IL25 IHC-score: low group (n = 34), high group (n = 15)"。正文给出的肿瘤组平均 IHC 评分是 4.608，中位数必然更低；阈值设在 6 意味着"高表达组"是高于肿瘤均值的少数群体。这个阈值是怎么定的、是否参考了生存数据，图注与 Methods 都没有说，而 15 对 34 的不平衡分组会让 log-rank 检验对少数一侧的个别事件很敏感。

同一图注里 "median = 19.76" 与 "median = 38.65" 没有单位。Fig. 3D 的类器官实验写 "Frequency (down) and representative day-7 images (up) of human colon adenomatous organoids treated with/without IL25 (50 ng/ml)"，没有给患者例数、每例的复孔数与批次数——人源类器官的个体间异质性远大于细胞系，缺了例数就无法判断这个结果是来自一位患者还是多位。Fig. 5A 的图注只写 "nominal p < 0.05"，把 GSEA 的显著性标准降到了不做多重校正的 nominal 层面，却未标注置换次数与基因集库版本。

还有一处编号习惯的不统一：正文混用 "Figures 2D, I, J and Figure S2A" 与 "Figure 1A"、"Figures S1A, B"，同一段里 Figures 与 Figure 交替出现。这不影响语义，但说明交叉引用是手写的而非从文献管理工具生成，也解释了为什么会出现正文引 Fig. 2J 两次而结论相反的情况。

### 摘要里的三个"首次"与一处术语误用

摘要末段写 "Our results first demonstrated that IL25, as a new potent endogenous Hedgehog pathway agonist, could be an important prognostic factor and therapeutic target for CRC"。讨论里同样的说法出现三次："We first demonstrated that IL25 maintained CRC stemness through inhibiting p-AMPK and increased GLI1"、"Our research first identified that IL25 could activate the Hedgehog signaling pathway by inhibiting p-AMPK"、"our research first demonstrated that IL25 was elevated in CRC and inhibited p-AMPK"。

"agonist" 这个词用错了。激动剂指与受体结合并激活它的配体；IL25 是细胞因子，其受体是 IL-17RB（引言里作者自己写了这一点），本文从未证明 IL25 与 Hedgehog 通路的任何组分（SMO、PTCH1、GLI1）发生结合。它至多是一个上游调节因子。"endogenous agonist" 这个提法把一个未经检验的结合关系写成了既成事实。

"首次"的三次重复也缺少限定。同一段讨论里，作者引用了 "a recent study showed that p-AMPK could phosphorylate GLI1, thereby promoting GLI1 degradation" 与 "However, the relationship between IL25 and GLI1 had never been reported"。把新颖性限定在"IL25 与 GLI1 之间"是可以成立的；但摘要里的"首次"没有这个限定，读者会理解为整条 p-AMPK-GLI1 轴都是本文提出的。

### 数据可得性只有一句话

`## Data Availability Statement` 的全文是 "The original contributions presented in the study are included in the article/Supplementary Material. Further inquiries can be directed to the corresponding authors."。

这句话没有提供任何可下载的对象。本文没有产生自己的测序数据，所有计算分析都基于公共数据集（GSE17258、GSE17538、GSE41258），因此真正需要公开的是三样轻量的东西：三个数据集各自的样本清单与 IL25 高/低分组标签、GSEA 使用的基因集文件与运行参数、以及 Fig. 1C 与 Fig. 1D 那 123 例与 49 例的病例级数据表（去标识后）。这三样都不涉及隐私，也不涉及第三方限制，公开成本极低。缺了它们，Fig. 5A 的 GSEA 与 Fig. 1D 的生存曲线都只能被相信，不能被检验。

资助段倒是写得完整，列出九项基金并声明 "The funders had no role in study design, data collection, analysis, decision to publish, or preparation of the manuscript"，这一句属于常规表述，无法独立核实。

### 无法核实（需补充材料）

AOM/DSS 方案的最终版本；123 例的来源与去重规则；IHC 高表达阈值的确定依据；Fig. 3D 人源类器官的患者例数与批次数；GSEA 的基因集库、置换次数与分组规则；三个 GEO 数据集的平台与样本量；IACUC 审批批号与批准日期；人体样本的伦理批号；组织芯片供片方的知情同意安排；中途死亡动物的处理方式与死因判定；ABCC2/ABCC5 的外排功能读数；奥沙利铂的 IC50 与剂量-反应参数。以上在正文与可见补充材料说明中均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，也无法从版式判断所见是出版方定稿还是接收稿。文本中未出现 "Edited by" 或 "Reviewed by" 的署名行，也没有作者回复审稿意见的往返记录，因此该刊通常采用的评审人署名方式（具名或匿名）在本文中无法核实；可以确认的只是文末保留了 "Publisher's Note" 与"编辑与审稿人"的免责表述，说明稿件经过了编辑流程。正文、致谢与作者贡献中未见预印本、勘误、更正或版本更新的文字，`## Conflict of Interest` 只写 "the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest"。Frontiers 通常在文章页首标注收稿、接收与发表日期及专刊信息，这些字段在本批文本中均未被保留，发表时间线无法核实。

DeepSeek
