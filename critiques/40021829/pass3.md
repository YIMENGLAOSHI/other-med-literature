# 田鼠对日本血吸虫天然抗性的结肠内容物与血清代谢组学分析（*Scientific Reports*，2025）
证据基础：全文（*Scientific Reports*，2025；DOI: 10.1038/s41598-025-91164-z，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### ARRIVE 被写成声明，却没有被执行成条目

「Ethics statement」一节的最后一句是「This study was conducted as recommended by the ARRIVE guidelines」。按 ARRIVE 的条目，声明之后必须能对应到随机化方法、盲法实施、样本量依据、纳入排除的逐只计数与动物特征表。本文这四项都只有半句：随机化只有「randomly divided into two groups」而不说方法；盲法只有「the experimenters were different and blinded」而不说谁被设盲、如何揭盲；样本量只有「selected based on previous experience and published literature」；排除只有「Animals with significant weight differences and schistosome infection unsuccessfully ... were excluded」而不给只数。读者能读到的是一句合规表态，能核对的条目一个也没有。

### 图注把另一张图的数量搬了进来，且文字在词中间断裂

Fig. 4C 的图注原文是「Hafter infection (194 upregulated and 38 downregulatedeatmap of the differential colon aqueous extract metabolites between infected and uninfected ICR mice」，一个插入语被塞进了「Heatmap」这个词的中间，而插入语里的 194 与 38 属于 Fig. 5E 的田鼠特异代谢物拆分（232 = 194 + 38），与水鼠无关。同一处正文说的是水鼠结肠「35 of which were increased significantly」与「73 metabolites were decreasing」。这类断裂与串号通常意味着图注在版本替换中未与正文同步；对读者而言后果是具体的：若相信图注，水鼠的感染反应有 194 个上调，若相信正文则只有 35 个，而「田鼠特异」恰恰是在这个数上做减法得出的。

### 八组标签只在图注里出现一次，之后再无定义

Fig. 1 图注定义了 Mf0C、Mf14C、Mm0C、Mm14C、Mf0B、Mf14B、Mm0B、Mm14B 八个缩写，其中「14」指感染后两周（14 天）。此后再没有任何一处提醒读者「Mf14」是两周而非 14 周，也没有一张表把八组与样本量、体重、虫荷并列。方法节给出的 5 只/组与质控后剩 4 例血清，读者需要自己在图注与正文之间拼接才能猜出每组 n。对一篇以组间比较为全部内容的论文，样本清单是最基本的自明性要求，本文把它留成了拼图。

### 基质名称与实际操作不符，「结肠」被丢弃后仍被当作器官解读

「Sample collection and preparation」一节的原文是「the colon was found and then the colonic contents was collected at frozen pipes, then the colon was discarded」，随后「the colonic contents were added MeOH and glass bead in turn ... to prepare the colon aqueous extracts」。两处都指向同一事实：被测的是肠腔内容物的甲醇提取物，结肠组织已被丢弃。但全文一律称其为「colon aqueous extracts」，并在讨论中沿「gut-liver axis」把结果解释为肠道对肝脏的抗性贡献。名称上的「aqueous」与甲醇提取矛盾，「colon」与「contents」矛盾；当基质实际上是食糜、菌群与宿主脱落细胞的混合物时，任何归因都必须先交代这一层的组成，而本文没有做菌群测序，也没有做饮食记录。

### 摘要点名的六个「指标」在正文里分散在三张不同的补充表

摘要写「for example, nonadecanoic acid, hesperetin, glycocholic acid, 2-Aminobenzoic acid, 6-hydroxydaidzein and spermidine」为可用的 indicators。「Discussion」为它们标注的出处分别是 Supplementary Table 9、Supplementary Tables 1 and 9、Supplementary Table 9、Supplementary Table 10、Supplementary Table 10、Supplementary Table 10，即同一句话里的六个化合物散落在三张表、两个基质（结肠内容物与血清）中，而摘要并未说明哪一个来自哪种基质。读者若只读摘要，会以为这六个分子构成一组可在同一份样本里测出的标志物组合；实际上它们是两份不同基质、两套不同比较的集合，彼此之间没有共同的检测平台与阈值。

### 数据可得性声明没有给出任何可复现路径

「Data availability」一节的全文是「Data is provided within the manuscript or supplementary information files」。非靶向代谢组学的可复现性依赖三样东西：原始谱图（mzML 或 RAW）、带 m/z、保留时间、加合离子、二级谱匹配分数的鉴定表，以及 XCMS、MetNormalizer、MetaboAnalyst 的参数与版本。本文三样都没有落到可获取的位置——鉴定结果只以 Supplementary Table 1 至 10 的编号被引用，参数只写到软件名，没有版本号与关键阈值（除「< 30 ppm」与 RSD 30% 之外）。以这样的声明，第三方无法复算 232 与 79 这两个数字，也无法判断六个头条代谢物的鉴定是否达到可报告水平。

### 伦理段落的结构在 HTML 版本里是空的

「Ethics statement」给出批准号 CSU-2022-0654，归属中南大学实验动物福利与伦理委员会，但动物饲养地在湘雅医学院，田鼠「from the Dongting Lakes region」经公司购入；野外来源动物的捕获与运输许可、以及这批田鼠究竟是野捕还是实验室繁育，正文均未说明。更直接的问题是 HTML 版本中「## Declarations」这一小节只有标题、没有任何内容，紧接着就是「## Competing interests」。伦理与许可声明被放在一个空壳小节之下，读者无法确认除批准号之外是否还存在其他声明（例如动物福利终点、麻醉过量方式的具体剂量），而方法节只写到「euthanized by CO₂ inhalation」。

### 结论段与讨论末段的方向相反

「Discussion」的最后一段写「no experiments have shown that these metabolites are directly involved in M. fortis resistance to schistosomiasis infection in our study」，并明确提示差异「might come from physiological differences of the different species」，这是一个准确的自限表述。紧接着的「Conclusion」却写「we demonstrated that the metabolites were significantly altered ... and associated with the time course」，并把六个化合物定为「significantly and specifically increased in M. fortis」。同一篇文章在相邻两节里，一边说没有实验证明因果，一边用 demonstrated 与 specifically 收束。这种前后不一致不是修辞选择，它决定了摘要在文献中被如何引用：绝大多数读者只取结论句。

## 版本与同行评审状态

本文所据文本取自 PMC 正文 HTML，而非出版方 PDF 排版版，故无页码、无期刊页眉页脚，无法从版式判断是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，正文亦未交代 *Scientific Reports* 采用何种同行评审模式（该刊通常发布评审记录，但本文文本内未见评审历史链接或说明）。正文未提及预印本、勘误、更正或版本更新，因此是否存在早期版本无法核实。可以确认的是：文中出现了明显的图注断裂（Fig. 4C 的「Hafter infection ... eatmap」），若该错误在出版版中仍存在，则说明校对环节未覆盖图注；若已修正，则本批判所据文本为较早日版本。此项只能标注为无法核实，不作推断。

DeepSeek
