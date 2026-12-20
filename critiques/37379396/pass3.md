# 人外周血单个核细胞单细胞转录组衰老时钟揭示核糖体—炎症平衡作为单细胞衰老标志与超级长寿特征（Science advances，2023）
证据基础：全文（出版社网页全文；DOI: 10.1126/sciadv.abq7599）

## 第三遍：报告规范、可复现性、伦理与写作

## 版本与同行评审状态

所据文本是 Science Advances 2023 年正式发表的网页全文，含摘要、正文、Materials and Methods、Supplementary Materials 索引与参考文献，页面结构完整，文末保留"REFERENCES AND NOTES"这一该刊固定标题，属于定稿版式。该刊不公开审稿人身份，文本内也没有任何编辑或审稿人署名行，因此可以确认经过了同行评审，但无法从文本核实评审轮次、审稿意见与修改记录。文本未见预印本声明或"preprint"字样，是否曾以预印本形式发布、与发表版有何差异，无法核实。卷、期、页码在文本中缺失，仅有 DOI 与年份，是否为最终版本同样无法核实。

## 数据与代码的可获得性

文本给出的外部数据入口相对清楚：CYCT 为 HRA000150，WHCT 为 HRA000069，JOCT 取自原作者，SC 来自日本 hum0229，脐带血为 GSE157007，新冠为 GSE158055，SLE 为 GSE174188。缺的是自产的核心数据——17 例上海志愿者的原始测序数据登录号在全文任何位置都没有出现，只有一句"SC 数据下载自 humandbs"。这意味着本文最关键的 17 例无法被第三方重跑。分析代码方面，文本列出 Cell Ranger 3.0.0、SCANPY 1.7.1、harmony 默认参数、Louvain resolution 0.9、CellPhoneDB 1.1.0、WinMine、R 的 plsr 包，但没有代码仓库、环境锁定文件或随机种子。饱和分析写"重复 100 次"，种子未给；TOSICA 只写"REACTOME pathway masked"，掩码层数与训练轮数缺失。按当下单细胞论文的通行标准，这样的披露只能做到"方法可读"，达不到"结果可重建"。

## 质控门槛在正文与方法之间不一致

Results 第一节写"removing 25,111 cells due to poor quality (cells with >10% mitochondrial gene expression or <200 genes detected)"，Methods 的 scRNA-seq data processing 写的是"cells with <200 or >5000 genes detected were removed"与"cells with >15% mitochondrial gene counts were removed"。两套阈值（10% 与 15%）并存，去除的 25,111 枚细胞究竟按哪一套判定，无法核实。更关键的是全篇没有提到双细胞（doublet）去除：29 个亚型的注释、以及随后以"每个亚型的比例"为自变量的时钟，对 doublet 极为敏感，双细胞会被判成过渡态亚型并系统性抬高某些稀有亚型的比例。缺失这一环节，使 Figure 1B 的亚型图谱与 Figure 2A 的比例矩阵都留下一个未披露的技术性变量。

## 伦理与知情同意

Methods 的 Ethics approval 一节给出上海市东方医院伦理委员会批准号 2019.032，声明按赫尔辛基宣言执行并取得知情同意；采血地点写为"Shanghai East Hospital Health Peer Center"，所有志愿者在采血时经病史与生命体征评估为健康。这一部分的信息量尚可，但有三处未交代：志愿者是否被告知数据将上传至公共数据库（文本未提数据共享同意）；SC 与 GM 数据属二次使用，是否取得原研究授权或豁免，无法核实；CHX 实验所用的人外周血原代单核细胞来自新献血者还是同一批志愿者，是否另经批准，同样无法核实。

## 利益冲突与资助

文本在正文结束处直接进入 Supplementary Materials 与参考文献，没有 Conflicts of Interest、Funding、Author Contributions 三段。Science Advances 属要求这三项齐全的期刊，缺失更可能是网页抽取时截断，而不是原文没有。但在现有文本下，资助来源、作者分工、以及是否存在与衰老检测产品相关的商业利益，全部无法核实。考虑到本文的核心卖点是"可量化生物学年龄的时钟"，而这类模型具有明确的商业转化潜力，COI 声明的缺位在评估时应被记为一处空白而非无问题。

## 图表与正文的对应关系

Figure 1 的图注把五个队列的年龄范围、合并策略、TOSICA 迁移一次讲完，信息密度高但可读性差；UMAP 图（Figure 1B）标注了 29 个亚型却未给出版本化的注释表，读者无法对照 marker 基因复核。fig. S2 系列被正文反复引用支持"扩展训练集后精度提升"，但 fig. S2D 的饱和分析只有一条平均曲线，没有给出不同样本量下的置信带。Figure 4F 的两个贝叶斯网络并排呈现，节点名称与边权重的数值均未标出，只有方向箭头。表格方面，table S1 至 table S6 在正文中被引用十余次，正文没有一处说明各表对应的具体变量集合，读者需要反复跳转补充材料才能确认某个基因列表属于哪一步分析。

## 文字层面的问题

摘要末句"Inhibiting ribosomal activity or translation in monocytes validates such translation against inflammation balance revealed by our single-cell aging clock"语法不成立，"validates such translation against"无法解析，读者只能从后文猜测其意为"体外抑制翻译可复现时钟所揭示的核糖体—炎症关系"。讨论末句出现"fuel the philosophical assertation"，assertation 应为 assertion，且"哲学断言"这一措辞与实验论文的语域不符。Introduction 有"single-cell level single-cell aging clock"的重复。缩写在图注中不统一：同一图里既用 MC 又用 Monocyte，既用 TC 又用 T cell。这些属编辑层面的瑕疵，但出现在一篇结论跨度很大的论文里，会加重读者对细节把控的疑虑。

## 报告规范的覆盖情况

单细胞转录组研究目前有若干被广泛采纳的最低报告条目，包括每样本的细胞数、测序饱和度、doublet 比例、环境 RNA 处理、参考基因组版本与注释版本、聚类分辨率扫描。本文在参考基因组（GRCh38）、Cell Ranger 版本、每细胞读数（平均 110,364）、每样本细胞数（平均 8545）上写得清楚，缺的是测序饱和度、doublet 与环境 RNA 三项。聚类分辨率给出 0.9 这个单一值，未给扫描过程，也未说明亚型数目 29 是否对分辨率敏感。人体研究方面，样本来源、纳入评估、知情同意与伦理批准号都有，但没有报告志愿者的具体年龄构成（只说 28 至 77 岁与 6 男 11 女），也没有任何基线健康指标（血常规、炎症指标、用药史），而这恰恰是判断"健康老年人"是否真的健康所必需的。

## 复现所需但未提供的关键参数

按现有文本，一位独立研究者要重建 Figure 2C 的时钟，至少还缺：29 个亚型在 28 个样本中的比例矩阵原始值（正文只有图，无数表）、PLSR 三个成分的具体载荷、Loess 校正的拟合对象是预测年龄还是 AgeDiff、EN 模型中"重要性阈值 50"对应的权重尺度。要重建 Figure 4F 的贝叶斯网络，还缺 WinMine 的评分函数、搜索策略与最大父节点数。这些参数不是边角料，而是决定结论形态的核心设定。

DeepSeek
