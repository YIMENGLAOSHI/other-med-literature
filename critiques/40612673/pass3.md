# NASP 经 USP15 依赖途径稳定 YAP 促进三阴性乳腺癌进展与转移（International Journal of Biological Sciences，2025）
证据基础：全文（fulltext；DOI: 10.7150/ijbs.99438）

## 版本与同行评审状态

所见文本为 International Journal of Biological Sciences 的排版稿，无预印本、无审稿记录、无修回日期，也没有研究方案注册。文章所依赖的公共工具（GEPIA2、KM plotter、Human Protein Atlas、BioGRID）都是会随版本与数据更新而改变的在线资源，正文没有记录查询参数与访问日期，这在 2025 年的报告规范下属于明显缺项：同样的图，换一个月重跑未必得到同样结果。对一篇把"数据库分析"作为起点证据的文章，缺少时间戳意味着读者无法判断图 1A 的分型差异是稳定现象还是某一版本的快照。

## 图注与统计报告

七张主图的图注采用"一段式"写法，把 A 到 V 的所有面板压在同一段里，星号统一标注"*P<0.05, **P<0.01, ***P<0.001, ****P<0.0001, ns: no significance"，却不注明每个面板用的检验方法。Fig. 2 有 22 个面板，读者无法知道哪一组用了 t 检验、哪一组用了方差分析。KM 曲线（Fig. 1F）没有风险比、置信区间与分组人数。Table 1 的四个 P 值没有标注检验方法，也未说明是否做连续性校正——80 例、2×2 表，分期与转移两行的期望频数会小于 5。方法部分声明"所有实验至少独立重复三次"，图注却不标 n。另有一处图注与正文对不上：Fig. 6F 的说明写成"in YAP-inhibited TNBC cells"，而该图讨论的是 USP15 敲低对 NASP 效应的影响，措辞沿用了上一张图的模板。

## 数据、代码与材料

所提供的全文在正文与缩写表之后直接进入参考文献，没有 Data availability、Code availability、Acknowledgements、Author contributions、Competing interests 或 Funding 小节。本文没有自产高通量数据，因此不存在测序存放问题，但仍有材料层面的缺口：siRNA 序列与引物表（Table S1、S2）放在补充材料，主文未附；稳定敲低只有一条 shRNA 序列；抗体清单较完整，含货号与稀释比（NASP 11323-1-AP、USP15 14354-1-AP、YAP1 A21216、CTGF A11456、泛素 sc-8017 等），这是可复现性的加分项。整体判断：材料层尚可，数据层空白，声明层全缺。

## 伦理与知情同意

人体部分只写"approved by the Ethics Committee of Shanghai Tenth People's Hospital"，没有批件号、没有批准日期、没有知情同意表述，也没有说明 80 例样本的留存年限与二次使用授权。动物部分完全没有伦理声明：没有 IACUC 批件、没有麻醉与安乐死方法、没有肿瘤负荷上限与提前终止标准，只写不同组在不同周数处死。对涉及活体肿瘤接种与转移模型的论文，这是实质性缺失，无法用"期刊格式未要求"解释，因为同期刊其他论文常列此项。

## 利益冲突与资助

两项声明均未出现。本文涉及 YAP 与 USP15 两个热门靶点，结论又指向"治疗靶点"，资助来源与任何企业关系都应披露。由于连致谢都没有，也无法判断是否有公司提供试剂或细胞系。在批判性阅读中，这类缺失只能记为"无法核实"，不能推断为"无利益冲突"；同样，也不能因为缺失就认定存在冲突。

## 文字与时态

语言问题较密集。全文用过去时描述普遍事实（"Triple-negative breast cancer was a subtype of breast cancer…""NASP acted as an oncogene"），时态与结论的普适性不匹配。拼写与搭配错误包括"pretend proteins from degradation"（应为 prevent）、"On the contrast"（应为 On the contrary）、"the covalently links between target protein and the ubiquitin protein"。"was chosen by 1μg/mL puromycin"应为 selected。方法部分大量使用"as previously described"，涉及 MTT、克隆形成、划痕、Transwell、RNA 提取、Western blot、co-IP、IF 八项实验，等于把细胞数、血清浓度、膜孔径、抗体浓度、裂解缓冲液配方全部外置到他人文献，跨文献复现难度大。图注里"USP15-CA"与正文"C269A"未统一，读者需自行对应。

## 补充材料与主文的引用链

主文对补充材料的引用方式是"Figure S1""Table S1"，但没有任何一处说明补充图的数量、编号规则与内容清单。读者若要知道 sh-NASP 的敲低效率（Figure S4）、siRNA 序列（Table S1）、引物（Table S2），必须逐个打开文件比对。更实际的问题是，正文的关键论断有时只挂在补充图上：例如"NASP 在 SKBR3 与 MCF-7 中未见显著升高"（Figure S1）是"亚型特异性"的两根支柱之一，而这句话在正文只有一行，图注级别的信息（细胞批次、重复次数、定量方法）全部缺失。对审稿人而言这是可接受的编排，对读者而言则意味着文章的可信度分布不均匀：主图讲结论，补充图承担举证。

## 图与表的信息密度

Fig. 2 一张图塞进 22 个面板（qPCR、Western blot、MTT、克隆形成、Transwell、划痕及其统计），Fig. 1 塞进 11 个面板（数据库、qPCR、KM、Western blot、IHC、细胞系）。这种密度在 IJBS 的版面里常见，代价是每个面板都很小，误差棒与星号在印刷版上难以分辨，读者往往只能看趋势而不能读数。Table 1 的信息量则相反：四个变量、两列人数、一列 P 值，没有 OR 与置信区间，也没有把转移部位（肺、骨、肝）拆开。一篇文章里，图的密度过高与表的密度过低同时出现，通常说明作者把"能放图里的都放图里"，而没有为读者留出可核查的数值层。

## 期刊格式与本文的匹配

IJBS 的常规格式要求文末列 Abbreviations、Supplementary Material、Acknowledgements、Author Contributions、Data Availability 与 Competing Interests。本文提供了缩写表与补充材料条目，其余四项缺席。缩写表本身也有可议之处：它收录了 HR、HER-2、PCR、SD 这类通用缩写，却没有收录 TBD、RRM、D3 等本文最关键的结构域名称，读者读到 Fig. 5L–5O 时需要在正文里另找解释。这类细节单独看微不足道，合起来却构成一个信号：稿件的准备程度与结论的野心不成比例。对读者的实用建议是，把这篇文章当作"分子机制的初步报告"来用，而不是当作"NASP 是 TNBC 靶点"的证据来源。

## 摘要与图注的互补关系

摘要写"NASP was highly expressed in TNBC and related to poor prognosis of TNBC patients"，正文对应的两张图分别是数据库分型（Fig. 1A）与自队列 PFS（Fig. 1F），前者不分预后、后者不分表达来源，两者被摘要合并成一句。图注一侧，Fig. 1 的十一个面板把 qPCR（N=80）、Western blot、IHC、细胞系表达与 KM 曲线放在同一图号下，读者在引用"Fig. 1"时无法区分证据类型；Fig. 7 的七个面板同样混合了皮下瘤、肺转移、肝转移与模式图。这种"一图多证"的编排方便叙事，却让读者难以按证据层级取用。

DeepSeek
