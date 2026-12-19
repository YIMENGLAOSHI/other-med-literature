# RNF115 缺失抑制自噬体成熟与胃癌生长（*Cell Death & Disease*，2020）
证据基础：全文（*Cell Death & Disease*，2020;11:810；DOI: 10.1038/s41419-020-03011-w）

## 第三遍：写作、报告规范与可复现性

### 标题里的 "deletion" 在文中找不到对应实验

标题写 "RNF115 deletion inhibits autophagosome maturation and growth of gastric cancer"，正文全部实验都是 shRNA 敲低。术语在 depletion、knockdown、silencing、inactivation、ablation 五个词之间自由切换：Results 小节标题用 "Knockdown of RNF115 impairs autophagic ﬂux"，下一节标题改用 "RNF115 inactivation impairs autophagosome–lysosome fusion"，Fig. 5 标题又回到 "RNF115 knockdown"。没有敲除小鼠、没有 CRISPR、没有基因缺失等位基因，标题的 "deletion" 属超出实验的概括。对以"缺失导致表型"立论的文章，这是标题层面的第一个不实之处，而它恰好出现在最容易被引用与检索的位置。

### 摘要的 "evolutionarily conserved" 没有物种依据

摘要末段写 "RNF115 may play an evolutionarily conserved role in the autophagy pathway"。保守性需要跨物种数据；本文用到的细胞是 HeLa、HEK293T、BGC823、MCF7（Supplementary Fig. S1b, d, f），全部为人源细胞系；用到的动物是 BALB/c 裸鼠，仅用于荷瘤，不用于机制。Introduction 提到该蛋白在小鼠中称 Rabring7，那是文献转述，不是本文实验。因此"进化保守"是一个无本文数据支撑的形容词。同一段还有 "may act to maintain protein homeostasis under physiological conditions"——本文所有处理的都是营养丰富与 EBSS 饥饿两种培养条件，"physiological" 在此没有对应测量。

### 结构缺两块：数据可得性与作者贡献

全文顺序为 Materials and methods、Acknowledgements、Author details、Conflict of interest、Publisher's note、Supplementary Information、收稿日期、References。Acknowledgements 之后直接跳到作者单位，没有 Author contributions；Supplementary Information 只有一句 "Supplementary Information accompanies this paper at (https://doi.org/10.1038/s41419-020-03011-w)"，没有原始印迹图、质粒目录、原始图像或分析脚本的存放处。基金信息可查（NSFC 91954116、31872827；中国医学科学院 2019PT320006），动物伦理有编号 LA2019203，写 "approved by the Institutional Authority for Laboratory Animal Care of Peking University"，但组织芯片与免疫组化涉及的人源组织没有伦理批号、没有知情同意说明，也没有样本来源机构——而这是本文唯一涉及人的部分。

### 图注只交代误差，不交代检验

Fig. 1–5 的图注统一以符号档位收尾：Fig. 1 是 "*p < 0.05; **p < 0.01; ***p < 0.001"，Fig. 2 多一句 "n.s not signiﬁcance"，Fig. 3 只有 "**p < 0.01; ***p < 0.001"，Fig. 5 只有 "*p < 0.05; **p < 0.01"。没有一条图注写明所用检验。误差棒定义在方法节与图注两处都写 s.d.，这一点是自洽的，应予肯定。但 Fig. 2e（泛素化蛋白印迹）与 Fig. 4g（STX17 在营养丰富与饥饿条件下的丰度）既无定量、无误差，也无统计，却与有统计的面板并列在同一张图内；读者无法从版面上区分哪些结论有统计支持。Fig. 5d 与 5f 的肿瘤与结节照片没有比例尺。

### 拼写错误集中出现在最关键的几张图上

Fig. 1 的标题是 "Depletion of RNF115 casued autophagosome accumulation"（caused 拼错）；Fig. 4 图注写 "with anti-RNF115, anti-GFP, or anti-MYC antibodies, respevtively"（respectively 拼错）；正文 Introduction 的 "Dysfunction of autophagy triggers a wide spectrum of human diseases, including cancer and neurodegenerative diseases" 一句没有引用编号，而同类陈述在下一段带编号；"ubk48-linked or ubk63-linked" 的 K 用小写，与领域内 K48/K63 的写法不一致。这些错误本身不改变结论，但它们的分布值得注意：语言层面的错字被保留，而同一批图注里"用了什么检验、n 是多少"反而无人核对——错误落在哪一层，说明校对停在哪一层。

### 结果节用形容词替代可核对的数字

"RNF115 protein displayed moderate or high expression levels in most gastric adenocarcinoma cells"、"exhibited a diffuse expression pattern"、"The control group developed grossly visible tumors at the site of injection"、"the pLVX-shRNF115 group displayed smaller tumors" 四句都在 Results 而非 Discussion，却不带例数、比例或统计量。Results 的功能是呈现可核对观测；把"多数""较小""可见"留在结果节，等于把定量判断交给读者去猜。反差很明显：方法节的 3 × 10^3 cells/well、five replicates、100/200/400 cells/well、2 weeks、19 天、28 天都写得很精确。精确与模糊恰好分居"材料"与"结果"两侧，这不是偶然的行文习惯，而是缺少"结果必须可复算"这一约束的表现。

### 补充材料承担了太多关键结论

主图只有 5 张，而 omegasome 无变化（S3a, b）、STX17 半衰期（S4）、泛素化链型（S5）、GEPIA 与 KM 分析（S6）、BGC823 的敲低验证与 CQ 反应（S7）全部放在 Supplementary Fig. S1–S7。主图与补充图的分工本身不成问题，问题在于正文对这些结论的表述强度与它们的载体不匹配：Discussion 写 "RNF115 can mediate the stability of STX17" 时，依据是 S4 一张未定量的印迹；写 "The expression trend of STX17 is similar to that of RNF115" 时，依据是 S6c, d 两张未标统计的箱线图。以主图的语气陈述补充图里的证据，读者若不逐一翻查补充文件，会把这些句子当作已证事实。规范的写法是在正文该句后直接标注面板，并说明该面板的 n 与检验。

### 无法核实（需补充材料）

期刊是否要求并收到作者贡献声明；原始印迹图与图像是否随补充材料公开；组织芯片的伦理批件与样本来源；Fig. 5d/5f 的比例尺与肿瘤/结节计数；Fig. 2e 与 Fig. 4g 是否做过定量；qRT-PCR 的引物序列与内参；Western 条带定量软件；抗体稀释比（仅给货号）；KM Plotter 与 GEPIA 的分析参数——正文与可见图注均未提供，本批判无法核实。

## 版本与同行评审状态

元数据中没有 peer_reviewed 记录，本批判只能依据 PDF 自身的形式特征判断。所据文本来自出版方 PDF，含期刊排版页眉 "Li et al. Cell Death and Disease (2020)11:810"、DOI 页脚与 "Ofﬁcial journal of the Cell Death Differentiation Association" 标识，可确认为出版版本（version of record），而非接收稿或作者稿。首页列出处理编辑 "Edited by B. Zhivotovsky"，说明经过编辑流程，但期刊的同行评审类型（单盲、双盲或开放评审）在正文中没有任何交代。末页给出 Received 25 November 2019、Revised 13 September 2020、Accepted 15 September 2020，修回与接收相隔近十个月，说明经历过实质性修改，但审稿意见与逐点回复未随文公开，无法核实改了什么。全文未见预印本编号、勘误（correction/erratum）或版本更新说明；本批判无法确认是否存在后续更正。

DeepSeek
