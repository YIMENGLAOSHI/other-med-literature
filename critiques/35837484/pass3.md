# 铁死亡的机制及其与神经退行性疾病病理的联系（Frontiers in Aging Neuroscience，2022）
证据基础：全文（PDF 全文；DOI: 10.3389/fnagi.2022.904152）

## 基因名与化合物名出现了会误导读者的错误

最需要改的一处是把 HTT 写成 HTTP。HD 一节写"In the first exon of the HTTP gene, the CAG triplet expands and repeats"，Table 2 里也写"HTTP gene variants"。HTTP 是一个完全不同的缩写（超文本传输协议，或某些文献中的其他含义），在亨廷顿病语境里只应是 HTT。这个错误出现在正文与表格两处，检索"HTT CAG repeat"的人不会命中本文，读者也会怀疑作者是否核过原文。

第二处是 GLS2 段落的"AOA"。原文写"The GLS2 inhibitor compound 968 and artificial oocyte activation (AOA) inhibit erastin-induced ferroptosis"。AOA 在铁死亡文献里指 aminooxyacetic acid（氨基氧乙酸），是一种转氨酶抑制剂；把它展开成"人工卵母细胞激活"是明显的术语错误，而且与上下文（谷氨酰胺分解、erastin 诱导的铁死亡）完全不搭。

第三处是"classic ferroptosis inducers such as erastin and sulfadiazine block the absorption of GSH by inhibiting the systemXC−"。磺胺嘧啶（sulfadiazine）是抗菌药，铁死亡研究里与 erastin 并列的经典 system Xc− 抑制剂是柳氮磺吡啶（sulfasalazine）。两者英文只差几个字母，但化合物完全不同，读者若照此选购试剂会买错。

第四处是 Nrf2 的全称写作"Nuclear factor 2-related erythroid factor 2"，规范写法是 NF-E2-related factor 2（核因子 E2 相关因子 2），现有写法把两个词序打乱。类似的小错还有"six-transmembrane epithelial antigen of prostrate 3"，prostrate 应为 prostate；"play an central role"冠词错误；"Tf/TfR1 complex that entry into cells"应为 enters。

## 排版层面的 systemXC−

全文把 system Xc− 写成"systemXC −"或"SystemXC −/GSH/GPX4"，上标负号被拉成独立字符，且 X 与 C 之间的空格消失。这个写法出现频率极高（几乎每个小节都有），在 PDF 抽取文本里尤其明显。严格说这类问题可能部分来自排版与抽取，不能全部归给作者；但同一篇里"GPX4"与"Gpx4"混用、"Gpx4NIKO"未在首次出现时给出全称（应为 Gpx4 neuron inducible knockout），这些属于作者层面的不一致。

## 表格与图注的信息量

Table 1 的维度设计（形态、膜、胞质、胞核、遗传物质、特殊结构、生物学特征、免疫学特征、调控分子、诱导剂、抑制剂）是清楚的，但"诱导剂/抑制剂"两栏只有名称，没有剂量与体系；表下也没有列出对应的参考文献编号，读者无法知道某一行依据的是哪篇。Table 2 的"References"列给了作者与年份，这一点比 Table 1 好；问题在列间逻辑（分子改变、基因变异、影像发现混在同一列），以及"HTTP"错误的传播。Figure 1 与 Figure 2 的图注写得较完整，但都没有说明"实线代表直接作用、虚线代表间接或推测"，读者无法区分已证实的生化反应与通路串联。

## 参考文献与正文的对应

全文 196 条参考文献，数量与覆盖面都够，格式基本统一（作者、年份、题名、刊名、卷、页、DOI）。正文采用作者—年份标注，比编号制更利于核对，这是优点。缺陷在于：部分段落的论断堆叠了五六条引用（例如铁代谢四条摄取路径那一段连续引用 Kawabata 2019、Kosman 2020、Ji and Kosman 2015、van Raaij 2019、Li et al. 2009、MacKenzie et al. 2008、Liu et al. 2022），读者无法判断每一条具体支持哪一个分句；Table 1 的整表依据则以一大串引用挂在首句，等于把整表交给一组文献背书。另有个别条目的 DOI 在排版中被断开（例如 redox 一文写作"10.1016/j.redox.2020.10 1744"），属抽取噪声，不能据此判断原文有误。

## 关键词与正文用了两个不同的术语

关键词写"oxidative stress"，正文却几乎一律用"oxidative distress"（例如"RCD caused by oxidative distress in the intracellular microenvironment"），Table 1 的"生物学特征"一栏又写回"Oxidative stress"。这两个词在氧化还原生物学里含义不同：后者特指超过生理调节能力的氧化损伤，前者是更宽泛的氧化应激。作者显然是有意选用后者（引言引的是 2018 年细胞死亡命名委员会的定义），但关键词、正文与表格三处不统一，读者检索时会漏掉，阅读时也会以为作者在两种概念之间摇摆。同理，"Gpx4"与"GPX4"、"system Xc−"与"systemXC −"在同一页内交替出现，属校对层面的不统一。

## 引用密度与可读性

铁代谢一节有一段的连续引用达到七条（Kawabata 2019；Kosman 2020；Ji and Kosman 2015；van Raaij 2019；Li et al. 2009；MacKenzie et al. 2008；Liu et al. 2022），句子被引用切得很碎，读者很难判断哪一条支持哪一个分句。Table 1 的做法更极端：整张表的依据以十余条引用挂在首句，等于把五行十列的信息交给一组文献共同背书。作者—年份制本来便于核对，引用密度过高反而降低了可核性。较合适的做法是在每个分句末尾挂一条最直接的来源，其余放入"进一步阅读"。

## 声明与署名

有作者贡献（构思、文献收集、撰写）、有基金（国家自然科学基金 82171194、81974155、91949204、81830037、81971145、81901333，上海市科委生物医药科技支撑项目 22S31902600）、有利益冲突声明、有致谢（Qihui Wu 校对）。缺数据可得性声明（综述可不设，但宜写明不适用），也缺图表再版许可说明——Figure 1 与 Figure 2 若为作者自绘则无此问题，文中未说明。署名方面，Yiyan Sun 与 Xiaohuan Xia 并列第一作者，通讯作者为 Jialin C. Zheng、Jian Huang、Jianhui Liu；六个单位分属同济大学附属同济医院、上海市第四人民医院与上海交通大学系统生物医学研究院，属跨机构合作。按批次规则，本文只能定位到院系/医院层级，科室归属需另行核实。

## 版本与同行评审状态

所据为出版社 PDF 全文，含刊头、作者与单位、通信作者、"Received: 25 March 2022; Accepted: 03 June 2022; Published: 28 June 2022"、编辑与审稿人姓名（Edited by Eva-Maria Hanschmann；Reviewed by Carsten Culmsee 与 Pamela J. Urrutia）、基金、作者贡献、利益冲突与完整文献表。可以确认的时间线是：投稿到接受约七十天，接受到发表二十五天。文本内没有评审意见、没有作者回复、没有"Peer review report"附件；评审形式（单盲、双盲或开放）未标注。未见预印本声明，未见勘误、撤稿或版本更新记录；该刊是否另发过更正，本批判无法核实。审稿人姓名公开这一点，说明该刊采用了署名评审的体例，但不能据此推断评审的严格程度。

DeepSeek
