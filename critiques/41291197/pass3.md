# 升高的 PEDF 通过下调 SNARE 复合物抑制 GSIS 促进糖尿病发生（*Communications Biology*，2025）
证据基础：全文（*Communications Biology*，2025；DOI: 10.1038/s42003-025-09061-0，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要里的从句把信号通路的方向写反了

摘要末段原句是 "PEDF suppressed GSIS by downregulating the SNARE complex, which suppresses the PI3K/Akt signaling pathway"。按英语语法，"which" 的先行词是最近的 the SNARE complex，句子读起来是 SNARE 复合物抑制了 PI3K/Akt。而正文的链条是相反的：PEDF 先抑制 PI3K/Akt，Akt 活性下降使 FOXO1 的 S256 磷酸化减少，FOXO1 滞留核内，进而下调 SNARE 三个组分。同一段紧接着的中文式转述 "Thus, targeting PEDF is a potential therapeutic strategy for treating T2DM" 因此没有建立在前一句正确的因果之上。

一粒 "which" 的错位在摘要里代价很高，因为摘要会被数据库、索引与二次评述原样抓取。审稿人本应在这里停一下：如果连摘要的因果箭头都指反了，正文里那些 "through FOXO1" "through transcriptional regulation" 的措辞就更需要逐个核对。同类问题还出现在 Fig. 3 的小节标题 "PEDF inhibiting insulin secretion by downregulate tSNARE complex."——by 后面接了动词原形，且整句是残句。

### 图注是自动拼接产物，缺少自明性所需的三样信息

Fig. 1 的图注以一句结论开头——"PEDF is associated with progression to diabetes."——紧接着是一串 "A Relative mRNA levels… B Schematic diagram… C Blood glucose curves…"，八条子图说明连排成一段，图题与图注、子图说明三者混在一起无法区分。这种形态说明图注是按子图顺序从图库字段机械拼接的，没有经过写作者的整段润色。

按期刊要求，图注至少要给出样本量、误差棒定义与统计检验名称。本文图注给了 n，但没给误差棒：全文没有一张图注出现 "mean ± SEM" 或 "error bars represent" 的字样，唯一的定义躲在 Methods 的 "Statistics and reproducibility" 一句 "All values are expressed as the mean ± Standard Error of the Mean (SEM)"。而 n 指代也不稳定——Fig. 2G 写 "a minimum of 20 islets were isolated from each mouse, with n = 3 mice per group"，明确是 3 只小鼠；Fig. 3A 写 "n = 6" 却不说是小鼠数还是视野数。读者要判断一个免疫荧光强度比值是否可信，必须知道分母是动物还是切片。

### 显著性符号的图例自相矛盾

Fig. 1 图注的符号说明是 "*p < 0.05, **p < 0.01, ***p < 0.001, ****p < 0.0001, #p < 0.05, * vs WT-KO-CD, # vs WT-KO-HFD"。同一行里星号承担了两个互斥的功能：既定义 P 值阈值，又定义比较的另一端是 WT-KO-CD。这种写法在图上有三组（WT-KO-CD、WT-KO-HFD、PEDF-KO-HFD）时必然失效——读者看到 PEDF-KO-HFD 柱子上的一颗星，无法知道它是与 WT-KO-CD 比还是与 WT-KO-HFD 比；而 "**" 与 "****" 又分别对应哪个比较，图例没有交代。

同一图注还把 "#p < 0.05" 单列，暗示 # 只有一个阈值档，而 * 有四个。三组以上的多重比较本应在图注里写清校正方法与两两比较的全部配对，本文既没写校正方法（Methods 只笼统说 "Tukey's or Bonferroni's"），也没列配对。这类符号系统在读者端是无法反解的。

### 报告规范只声明不执行

Methods 末尾两节是 "Statistics and reproducibility" 与 "Reporting summary"，后者写 "Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article"。声明存在，但 ARRIVE 指南里最关键的几项在正文全部缺席：动物如何分配到各组（"the mice were categorized into 3 groups" 没有任何随机化描述）、表型判读是否盲法、有无预设剔除标准、样本量如何确定。同一节写 "All experiments were performed in at least three independent replicates to ensure the reproducibility of the findings"，而体内实验的分母是 6 到 8 只小鼠——生物重复与技术重复在同一句里被合并成一个 "replicates"，读者无法区分 3 指的是三次独立实验还是三次上样。

还有一处技术表述需要纠正：rPEDF 纯化写 "The eluted fraction was concentrated and buffer-exchanged, yielding >98% purity as quantified by BCA assay"。BCA 是总蛋白浓度测定法，不能给出纯度百分比；纯度需要 SDS-PAGE 银染/考马斯亮蓝扫描或高效液相色谱。把定量方法当成纯度方法，会让读者误以为重组蛋白的均一性已被验证，而这恰恰是后面所有 rPEDF 实验的前提。

### 缩写、命名与重复句

正文对同一株细胞的写法不统一：图注用 "Beta-TC-6"，"PEDF downregulates Syntaxin 1A, SNAP25, and VAMP2 through FOXO1" 一节的正文却写 "the nuclear and cytoplasmic proteins of rPEDF-treated BTC-6 cells"，同一段又写 "RIN-m5f and BTC-6 cells"。缩写在首次出现处（"Beta-TC-6"）没有定义就直接另造了一个简称。同类问题包括：糖耐量试验在 Methods 叫 "Oral glucose test"，在图注一律叫 "GTT"；"glucose area under the curve (GAUC)" 定义了缩写但从未给出单位与计算方式（梯形法还是其他）。伦理段落把同一件事写了两遍——"with the approval of the Animal Care and Use Committee of Sun Yat-sen University (approval ID: SYXK 2019-0209). All of the animal experiment procedures were approved by the Institutional Animal Care and Use Committee of the Sun Yat-Sen University."——两句机构名的大小写还不一致（Yat-sen / Yat-Sen）。批号 "SYXK 2019-0209" 的形式更接近实验动物使用许可证编号而非伦理委员会审批号，正文未作说明。

### 交叉引用被补充材料接管

正文对 Fig. S1 的引用覆盖了至少七组互不相关的内容：GO 富集（S1A）、6 月龄糖耐量（S1B–D）、体重（S1E）、2 月龄糖耐量与胰岛素耐量（S1F–H）、高脂饮食后的体重与 PEDF 水平（S1I–K）、胰岛素耐量（S1L–O）、PEDF 中和抗体的糖耐量（S1P–R）。这些内容分属验证、阴性对照、混杂因素排除与药理学干预四类功能，全部压缩进一张补充图，主文只以 "Fig. S1" 一次带过。

其后果是主图讲的故事与补充图提供的支撑之间没有可追踪的对应关系：读者若只看主图，会得到"PEDF 过表达→糖耐量受损→SNARE 下调→Akt/FOXO1"的单线叙事；而补充图里同时存在 6 月龄无表型、体重无差异、敲除后空腹血糖无变化这三条需要解释的观察。作者没有在任何一处交代主图与补充图的分工原则，也没有在讨论里处理这三条观察的含义。

### 数据可得性停留在"向通讯作者索取"

`## Data availability` 的原句是 "The main data and materials supporting these findings appear in the main manuscript. The Supplementary Figs., tables, and uncropped blots can be found in a single PDF named 'Supplementary information'. The source data behind the graphs in the main manuscript can be found in the 'Supplementary Data file'. Additional information is available from the corresponding author upon reasonable request."。

先说值得肯定的部分：提供了未裁剪的原始印迹图，这在 western 密集的论文里是实质性加分。但三样最影响复算的东西不在其中：GSE50398 的再分析代码（差异基因筛选阈值 |log2FC| ≥ 1、p < 0.05、clusterProfiler 的 GO 富集参数都写在 Methods 里，但脚本可轻易重写，只有分组与样本映射无法从正文还原）、rPEDF 的表达载体图谱与序列（自制蛋白，正文只说是 pcDNA3.1 在 DH5α 中表达后镍柱纯化）、以及 PEDF-TG 品系的鉴定方案（品系购自 Cyagen，验证放在 Fig. S6A–C，未给引物）。对一篇结论依赖自制蛋白与自制动物模型的研究，"upon reasonable request" 事实上把可复现性交给了作者的意愿。

### 无法核实（需补充材料）

摘要从句的实际语义是否被编辑或排版改动；各图 n 指代的是动物、切片还是视野；误差棒的实际含义；三组以上比较的配对关系与校正方法；随机化与盲法的执行情况；样本量估算依据；rPEDF 的工作浓度与纯度检测方法；GSE50398 的样本-分组映射表；PEDF-TG 的基因型鉴定引物；分析代码与源数据文件的对应关系。正文与可见补充材料说明均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法从版式判断所见是出版方定稿还是接收稿。可以确认的一点是 `## Peer review` 一节给出了明确的评审信息："Communications Biology thanks Kohjiro Ueki and the other, anonymous, reviewers for their contribution to the peer review of this work. Primary Handling Editor: Christina Karlsson Rosenthal."，说明本文经过外部同行评审，其中一位审稿人具名、其余匿名，这属于该刊常规的透明评审声明；但同行评审报告本身是否随文公开，本文没有交代，无法核实其开放评审的具体程度。正文与 `## Author contributions` 中未见预印本、勘误、更正或版本更新的文字，`## Competing interests` 只写 "The authors declare no competing interests"。资助信息未在可见文本中以独立小节列出，无法核实资助方在研究设计与投稿决定中的角色。

DeepSeek
