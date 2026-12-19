# 2022 年多国猴痘疫情的生物学特征与生物安全防控策略（*Biosafety and health*，2022）
证据基础：全文（*Biosafety and health*，2022；DOI: 10.1016/j.bsheal.2022.11.001，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 一处单位错误大到不可能：ITR 比基因组还长

正文写"The variable ends containing 6397 kb long inverted terminal repeats (ITRs) that cover genes involved in host range determination and virulence (Fig. 2)"。同一段前面刚说基因组"≈ 197 kb long"，一段之后就出现 6397 kb 的末端重复——比整个基因组长三十余倍，也远超任何痘病毒的物理容量。合理的写法应是 6397 bp。这类错误在综述里并非无害：ITR 长度是判断基因组可塑性与外源基因容量的参数，单位错三个数量级，读者据此做的任何推算都会失效。同段还有"ITRs composed of short tandem repeats (54 bp/ repeat), hairpin loops (80 bp long, and situated in both side terminal)"，"54 bp/ repeat"的空格与斜杠、"both side terminal"的单复数，都是未校对的痕迹。

### 表格里留着编辑批注与错填的单元格

Table 1 的表头设有"References"一列，但三个数据行在这一列全部空白——也就是说表中每一条结构、基因组与抵抗力数据都没有指向任何文献。表下的注只解释了缩写，没有说明数据来自哪几项研究。Table 2 的问题更直接：Host tropism 一列在 MPXV 与 SARS-CoV-2 两行都填着"Broder"，显然是想写"Broad"，一个形容词被当成宿主范围的取值填进表格；R0 列在 SARS-CoV-2 一行写"Original strain is between 1.4 and 3.9; Delta strain is 5.1; Omicron BA.1 is 9.5; BA.2 is 13.3, and B.A. 4/5 is much higher (18 is not a correct estimation)"，括号里那句是作者对某个估计值的否定，属于内部讨论，不该出现在表格单元格；同一行还写作"B.A. 4/5"，正确的分支名是 BA.4/5。表格在综述里承担"可被独立引用"的功能，这三处使两张表都不能被直接引用。

### 参考文献与正文之间没有编号桥

正文的通篇引用形式是作者名散落句中："Zheng et al. reported the structural predictions of the whole proteomes of three monkeypox variants"、"Dr. João Paulo Gomes, whose research group is from the National Institute of Health (Portugal), published the first draft genome sequence"、"has been proposed by Macdonald"。除此之外，所有定量陈述——8.7%、10.6%、3.6%、0.03%、85%、75 年、8–15 年、1,592 条序列、607 条序列、46 个 SNP、56 处突变、950 × 平均深度——都没有任何编号或年份标注。文末列有 87 条题名式参考文献，其中不少是网址与预印本（virological.org 的四条、CDC 与 WHO 的网页、transportgeography.org 的 R0 页面）。二者无法对接，读者要核对任何一个数字，只能凭题名猜测它出自哪一条。对一篇 2022 年发表、面向生物安全决策的综述，这是最实质的报告缺陷。

### 结构与声明：缺三样必备件

全文由"Biological feature / Epidemiology and transmissibility / Biosafety requirements / Biosafety prevention and control strategies / Conclusion and discussion"五部分构成，没有 Methods（这一点已在第一遍讨论），也没有利益冲突声明、资助声明与作者贡献声明——PMC 正文 HTML 从"Conclusion and discussion"直接进入"## References"，中间没有任何声明段落。对涉及生物安全政策主张、并明确提到"a potential biological warfare agent of bioterrorism"的文章，利益冲突与资助来源的缺席尤其值得注意。全文也没有数据可得性说明，而它引用的 GISAID 与 NCBI 序列数量本应给出检索式与访问日期。

### 术语与拼写：错误集中在标题级位置

小标题里出现两处拼写错误："Heredity of muti-country monkeypox outbreaks in 2022"与"Genetic diversity of muti-country monkeypox outbreaks in 2022"，muti 应为 multi；Table 1 的注写"Acbbreviations"，应为 Abbreviations；Fig. 4 图注写"The historical outbreaks of mokeypox virus (MPXV)"，mokeypox 应为 monkeypox。正文另有"Microscopely, the core of MPXV is described as biconcave"（Microscopically）、"Because of geological limitations"（应为 geographical）、"the nucleoside database on National Center for Biotechnology Information"（应为 nucleotide）、"the meanness of these genetic changes needs to be analyzed later"（meanness 用法不明，疑为 magnitude 或 meaning）、"ACAM200"（应为 ACAM2000）、"Tembexa (brincidofovir), Cidofovir (Vistide)"（同一句内商品名与通用名的大小写不统一）。APOBEC3 介导的突变偏倚被写作"A dinucleotide change bias from T.C. > T.T. or G.A. > A.A."，碱基之间的点号应为连字符（TC>TT、GA>AA），这一处若照原样引用会产生歧义。

### 分支命名的前后不统一，恰好模糊了最关键的区分

"Classification"一节明确写"Clade II consists of two subclades, Clade IIa and Clade IIb"，但此后全文一律使用"Clade II/WA clade"或"Clade II/WA"，再未出现 IIb。2022 年疫情属于 IIb，而 IIa 与 IIb 的流行病学含义完全不同（前者是西非地方性流行，后者是本轮人际传播链）。作者在需要精确区分的地方退回了一个粗粒度标签，使"Clade II 病死率 3.6%"与本轮疫情的实际病死率被混为一谈。

### 图注的信息量不足以支撑图

Fig. 1 的注只有"A) The structure of intracellular mature virion (MV). B) The structure of extracellular enveloped virion (EV)."两句，未标比例尺、未标结构来源（冷冻电镜、模式图还是引用改编）；Fig. 3 的注只有一句"R0 is presumed to be 5."，未标公式、参数与假设人群；Fig. 5 的注给了数据源网址与"as of September 2nd, 2022"，但 A、B 两个面板只有"不同大洲的比例"与"确诊病例与死亡"，未给分母。图在本文中承担了全部视觉论证，而每一张图的注都不足以让读者在不读正文的情况下理解它画的是什么。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段；正文未附审稿历史、编辑姓名或评审报告，期刊采用何种同行评审模式在文本中无法确认。是否存在预印本、勘误或更正，正文没有提及。可确认的是 DOI 10.1016/j.bsheal.2022.11.001 与文末 87 条参考文献的截止形态（多数网页引用标注"accessed 23 July 2022"或"accessed 2 September 2022"）；除此之外的版本信息无法核实。

DeepSeek
