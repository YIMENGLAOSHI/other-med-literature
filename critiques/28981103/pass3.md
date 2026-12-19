# 新型吖啶衍生物 LS-1-10 抑制自噬降解并诱导结肠癌细胞凋亡（*Cell Death & Disease*，2017）
证据基础：全文（*Cell Death & Disease*，2017；DOI: 10.1038/cddis.2017.498）

## 第三遍：写作、报告规范与可复现性

### 比较符号在文本层被替换成了字母与数字

所据文本里，显著性一律写成 "Student's t-test, **Po0.01"，效力比较写成 "significantly more potent at reducing cell viability than CQ (450%)"，二聚体的活性写成 "the IC50 of dimeric LS-1-10 is o10 nM"。按上下文，这三处分别是 P<0.01、>50% 与 <10 nM，即小样与大样符号在 PDF 转文本时被替换成了字母 o 与数字 4。这属于抽取失真而非作者笔误，但它提醒读者：凡本文的阈值型数字（<、>、≤）都不能直接引用，必须以原版 PDF 核对。批判者若据此指责作者写错符号，反而是误判。把这一层失真写清楚有方法论意义：基于文本层的批判必须区分"作者写错了"与"抽取丢掉了"，否则会把排版问题误记为学术问题，本文所有星号阈值都属于后者。

### 给药间隔在两处给了两个说法

Results 写 "treated with PBS, LS-1-10 40 mg/kg LS-1-10 80 mg/kg or CQ 80 mg/kg by intraperitoneal injection every 5 per 7 (5/7) days for 3 weeks"，Fig. 7a 图注写 "every 5 per7 (5/7) days"，而 Methods 的 Tumorigenesis 一节写 "via intraperitoneal injection every 5–7 days"。"每 7 天给 5 天"是间歇给药方案，"每 5 至 7 天一次"是宽松的间隔给药，两者在累积剂量上可以相差近一倍。同一实验的给药节律出现两种写法，读者无法复算总剂量，也无法与文献中的 CQ 方案对照。值得注意的是，Results 与图注都用 "5 per 7" 这一具体表述，说明作者心里有一个明确的间歇方案，Methods 的 "5–7 days" 更像事后回写而非原始记录；两处冲突时读者通常应采信更具体的一处，但这需要作者出面澄清，因为累积剂量直接决定 CQ 对照组与给药组是否可比。这类冲突在方法学上只有一种处理方式：以原始记录为准，并在文中给出总累积剂量的数字。

### 细胞身份的可追溯性只到厂商

Methods 写 "DLD1 and LoVo cell lines were purchased from the American Type Culture Collection"，没有货号、传代代数、STR 鉴定与支原体检测；随后又出现 "HCT116(+/+) and HCT116(-/-) cell lines"，只有名称，没有来源、没有构建方式、没有验证。全文的机制结论（p53 非依赖、ATG3 缺失后的敏感性）都建立在这两株 HCT116 上，而它们的身份与背景在文中无从查证。对以细胞系承载全部体外结论的论文，这是可复现性的第一环。文中也没有说明这些细胞是否经过支原体检测，而支原体污染会改变细胞对 DNA 损伤药物的敏感性，也会让 LC3 与 p62 的基线漂移；ATCC 来源只保证出厂状态，不保证实验当时的身份。同一问题也适用于实验所用的小鼠品系与周龄记录，只是本文在这一项上写得比细胞更清楚。

### 统计报告只给星号，n 的含义未定义

Statistical analysis 写 "Three independent experiments were performed prior to statistical analysis. The data represent the means ± S.D."，但图注中的 "n = 3" 究竟指三次独立实验还是三次技术重复，全文没有一处说明；Fig. 1c、2c、2e、3b、3d、4a–c、5b、5h、6d、7c 一律只给星号，没有精确 P 值、没有置信区间、没有自由度。误差棒统一为 S.D.，而细胞实验里的 S.D. 若来自同一次实验的三个复孔，会显著小于生物学变异。这类报告方式让读者无法判断哪些差异在重复实验中稳定。更实际的问题是，多张图把若干剂量与若干时间点画在同一坐标系里，星号却没有标注比较对象，读者只能假设每个星号都对应"与对照比"，这与图注声明的检验方式未必一致。

### 图注中的计数规则带有人为阈值

Fig. 1c 与 2c 写 "Only cells with more than five puncta were counted"，把"自噬阳性"定义为一个未经论证的阈值；Fig. 3b 写 "More than 30 cells were counted" 计算 Pearson 相关系数，却未说明每组的细胞总数与视野数；Fig. 5b 的凋亡定量来自 AnnexinV/PI，门限如何设定、由谁设定没有交代。阈值型定义本身不是错误，问题在于本文没有给出敏感性分析：若阈值改为三个或十个斑点，分组结论是否改变，读者无法知道。AnnexinV/PI 的双参数门限尤其关键：早期与晚期凋亡的分界会直接改变"凋亡率"的数值，本文只给百分比而不给门限图，若门限由不同人设定，Fig. 5h 与 Fig. 6d 之间就不可直接比较。计数规则看似细节，实际上决定了实验能否被另一个实验室按同样标准重复。

### 没有任何数据可得性声明，却引用了未发表数据

全文没有 Data availability 一节，没有补充数据的存放编号，也没有说明原始图像是否随文提供；Cell Death & Disease 在 2017 年已要求作者声明数据可得性。讨论中还出现 "Preliminary data showed that the IC50 of dimeric LS-1-10 is o10 nM (unpublished data)"，用未发表数据支撑一个前瞻性判断，而该数据既不可查也不可评。已发表部分与未发表部分混在同一段论证里，读者无法分辨哪一句有数据支撑。该刊同期论文多数另附补充材料文件，本文只在文末给出一行网址，说明补充材料至少没有被完整纳入所据文本，这也解释了为何大量关键验证只能以 S2D、S3D 这样的编号出现。

### 专利披露做得比多数论文清楚，但也影响"新型"的表述

Acknowledgements 明确写 "XM and SL are inventors on a patent (CN201410065618.6), and patent applications (WO 2015/127878 A1, US-2017-0015664-A1, EP3098222 (A1), 2016-554241 (JP), 2015222590 (Au)) held by Peking University that covers the preparation and use of acridine derivatives"，Conflict of Interest 一节则写 "The authors declare no conflict of interest"。两处并存虽不矛盾（前者是致谢中的事实陈述，后者是利益冲突声明），但把化合物专利放在致谢而非利益冲突栏，容易让读者忽略作者与该分子的商业关联。这一关联不影响数据，但影响"novel"一词的解读：该分子来自作者自己的化合物库。从规范角度看，更合适的做法是在 Competing interests 中直接写明作者为相关专利发明人，并在正文首次提到该化合物时注明专利来源，而不是把信息分散在致谢与脚注里；这不削弱数据，但能让读者对"新分子"的来源有准确预期。

### 无法核实（需补充材料）

符号被替换的三处数字在原版 PDF 中的确切写法；给药间隔究竟是 5/7 方案还是 5–7 天一次；DLD1、LoVo 的货号与鉴定记录；HCT116(+/+) 与 (-/-) 的来源与构建；各图 n 的定义（独立实验或技术重复）；AnnexinV/PI 的门限设定；补充材料的实际内容与数据存放位置——以上均无法从所据文本核实。

## 版本与同行评审状态

元数据没有 peer_reviewed 字段，本批判不把"已通过同行评审"当作事实。所据文本是出版方 PDF 的纯文本抽取，页眉含 "Cell Death and Disease (2017) 8, e3086; doi:10.1038/cddis.2017.498" 与 "published online 5 October 2017"，正文前有 "Received 23.4.17; revised 15.7.17; accepted 31.7.17; Edited by Y Shi"，说明经历了收稿、修回、接收三个环节并有一位处理编辑，但文本内没有任何评审人姓名、评审报告或"peer review information"字样，该刊当时也不公开评审报告，因此评审人数与深度无法确认。文章为开放获取，版权页写 "© The Author(s) 2017"，未提及预印本、勘误或更正；Supplementary Information 仅以一行网址指向期刊站点，实体未随文本提供。第一作者标注 "Wan Fu1,4, Xue Li1,4" 为共同第一作者，通讯作者为 Ying Zhao、Xiangbao Meng 与 Wei-Guo Zhu 三人。

DeepSeek
