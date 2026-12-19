# IκBα 的翻译后修饰：研究现状（*Frontiers in Cell and Developmental Biology*，2020）
证据基础：全文（*Frontiers in Cell and Developmental Biology*，2020；DOI: 10.3389/fcell.2020.574706）

## 第三遍：写作、报告规范与可复现性

### 药名与蛋白名的拼写错误集中在同一类位置

可核的六处：第 90 段"Thyme quinone (a natural compound isolated from Nigella sativa)"——该化合物的通行拼写是 thymoquinone，"thyme"是百里香属，与黑种草属不同；第 137 段"oprzomib, dilanzomib and malizomib"三种在研蛋白酶体抑制剂的拼写均与通行药名不符；第 97 段"Cullin1, as a scaffold protein, can bind to the N-terminus of Skp1 and the C-terminus of cyclin Rbx1"——Rbx1 是 RING-box 蛋白，属 RING 型 E3 组分，不是 cyclin，"cyclin Rbx1"这个搭配在概念上不成立；第 112 段"in an ATP-dependent mannerr"多一个字母；第 28 段"the two NES suquences"漏一个字母；第 125 段"HeLα cells"把 HeLa 的大小写写错。六处分布在六节里，说明它们不是某一段的手误，而是全稿缺少一轮针对专名的通读。

### 前两张图的图注是缩略语表，后两张才是图注

Figure 1 的图注在交代"Structure and post-translational modification sites of the human IκBα protein"之后，剩余篇幅全部是缩略语解释（IκBα、SRD、ARD、PEST、NES、K、S、Y、C、N、T）。它没有说明图上标出了多少个位点、这些位点属于哪一类修饰、所依据的结构坐标来自哪个 PDB 条目。Figure 2 的图注同样以缩略语清单为主体（LPS、TNF-α、IL-1、H/R、UV-C、IKK、CK2、26S、PI3K、Ubc9、β-TrCP、NPC、CRM1）。相比之下，Figure 3 与 Figure 4 的图注分别按 A、B 分块描述了反应步骤，Figure 3 还点明了"All six residues in the IκBα degron are in contact with β-TrCP"。同一位作者在第三、四张图上做到了事，在前两张图上没做。对读者来说，Figure 1 恰恰是最需要图注的那一张：它是全文唯一的位点地图。Figure 2 还多一层问题——它把 LPS、TNF-α、IL-1、H/R、UV-C 五类刺激与 IKK、CK2、PI3K、Ubc9、CRM1 多条通路画在同一张示意图上，图注却未说明哪些箭头来自同一项实验、哪些是跨研究的拼接，读者会把一张归纳图读成一条经过验证的通路。

### 三个"Regulation of"标题与三个裸标题混用

修饰各节的标题体例不统一：泛素化一节为"Regulation of the Ubiquitination/Deubiquitination of IκBα"，磷酸化一节为"Regulation of the Phosphorylation/Dephosphorylation of IκBα"，而 SUMO 化、谷胱甘肽化、羟化三节分别只写"Sumoylation of IκBα""Glutathionylation of IκBα""Hydroxylation of IκBα"。前两节强调"调控（正反双向）"，后三节只标修饰名，读者据此会以为后三者不存在对应的去修饰过程——事实上文中确实讨论了 SENP 对 SUMO 的切除（第 118 段）。同一处还有大小写问题：标题写"Sumoylation"，正文一律写"SUMOylation"；标题若按英文惯例首字母大写，则应为"SUMOylation of IκBα"。

### 同一句里同一对文献被引两次，却支撑两个不同论断

Introduction 有一句："IκBα is the first in the IκB family to be cloned (Hinz et al., 2012; Annemann et al., 2016) and is one of the members widely studied (Hinz et al., 2012; Annemann et al., 2016)."（第 19 段）同一对综述文献在同一个句子里出现两次，分别支撑"最先克隆"与"研究最广"两个不同的判断。这种写法通常意味着作者在句末统一补引文而未按论断分配。"最先克隆"是一个可由原始克隆论文确立的事实，而所引两篇均为 2012 年与 2016 年的综述，用综述去支撑一个 1990 年代的优先权事实，属于引文层级错配。同段的"NF-κB is then translocates from the cytoplasm to the nucleus"则是明显的语法错误（be 动词与第三人称单数动词并用）。

### 声明与可复现性

文末有 Author Contributions（XW 整理文献、绘图并撰写；HJ 提出构思；HP 整理文献并修订；HJ、WK、QC、JD、YH 监督）与 Conflict of Interest（声明无商业或财务关系），资助信息列国家自然科学基金 81970424、81921001，北京市自然科学基金 7171010、7191012、7182168，北京大学临床医学+X 青年学者项目 PKU2019LCXQ011 与中央高校基本科研业务费。缺的是数据可得性声明：正文既无数据集、无代码，也无补充材料说明，而本文的 Figure 1 位点地图与 Figure 3 的接触残基描述都需要结构坐标才能复核。另需注意，文末没有收稿、接收与出版日期行，读者无法判断文献覆盖的截止时间——对一篇题为"The State of the Art"的综述，这个时间戳的重要性高于一般论文。

### 无法核实（需补充材料）

Figure 1 与 Figure 2 所依据的结构坐标；位点地图上的位点总数；作者贡献中各人对应的具体章节；是否存在补充材料或数据可得性声明；文献覆盖的截止时间；参考文献条目（所据文本无参考文献表）；稿件收稿与接收日期。以上无法从所据文本核实。

## 版本与同行评审状态

本文在批次元数据中没有 peer_reviewed 记录，无法据元数据判定其评审状态。所据文本为 JATS 全文，含摘要、正文九节、四张图注、作者贡献、利益冲突与资助信息，但没有参考文献条目，也没有收稿/接收/出版日期行，因此无法确认其为出版方版本还是接收稿。期刊的同行评审类型（开放评审、单盲或未声明）在正文中没有任何交代；正文亦未出现编辑或审稿人姓名。是否存在预印本、勘误、更正或版本更新，文本中没有任何线索，属无法核实。

DeepSeek
