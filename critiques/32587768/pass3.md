# FHL1 可作为肿瘤进展中的双刃剑（*Cancer Biology & Medicine*，2020）
证据基础：全文（*Cancer Biology & Medicine*，2020；DOI: 10.20892/j.issn.2095-3941.2019.0420）

## 第三遍：写作、报告规范与可复现性

### 题名与若干关键术语的英文本身就不通顺

题名写作 "Four and a half LIM domains protein 1 can be as a double-edged sword in cancer progression"，"can be as" 不是英语惯用搭配，应为 "can act as" 或直接 "is a double-edged sword"；题名是一篇综述被检索与引用的唯一入口，语法错误会长期留在索引里。正文同类问题还有："FHLA is the preponderant isoform in muscle"（应为 FHL1A）、"The effects of different nutants of FHL1"（mutants）、"EZH2-imediated H3K27me3"（mediated）、"acetylation and ubquitination"（ubiquitination）、"knockdown of FHL1 markedly inhibited CHIKV21 infection"（CHIKV 后多出数字）、小节标题 "Promotory effects of FHL1 in tumor cells"（应为 Promoting）。这些词都出现在承载结论的句子里，不是页脚小字。术语层面还有两处混用：文中 "oestrogen receptors" 与 "estrogen receptors (ER)" 交替出现，"Four and a half LIM domains" 与紧接着的 "four complete LIM domains" 并列陈述，读者需要自行判断"half"指的是 N 端那半个锌指还是第四个结构域的一半。跨物种命名也未区分：文中同时引用人类肿瘤队列与小鼠敲入、敲除实验，却始终只写 FHL1，没有按惯例用 FHL1/Fhl1 区分人鼠，读者无法从句子判断某条结论来自哪一个物种。

### CDC25 一段的三句话彼此冲突

放疗抵抗一节先写 "Mechanistic experiments revealed that FHL1 promotes CDC25 phosphorylation by forming a complex with CHK2 and CDC25 and blocking interactions between the two proteins"：既然形成三元复合体，又"阻断两者相互作用"，读者无法判断 CHK2 究竟还能不能磷酸化 CDC25。紧接着写 "FHL1 induced sequestration of CDC25C in the cytoplasm through binding to 14-3-3 protein, thereby inhibiting CDC25C activity"，方向是抑制；再往下写 eLIM 肽 "blocks CHK2-CDC25 and CDC25/14-3-3 interactions, enhances CDC25 activity and consequently, promotes cancer radiosensitivity"，方向变成激活。三句话在同一个机制上给出三个方向，读者只能靠猜来重建模型。缺的环节也在这里：CHK2 对 CDC25C 的磷酸化位点、该磷酸化如何导致 14-3-3 结合与胞质滞留，这一段一个字都没写；按文中顺序读，FHL1 既"促进磷酸化"又"阻断磷酸化"，既"抑制 CDC25C"又"经 eLIM 增强 CDC25 活性"，四个动作之间没有主语切换的提示。这一段是全文机制密度最高的地方，也是最可能被后来者引用转述的地方；照现有文字转述，几乎必然写出前后矛盾的句子。

### 引用编号到 69，而文献表在所据文本中不存在

正文以数字上标形式引用，最大编号为 69，但文本从摘要一直排到致谢，没有任何 "References" 条目。由此产生两个后果：一是本批判无法核对任何一条引用，包括那句把十一个癌种打包的 "including lung, prostate, breast, ovarian, colon, thyroid, brain, renal, oral, liver, and gastric cancer31–36"；二是自引的份量无法评估——文中至少两处以 "A recent study by our group" 起头（第 40 号），另有多处指向本课题组既有的 Kindlin-2 与 FHL1 工作，而读者看不到这些条目占据总引用的比例。综述的自引比例本身是透明度指标，这里无法计算。时间分布也无从重建：文中用 "twelve years ago"、"a recent publication"、"over the last decade" 这样的相对说法标记文献年代，一旦文献表缺席，这些标记就无法换算成具体年份，读者也就无法判断某些结论是否已经过时。

### 三张图与一张表只剩指引句

正文引用了 Figure 1（LIM 结构域与三种剪接体）、Figure 2（抑癌作用）、Figure 3（磷酸化后促癌的模型图）与 Table 1（FHL1 在肿瘤进展中的相互作用汇总），但所据文本中图注与表格内容全部缺失，只剩 "（Figure 1）" 这样的括号指引。对一篇没有原始数据的综述，图与表就是它唯一的"数据"：Figure 3 承载的是作者自己提出的模型，Table 1 承载的是全部相互作用证据的索引，二者缺失意味着读者拿到的是一段连续叙述，而不是可逐条核查的证据结构。Figure 2 的分量尤其重：抑癌一节并列的六条通路（TGF-β/Smad 与 CK1δ、HIF-1 与 p300/CBP、ER 与 RIP140、AKT、细胞周期阻滞、启动子甲基化）全靠这张图串接，图不在，串接方式只能由文字反推，而文字本身并没有说明这些通路是并列、层级还是互斥。

### 章节取舍与题名不一致

题名把范围限定在 "cancer progression"，但正文用一整节 "Role of FHL1 in virus infection" 讲基孔肯雅病毒的 CRISPR 筛选与 nsP3 相互作用，篇幅与"抑癌"节相当；而结论段对此只字未提，既没有把它并入"双刃剑"框架，也没有说明病毒宿主因子这一身份与肿瘤生物学的关系。同时，"Role of FHL1 in muscle cells" 一节详述肌病与整合素信号，与癌症的联系仅靠"FHL1 是整合素信号组分"一句搭桥。综述的篇幅分配应当服务于题名给出的问题，这里的分配更像按作者熟悉程度排列。比例失衡也体现在数据上：结构域与表达定位两节合计篇幅接近"Role of FHL1 in cancer progression"一节，而后者才是题名承诺的主体；对一名想查"FHL1 在某个癌种里到底上调还是下调"的读者，最有用的信息被压在最薄的一节里。

### 综述缺少最低限度的规范性声明

全文只有一段 "Acknowledgments" 列出十个基金编号（含 81730071、2016YFC1302103、7171005、BMU2018JC004 等），没有利益冲突声明、没有作者贡献说明、没有数据可得性声明、没有检索日期或"文献截止"标注。对综述而言，最后一项尤其重要：读者需要知道这篇 2020 年的文章是否覆盖了 2019 至 2020 年的关键进展。此外，文中没有出现任何方法学小节的痕迹（无 "Methods"、"Search strategy"、"Study selection"），这在 *Cancer Biology & Medicine* 的综述体例中虽属常见，却使全文的可复现性为零——另一位研究者无法用同样的步骤得到同样的文献集。正面之处也应记一笔：基金编号是逐条列出的，而不是笼统写"国家自然科学基金资助"，这在此类综述中并不常见，至少让资助来源可追溯。

### 无法核实（需补充材料）

参考文献表（编号 1–69 的完整条目）；Figure 1–3 的图注与 Table 1 的行列内容；检索策略与文献截止日期；自引比例；利益冲突与作者贡献声明；CHIKV 一节与肿瘤主题的衔接依据；CDC25 段落所依据原始研究的实际结论方向——所据文本均未提供，本批判无法核实。

## 版本与同行评审状态

元数据没有 peer_reviewed 字段，本批判不把"已通过同行评审"作为来自元数据的事实。所据文本为 XML 抽取形态：含 ABSTRACT、Introduction、FHL1 domain structures and isoforms、FHL1 expression and cellular localization、Cellular functions and underlying mechanisms of action of FHL1、Role of FHL1 in cancer progression、Conclusions and perspectives 七个部分与 ACKNOWLEDGEMENTS，标题重复出现一次（元数据行之后又排了一遍 TITLE），是典型的期刊 XML 结构。缺失项包括：参考文献表、全部图注、Table 1 内容、收稿与接受日期、评审人致谢。因此无法判断该刊对本文采用的是单盲、双盲还是公开评审，也无法判断本文是否经历过实质性修回。是否存在预印本、勘误或后续更正，文本内没有线索，无法确认。可确认的只有期刊属性：*Cancer Biology & Medicine* 由中国抗癌协会主办、为同行评审期刊，这属于期刊层面的事实，不能替代对本文具体评审过程的核实。

DeepSeek
