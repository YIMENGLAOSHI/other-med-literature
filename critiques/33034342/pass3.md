# 墨西哥尤卡坦半岛白纹伊蚊本地种群的沃尔巴克氏体感染（*Journal of Insect Science*，2020）
证据基础：全文（*Journal of Insect Science*，2020；DOI: 10.1093/jisesa/ieaa096，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### Table 2 的列在抽取后彻底错位，脚注的分母又与摘要冲突

Table 2 抽出来的内容是一串连排数字："Tekik Free-flying adults from BG traps 3 1 9 3 1 6 33.3 33.3 13.3 Adults emerged from eggs 0 5 0 2 SPCH ..."。按表头的十个列（Study sites、Sample type、Sex 的 F/M/Total、Wolbachia infection 的 F/M/Total、以及三个感染率）根本无法把数字一一对位：Tekik 的"3 1 9 3 1 6"里，Total 究竟是 9 还是 6，阳性 Total 是 6 还是别的，读者无法判断。更实质的问题在脚注：脚注 d 写"Estimated from total of Wolbachia positive (female/male) mosquitoes and the total number of mosquitoes tested"，据此全表合计行的女/男感染率是 24.4% 与 15.6%；而摘要与正文用的却是 37.9%（11/29）与 43.7%（7/16）。24.4% 正是 11/45、15.6% 正是 7/45——同一个脚注描述的分母是 45 而不是 29 与 16。同一批数据在一篇短文里出现了两套分母，且没有任何一句解释为什么。这类差异会直接影响读者对"雄性感染率是否高于雌性"的判断：按 37.9/43.7 是雄性更高，按 24.4/15.6 则是雌性更高。

### Fig 3 的图注说五个样本占六条泳道

Fig 3 的图注写"PCR amplification of Wb DNA genome ... using two set of primers specific for Wb strain A (A) and B (B). A representative image showing a group of five positive samples (lanes 2–7)"。lanes 2–7 是六条泳道，与"five positive samples"不符；正文又给出不同的读法："All samples analyzed showed an amplification product ... (Fig. 3A, lanes 2–6)"与"four of these samples (Fig. 3B, lanes 2–5)"。同一张图在三处被描述成三种泳道范围，读者无法据此核对"5 只全部 A 型、4 只同时 B 型"这一核心结果。同一图注还写"An amplicon of 400 and 500 bp was considered positive for Wb infection with strain A and B, respectively"，而 Table 1 给 wAlbA 的产物是"~300–400"、正文写"lower than 400 bp"，三处对 A 型产物的说法各不相同。

### 引物表里有一处序列中间多出空格

Table 1 的 wAlbA 反向引物写作"AAAAATTAAACG CTACTCCA"，wAlbB 那一行的 691R 写作"AAAAATTAAACG CTACTCCA"（同样多一个空格），而方法正文里同一引物写作"691R (5′-AAAAATTAAACGCTACTCCA-3′)"。引物序列是复现实验的第一手材料，中间多一个空格既可能是排印错误，也可能被读者当成有意的分隔。同一张表里 328F 的产物长度写"~300–400"、183F 写"~500–600"，都是区间而不是单一数值，这在线粒体或 wsp 标记上虽常见，但应当说明区间来自哪几个参考株。

### 没有一条序列入库，却要主张菌株身份

`Data Availability` 在本文中不存在，正文只交代了凭证标本的去处："Voucher specimens are deposited at the Colección Entomológica Regional (CER)—Universidad Autónoma de Yucatán (UADY)"。这一点是加分项——昆虫学研究里愿意存凭证标本的比例并不高。但本文的核心结论是"本地白纹伊蚊同时携带 wAlbA 与 wAlbB"，而全文没有任何一条 16S 或 wsp 序列的 GenBank 登录号，也没有系统发生树。以片段长度作菌株判定的研究，若不入库序列，后续研究既无法核对，也无法把本文的产物用于比对。对一个自称提供"baseline information"的项目，这一步是必须的。

### 参考文献里有一条与主题完全无关的条目

`## References Cited` 的第四十条左右出现"High-sensitivity microsatellite instability assessment for the detection of mismatch repair defects in normal tissue of biallelic germline mismatch repair mutation carriers"。这条文献讨论的是人类错配修复缺陷与微卫星不稳定，与沃尔巴克氏体、蚊媒或墨西哥没有任何关系，也不像被正文引用过（正文所有引用都落在 Wolbachia 与伊蚊的范围内）。这属于文献列表的串入，通常是文献管理软件在合并库文件时带入的；它不会改变任何结论，但会让读者怀疑这张列表是否经过逐条核对。

### 结构上与规范上的其他缺口

全文把结果与讨论合并为一节 `Results and Discussion`，这在短报里可以接受，但代价是观察与推论被写在同一段里，读者难以分辨哪句是数据、哪句是解释。文中没有独立的资助声明段落，`Author Contributions` 与 `Conflict of Interest`（"The authors declare no conflicts of interest."）之外没有基金信息；对一项在墨西哥与美国的合作项目（作者单位包含 UADY 与 Michigan State University 的赠材），资金与材料来源的交代是有必要的。方法里"with some in-house modifications"描述 DNA 提取，却没有说明改了什么，这类表述使"按说明书操作"这一可复现承诺落空。

### 百分比的有效位数与实际精度不匹配

Table 2 把三个地点的感染率写成 13.3、17.8、8.9，正文写"Average Wb infection rate by locality was 13.3%"，摘要写"natural Wb infection rate of ~40% (18 of 45)"。若某地点只有个位数个体（表中间几行的 Total 列本身就读不出来），13.3% 只能来自 2/15 或 4/30 这类分母，报到小数点后一位是没有意义的伪精度；而全文最关键的 40% 反而用了"~"来模糊。同一篇里还并存 37.9%、43.7%、24.4%、15.6%、76.5%、17.8% 六种精度与口径，读者无法判断哪些是分母不同、哪些是四舍五入。报告规范上应统一为"阳性数/检测数（百分比，95% CI）"的形式，本节与 Table 2 都需要按这一格式重排。

### 方法细节上有一处写法使"按说明书操作"落空

`DNA Extraction and PCR Screening` 一节写"using a Blood and Tissue DNEasy Kit (Qiagen, Hilden, Germany) following the manufacturer's instructions with some in-house modifications"，随后只交代了 70% 乙醇消毒 2 小时、钢珠研磨与洗脱体积，没有说明"in-house modifications"具体改了什么（裂解时间？蛋白酶 K 浓度？洗脱缓冲液？）。同样，蚊虫饲养这一段反而写得相当细——"80 ± 5% humidity, 26 ± 1°C, and 12/12 light/dark cycle"、"6% larvae feeding solution (Food product for tilapia [Biofinguerlin]: yeast powder [Pronat Ultra], 9:1, respectively)"——这种细化程度说明作者有能力把方法写到可复现，DNA 提取那一段的含糊因此更像是疏漏而不是取舍。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录；所据文本为 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为出版方定稿还是接收稿。正文未交代期刊采用的同行评审类型，文本中也没有审稿意见、作者答复或编辑决定记录。文中未见预印本、勘误、更正或版本更新的声明，是否存在这些记录无法核实。可确认的是：`Author Contributions` 按分工逐项列出并点名了 UCBE-LCB 团队的成员，`Conflict of Interest` 声明无冲突，但资助信息与数据可得性声明在本次抽取文本中均未出现。

DeepSeek
