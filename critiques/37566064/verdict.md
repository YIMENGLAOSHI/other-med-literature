# circTmeff-1 在小鼠吗啡成瘾记忆形成中的作用（*Cells*，2023）
证据基础：全文（*Cells*，2023；12: 1985；DOI: 10.3390/cells12151985）

## 结论汇总

**三条核心问题**

1. **RNA-seq 差异分析的样本量（n=3/组）严重不足，且候选 circRNA 的筛选过程不透明（第一遍发现，最要害）**：circRNA 的总体表达量低于线性 mRNA，需要更大样本量才能稳定估计离散度。n=3 在 DESeq2 框架下会导致大量假阳性。正文只选了 circTmeff-1 展示，没有给出完整差异分析的筛选阈值、候选列表、以及为什么选 circTmeff-1 的理由——这种"从大量候选中挑一个显著结果展示"的做法是选择性报告。

2. **"调控成瘾记忆"的机制完全基于 GO/KEGG 富集推断，无任何功能验证（第一遍与第二遍共同发现，重要）**：circRNA-miRNA-mRNA 调控网络只是预测（用什么方法预测的？正文没说），MAPK 和 AMPK 通路的富集只是相关性。没有做 Western blot 验证 p-ERK/p-p38/pAMPK 变化，没有做 circTmeff-1 与 miRNA 的结合验证，没有做药理学阻断通路看能否逆转 knockdown 效应。"可能通过 MAPK 和 AMPK 通路"目前只是一个猜测。

3. **特异性验证缺失，无法区分"吗啡特异成瘾" vs "一般学习/记忆"（第二遍发现，重要）**：Methods 提到了 cocaine/methamphetamine/food CPP，但 Results 和 Figure 完全没有展示这些数据。如果 circTmeff-1 调控所有 CPP 类型，那它可能只是一般的记忆调控因子而非成瘾特异因子。作者在 NAc shell 中 knock-down 观察到效应，但 shell 中 circTmeff-1 本应低表达，AAV 脱靶或非特异效应的可能性没有被排除。

**可信度评级与判断**

评级：**低**。判断：**可作为探索性描述性研究引用（观察到 NAc 中 circTmeff-1 可能在吗啡 CPP 中变化），不可作为机制结论引用；如需引用，只能写作"本研究在小鼠 NAc 中观察到 circTmeff-1 在吗啡 CPP 条件性位置偏好实验中表达升高，在 NAc core 和 shell 中分别敲低 circTmeff-1 后吗啡 CPP 评分下降，但 RNA-seq 样本量不足（n=3/组）、circRNA 筛选过程不透明、GO/KEGG 富集推断的通路（MAPK/AMPK）无功能验证、其他 drug CPP 数据未展示"。**

理由：正向面——这是少数几篇研究 circRNA 与阿片类成瘾的论文之一，聚焦于 NAc core vs shell 的功能差异，这个切入点有特色，AAV 介导的区域特异性 knockdown 设计比系统性 siRNA 更精细，行为学测试选择了经典的 CPP 模型。负向面——RNA-seq 样本量严重不足且 circRNA 筛选过程不透明；机制推断完全基于富集分析无功能验证；特异性（吗啡特异 vs 一般成瘾 vs 一般记忆）缺失；AAV knockdown 效率未报告；关键引用参数（circRNA 识别软件、差异分析参数）依赖另一篇论文。更值得注意的是，本文在 2023 年 8 月出版后于 2024 年 12 月被修正过一次，当前 PDF 中看不到勘误内容，无法核实修正涉及哪些数据或结论。

归属仅到院系/医院级。本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**无法核实清单**

- RNA-seq 差异分析的完整参数（阈值、软件版本、过滤规则）与候选 circRNA 列表；
- circTmeff-1 在 NAc core vs shell 的精确表达量（qPCR 原始数据）；
- NAc shell 中 circTmeff-1 knockdown 有效应的机制解释（是真的有功能还是 AAV 脱靶）；
- circTmeff-1 敲低后 MAPK/AMPK 通路的 Western blot 数据；
- 其他 drug CPP（cocaine/methamphetamine）和食物 CPP 的结果；
- AAV knockdown 效率的 qPCR 验证；
- circTmeff-1 环状结构的 divergent primer 验证；
- 2024 年 12 月修正的具体内容（勘误点）；
- 动物伦理批准号；
- 完整的行为测试原始数据。

**最关键的三条修改建议**

1. **补充更大样本量的 RNA-seq 并透明展示筛选过程**：将 RNA-seq 的生物重复从 n=3 增加到 n≥6，用更严格的阈值（例如 |log2FC| ≥ 2 + FDR ≤ 0.01）筛选差异 circRNA，在正文中列出 Top 50 差异 circRNA 的完整列表和筛选流程，并解释为什么选择 circTmeff-1 做深入研究（是变化最大的？是 circBase 已注册的？还是有已知功能关联的？）。

2. **补做通路功能验证**：用 Western blot 检测 circTmeff-1 敲低后 NAc 组织中 p-ERK、p-p38、pAMPK 的变化；如果 circTmeff-1 调控 MAPK，用 U0126（ERK 抑制剂）或 SB203580（p38 抑制剂）预处理小鼠，看能否逆转 circTmeff-1 敲低对 CPP 评分的影响；同时做 miRNA sponge 机制的验证——用 RNA pull-down 或 RIP 找 circTmeff-1 结合的 miRNA。

3. **补做特异性验证并修正文章中缺失的 CPP 数据**：补做 cocaine、methamphetamine 和食物 CPP 实验，看 circTmeff-1 敲低的效应是否局限于吗啡还是广谱；补充 NAc core vs shell 中 circTmeff-1 knockdown 效率的 qPCR 验证，特别是如果 shell 中 circTmeff-1 本来就低，AAV 敲低为什么能产生效应需要解释。

DeepSeek
