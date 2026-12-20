# 靶向烯醇化酶 1 经 YWHAZ/Parkin 轴逆转多发性骨髓瘤硼替佐米耐药（Journal of Biomedical Science，2025）
证据基础：全文（Journal of Biomedical Science，2025；DOI: 10.1186/s12929-024-01101-x）

## 该用哪套报告清单

本文是"细胞系＋异种移植＋少量患者标本"的转化型基础研究，最贴合的清单组合是 ARRIVE（动物部分）加上细胞系鉴定与质控的最低要求；它涉及患者生存数据，但未建立预测模型，因此不适用 TRIPOD。逐项对照 ARRIVE 的十项关键条目，可见的缺口是：样本量依据（n=5 的理由未写）、随机化（分组方式未写）、盲法（测瘤与病理判读是否盲未写）、排除与纳入（中途死亡或瘤体未成形的个体如何处理未写）、人道终点（最大瘤径未写）。这五项恰恰是异种移植实验中最容易被审稿人追问、也最影响可重复性的部分。细胞一侧，NCI-H929、RPMI-8226、HEK293T 只写购自 ATCC，未给 STR 比对、支原体检测与传代上限；8226R5 与 H929R 是"previous articles described"，未给耐药诱导方案（起始浓度、递增梯度、诱导周期）。

## 图像的自我引用错误

Fig. 7 的图注在 E、F、G 三处分组说明里都写了"The grouping is consistent with the icon of Fig. 5E"这句交叉指引。按位置判断，体内四组（溶剂、ENO1i、BTZ、联合）的图示就在 Fig. 7E–G 自身，指向 Fig. 5E（线粒体自噬相关蛋白的 western blot）显然是复制旧图注时未改。这类错误不改变数据，但会让读者在核对组别与泳道时走错图，属于必须修正的编辑缺陷。同一段里还出现"ENOi"与"ENO1i"两种缩写混用（Fig. 4H 说明文字），"P < 0.05, **P < 0.01 and ***P < 0.001 versus the control group"把三档星号挤在一句，符号层级不清。

## 统计报告的颗粒度

方法段只到"unpaired Student's t test"与"analysis of variance"两句，没有说明方差分析后的两两比较方法（Tukey、Dunnett 还是 Bonferroni），也没有说明方差不齐时是否改用 Welch。图中星号密集，单一图内可多达十余次比较，全篇跨图上百次比较，却没有一处提到多重性控制。效应量（均值差、比值）与置信区间均未报告，只有 P 值与误差棒。对一份以"蛋白条带灰度比值"为主要读数的工作，灰度定量方法（ImageJ？几次曝光？是否在饱和区内？）也未交代，而这直接决定"下降 30%"与"下降 60%"的可信度。

## 数据的存放位置

Availability of data and materials 一句写"The dataset(s) supporting the findings of this study are included within the article"。这句话在 2025 年的标准下几乎等于未提供：本文的核心机制证据之一是 co-IP 质谱（195 个特异互作蛋白），这类数据应提交 ProteomeXchange/PRIDE 并给登录号；本文用到的 GSE4581、GSE9782、GSE24080 是公共数据，可不必再存，但需给出所用样本子集、归一化方法与分析脚本。乙酰化位点的质谱鉴定图（Fig. 7D）只有示意图，没有肽段序列、修饰位点定位分数与谱图，读者无法判断六个位点的可信度排序。相比之下，引物与 shRNA 序列放在补充表（Table S1、S2），抗体来源逐条列出，这两处做得较规范。

## 伦理与合规的具体形态

人体样本来自上海市东方医院血液科，伦理批号 2024YS-234，书面知情同意已取得，这部分是清楚的。动物一侧写"This study was approved by the Institutional Review Board of the Shanghai East Hospital (animal use permission No. TJBB00223101)"——把动物使用许可挂在"伦理审查委员会（IRB）"名下，属于机构名称混用；动物实验通常由实验动物管理与使用委员会（IACUC）审批，两者职能不同。另有两点：裸鼠只写"Nude mice (BALB/c)"，未写周龄、性别、体重范围与供应商；饲养密度写"housed in each cage"但未给每笼只数。这些细节在 ARRIVE 中都有对应条目。

## 基金与利益冲突

基金列出六项国家自然科学基金（82200228、82170200、82350101、82170201、82170190、82270216），无企业资助，利益冲突声明为无。这一点与内容一致：AP-III-a4、BTZ、Tubastatin A、TSA、NAM、MG132、CHX、CCCP、CsA、Mdivi-1 均购自商业供应商，无药企提供化合物或参与设计的迹象。作者贡献段把设计与实验归于四人（JS、XG、HC、XJ），动物实验由七人完成，数据分析三人，修订六人，切分较细但责任边界清楚。值得记录的是共同第一作者为三人（Xuejie Gao、Qilin Feng、Qikai Zhang），与正文署名段一致。

## 写作层面的问题

Introduction 与 Discussion 都存在同一论点的重复铺陈：线粒体自噬与凋亡"相互关联"这一前提在引言说一次、讨论再说一次；14-3-3 家族的功能介绍在两处几乎同义。Discussion 中有一句"HDAC6 is a key number of class IIa histone deacetylases"，"a key number of"属明显笔误（应为 member）。术语上，"mitophagy"与"autophagy"在描述同一组实验时交替出现（Fig. 5 的标题写 mitophagy，图注写 autophagy-associated proteins），读者需要自行判断哪一层被测量。方法段还有一处模板痕迹：Cytotoxicity assay 段末"All assays were performed in triplicate"紧接在细胞周期实验之后，但从结果看，部分实验（如体内）显然不是三次重复，说明该句是被套用的通用尾句。

## 版本与同行评审状态

本文为 Journal of Biomedical Science 2025 年正式发表版，DOI 10.1186/s12929-024-01101-x；DOI 串中的年份为 2024，卷期标注为 2025，属在线先发与印刷卷期的时间差，引用时应以 DOI 为准。可以确认的是：这是定稿版，附 Supplementary Information（含补充方法与 Table S1、S2），无预印本标识。无法确认的是：BMC 系期刊通常公开同行评审历史（peer review history），但本文正文与补充材料中未见审稿报告链接或审稿人致谢，因此"是否公开评审记录"只能答为无法核实；审稿轮次、修回要点、是否有统计审稿人参与，均不可见。

## 可复现性的最低门槛

若他人要重做这篇的核心结论，至少需要五样东西：耐药株的诱导与维持方案（含 IC50 与耐药倍数）、ENO1 敲低的第二条 shRNA 表型、K138 位点的双向突变体（K→R 与 K→Q）、CHX 半衰期的拟合值与重复次数、以及体内四组的原始瘤体积序列。这五样在正文中或缺失或只有定性描述。反过来，本文在方法透明度上做得好的地方也应记下：试剂货号、抗体来源、转染试剂批号、流式软件版本（FlowJo）、qPCR 仪器型号（7900HT）与热循环参数均给出，读者在"用什么做的"这一层几乎没有障碍，障碍集中在"做了几次、差多少、能不能重算"。

DeepSeek
