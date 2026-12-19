# p53 与 SIRT6 协同调控心磷脂的从头合成（*Cell Death & Disease*，2018）
证据基础：全文（*Cell Death & Disease*，2018；DOI: 10.1038/s41419-018-0984-0）

## 第三遍：写作、报告规范与可复现性

### 图注只说 n，不说误差线含义、检验方法与比较对象

Fig. 4、5、6 的图注统一收在 "The bar (−) represents the means (n = 3)"，读者拿不到三样最基本的信息：误差线是标准差还是标准误，显著性由哪种检验给出，星号对应哪两组比较。Fig. 4 的 a–d 四个面板图注写 "HCT116 and LoVo cells were treated with PA (0.1 and 0.2 mM) or untreated"，而正文只用一句 "Similar results were found in LoVo cells (Fig. 4a–d)" 带过，同一批面板里哪个柱是 HCT116、哪个是 LoVo，图注没有区分。Fig. 1 的 g、h 两个实时 PCR 面板与 a–f 的印迹面板共用同一句图注，定量与半定量的读出被混在一条说明里。图注也没有交代每个面板的重复是否独立、图像是否被裁剪拼接，而文中多张印迹显然来自多次曝光。读者因此无法判断"三条带"是三次实验的代表性结果，还是三次上样中挑出的一条。

### 三个关键结论只在补充图里，正文只留占位引用

LoVo 细胞的重复（Supplementary Fig. S1A–D）、HepG2 细胞的重复（Supplementary Fig. S2A–D）、以及作为"共激活"机制一环的 H3K56Ac 结果（Supplementary Fig. S3A、S3B），正文全部以括号引用代替描述，没有一句交代趋势、幅度或方向。所据文本中这些补充图只有链接与编号，没有图注与数据。对于一篇需要靠"三株细胞一致"来支撑普适性的论文，把跨细胞系的重复放在不可读的补充材料里，等于把可核查性交给了附件；而 H3K56Ac 这一条更特殊——它是唯一把 SIRT6 的酶活与转录联系起来的实验，却被降级到补充图。讨论虽然用一句话转述了该结果，但"mediated by SIRT6"这一表述在正文里没有任何数值或方向支撑。

### 与所引文献的方向冲突被一句 "Consistent" 抹平

讨论在引用 SIRT6 去乙酰化 p53 的两项研究（K382 与 K381）后写 "Consistent with these studies, we show here a link between p53 and SIRT6 in the regulation of lipid metabolism"。但这两项工作的结论是 SIRT6 的去乙酰化降低 p53 的稳定性与转录活性，与本文"p53 与 SIRT6 协同激活 CDS1/CDS2"的方向相反。作者既没有讨论同一对蛋白如何在两种情境下呈现相反的调控符号，也没有引用任何解释（如修饰位点、细胞类型、刺激类型差异）。此外，引言提到 lncPRESS1 通过隔离 SIRT6 阻止其上染色质，本文提出的"p53 直接招募"与这条已被报道的间接机制之间是什么关系，讨论只用 "Here, however, we show" 一句转折，未做整合。若两者同时成立，则 p53 对 SIRT6 染色质定位的净效应取决于 lncPRESS1 的相对丰度，这一点在讨论中完全缺席。

### 突变体与细胞系的命名不符合领域惯例

"p53 (175RH)" 这种写法把突变位点与替换方向压缩成一个数字串，领域通用写法是 p53-R175H；正文虽在括号里补了 "(arginine to histidine)"，但同一段又出现 "the p53 (1–355 aa) fragment" 与 "p53 (175RH) plasmid" 混排，读者需要反复推断。细胞系写作 "HCT116 (p53−/−)"，未给亲本与缺失株的目录号区分。语法层面还有 "An His-tagged p53 protein was expressed in bacteria"（冠词误用）。这些不改变数据，但会拖慢审读，且在方法学上属于应当由编辑与校样拦下的问题。抗体一节的商品化试剂都用英文商品名与货号标注，唯独自制或赠予的质粒没有给 Addgene 编号或图谱来源，读者若要索取只能写邮件。这类细节在方法学复现中往往比结论更重要。

### 抗体与引物信息是本文可复现性最好的部分

值得肯定的是试剂层面写得相当具体：抗 SIRT6（2590s, Cell Signaling）、抗 H3（ab1791）、抗 SIRT1（sc-74465）、抗 SIRT7（sc-135055）、抗 p53（sc-126）、抗 RNAP II（ab817）、抗 β-actin（TA-09）均给出货号与厂商；实时 PCR 的八对引物（actin、p53、SIRT6、CDS1、CDS2、PTPMT1、CRLS1、p21）全部给出序列；ChIP 引物连扩增片段坐标一并给出；GST pull-down 的载体（pET28b+、pGEX-4T3）、缓冲液（TEN）、孵育条件（4 °C、4 h）都可照做。相比之下，细胞培养部分没有给血清批号、传代代数与支原体检测记录，抗体稀释比也未标注，复现的短板集中在细胞与稀释环节而非试剂身份。ChIP 的超声条件写作"平均 DNA 长度 500–1000 bp"，这个区间偏宽，而片段大小直接决定富集的分辨率与假阳性率。缓冲液配方（buffer I 与 buffer II）倒是逐步写清，可以照做。

### 没有数据可得性声明，模型图替代了数据

全文没有 Data availability 一节，也没有说明原始印迹图、实时 PCR 的 Ct 值或 ChIP 的富集倍数是否可以索取；Fig. 6e 是一张示意模型图，正文以 "we propose a model, whereby SIRT6 serves as a co-activator of p53" 引出，但这张图的所有箭头都来自前文的定性观察，没有一条带定量标注。Supplementary Information 仅给出 DOI 链接。对 2018 年的 Cell Death & Disease 而言，这并非违反当时的规定，但它使本批判无法核对任何一条原始数值。作者本可以在投稿时以补充表形式给出每条带的灰度比值与每次 ChIP 的富集倍数，这类数据不占版面，却是判断"显著"的唯一依据。文中对定量结果的处理基本停留在定性层面：读者看到的是"升高""降低""恢复"这些方向词，而不是灰度比值、富集倍数或抑制百分比。

### 语言润色服务与利益冲突的披露是规范的

致谢写 "We thank Dr. Jessica Tamanini (Shenzhen University Health Science Center, ETediting) for language editing the manuscript prior to submission"，把第三方润色服务写进了致谢，这在当年并不普遍，属于加分项；利益冲突声明 "The authors declare that they have no conflict of interest" 与单位署名（北京大学医学部基础医学院生物化学与分子生物学系、深圳大学医学部）相互对应，七项国家与地方基金编号齐全。相对欠缺的是作者贡献的粒度：除前三位作者外，其余十一位统一写作 "assisted in the experimental process"，读者无法判断谁负责 ChIP、谁负责脂质相关实验。基金列表里同时出现国家自然科学基金重点项目（81530074）与国际合作项目（81720108027），与本文跨北京、深圳两地的署名结构一致，这一点没有可质疑之处。

### 无法核实（需补充材料）

补充图 S1–S3 的实际图注与数据；Fig. 1 各面板的误差线定义与统计检验；抗体稀释比与血清批号；细胞传代代数与支原体检测记录；实时 PCR 的引物扩增效率与 Ct 值；ChIP 的富集倍数与输入对照比例；原始印迹图是否可索取——所据文本与公开附件均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 peer_reviewed 字段，因此本文是否经过同行评审不能作为来自元数据的事实使用。所据文本是出版方 PDF 的抽取形态，保留了双栏排版残留（页眉 "Li et al. Cell Death and Disease (2018)9:941"、页脚 "Official journal of the Cell Death Differentiation Association"、页码 "Page 2 of 12" 至 "Page 12 of 12"），正文结构完整：摘要、引言、六个结果小节、讨论、Materials and methods、致谢、Author details、Author contributions、Conflict of interest、Publisher's note、Supplementary Information、44 条参考文献。可确认的编辑信息有三项：处理编辑署名 "Edited by: Z.-X. Xiao"；稿件时间线为 "Received: 13 April 2018 Revised: 28 July 2018 Accepted: 20 August 2018"，即修回一次、审稿周期约四个月；出版方声明 "Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations"。文本中没有评审人姓名、没有评审报告、没有 "Peer review information" 一节，也没有预印本平台标识或勘误、更正、撤稿声明。据此只能判断该刊在 2018 年未随文公开评审材料，评审形式（单盲、双盲或公开评审）无法确认；是否存在预印本版本、是否有后续更正，同样无法确认。

DeepSeek
