# SPAmix：混合人群大规模遗传关联研究的可扩展分析框架（Genome Biology，2025）
证据基础：全文（Genome Biology，2025；DOI: 10.1186/s13059-025-03827-9）

## 章节安排与论证承载

Background→Results→Discussion→Conclusions→Methods 是 Genome Biology 研究论文的标准骨架，正文约 1.1 万词，另配 Additional file 1（图 S1–S61）。问题在承载方式：HWE 假设的讨论、效应量估计方案、与 REGENIE 生存性状版本的对比，三处关键论证都被放进 Supplementary notes，主文只留结论句。读者手上只有主文时，无法判断这些结论的推导是否成立。

## 图表与文字之间的错位

Fig. 3 图注列 "SPAmix and SPACoxALL"，正文该段比较的是 SPAmix 与 SPACoxWB；Fig. 3 与 Fig. 4 图注给出的白人子集人数分别是 281,299 与 282,590，正文是 308,328。图注还重复出现 "A total of 338,044 unrelated individuals" 与正文 369,314 并存，二者的关系（338,044 是四个性状的子集）没有在图注里交代。读者仅靠图无法重建分析样本。

## 统计报告的完整度

正文给 p 值与阈值，但不给效应量与置信区间——这一点作者已在 limitation 中自陈（"cannot estimate genetic effect size via fitting an alternative model"），属于坦诚的边界声明。不足的是运行层面：Methods 未标注 R、GRAB、SPAmix 自身及对照软件（SPACox、trajGWAS、SAIGE）的版本号，也未给随机种子；补充图 S61 声称计算时间线性可外推，但主文没有斜率、截距与拟合指标。

## 代码与数据的可得性

这一层做得比多数同类论文好：GitHub（YuzhuoMa97/SPAmix）、Zenodo 归档（10.5281/zenodo.17139129）、GPL v3 许可，作者贡献里还写明有人专门制作 Docker 镜像以保证部署可复现；UKB 汇总统计也承诺存于 Zenodo。矛盾在于 Data availability 首句 "All data generated or analyzed during this study are included in this published article"：UK Biobank 与 All of Us 的个体级基因型与表型受数据使用协议约束，不可能随文发表。这句话应改写为"受控访问 + 汇总统计公开"。

## 伦理与利益声明

Declarations 一节把 "Ethics approval and consent to participate" 写作 "Not applicable"。两个队列都属于需审批的研究资源，UKB 有独立的伦理批件与研究申请号，All of Us 有其数据使用与隐私保护框架。方法论文里"不适用"不是可接受的答复，应写明批件编号或申请号，否则第三方无法判断数据获取是否合规。

## 版本与同行评审状态

本文本取自 PMC 的期刊全文 HTML，对应 Genome Biology 第 26 卷第 1 期（2025 年）的发表版本，文首无"预印本"标记，参考文献中亦作者自引了 GitHub 与 Zenodo 的 2025 年条目。评审轮次、审稿人身份、编辑决定信无法从文本核实；该刊是否公开评审文件、本文是否有更正（correction）或撤稿记录，同样无法核实。Supplementary Information 只有一句"online version contains supplementary material"，未列文件清单与版本日期。

## 领域报告惯例

工具类论文没有 CONSORT/STROBE 可套，可比照的是同类方法学论文的基准报告惯例：软件版本、参数默认值、硬件、随机种子、失败案例、对照工具的确切调用方式。本文在硬件（Intel Xeon Gold 6342、内存 < 4 GB）与运行时间上达标，在版本、种子、参数表上不足；"SPA 与正态近似的切换阈值"这一决定性参数全文未给数值。

DeepSeek
