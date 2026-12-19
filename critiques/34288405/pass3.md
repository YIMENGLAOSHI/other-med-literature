# FUBP1 通过 DVL1 介导的 Wnt/β-catenin 激活促进结直肠癌干性与转移（*Molecular Oncology*，2021）
证据基础：全文（*Molecular Oncology*，2021；DOI: 10.1002/1878-0261.13064，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要与正文的数字对不上

摘要写 "FUBP1 was upregulated in 85% of KRAS‑mutant and 25% of wild‑type CRC patients"，正文 `## 3.7.` 给的是 "85.71%, 12/14" 与 "25.00%, 10/40"。四舍五入本身可以接受，问题在于分母：摘要只给百分比，不给 14 与 40，读者会以为这是两个大样本亚组；实际突变组只有 14 例，其中 12 例为高表达。同样，摘要说 "was examined by immunohistochemistry in a cohort of CRC tissues"，未说这一队列是 54 例、89 例还是 143 例，而正文三个数字并存（见第一遍）。摘要的另一处是 "Elevated FUBP1 positively correlated with CRC lymph node metastasis and clinical stage"，而该分析写在 Table S1 中，本批判所据文本不含该表内容。

### 同一缩写与同一指标的名称漂移

`## Abbreviations` 一节里 ChIP、CRC、CSCs、FUBP1 各自出现两次，解释文字重复一遍，属排版冗余。更实质的是指标名称的漂移：方法节叫染色指数（SI），图注与结果叫 H‑Score，两者是否等价从未说明；阈值在 ≥5 与 ≥6 之间摇摆（见第一遍）。变量命名不统一，加上分组阈值不一致，使得任何一位想复算生存曲线的读者都无法从文本中确定分组规则。Figure 4H 用 75 例芯片，Figure 5H 用 54 例标本，两处相关系数的样本来源不同，摘要却把它们统称为"CRC tissues"。

### 图注与正文的分工混乱

每张图在文本中先出现一段 "[图注]" 标记的行，随后又完整重复一遍同样的图注，这可能是抽取造成的冗余，不作为作者的写作问题。真正的写作问题是图注承担了本该在正文交代的统计信息：Figure 2 与 Figure 3 的图注以 "All P values were determined by two‑tailed Student's t‑test" 收尾，但同图内既有两组比较也有多组比较（如 Figure 3E 的球体数与直径），一组 t 检验无法覆盖；Figure 6 的图注则写 "P values were determined by one‑way ANOVA"，与前两张图不统一。Figure 4 的图注把 "n = 6, per group" 与 "All bars represented the mean ± SD of three independent experiments" 并列，动物数与体外重复数混在同一句里。

### 语言层面的问题已经影响语义

可以逐条核对的有：`## 1. Introduction` 第一句 "The incidence of tumor metastasis in CRC is increasing and often found before diagnose"（diagnose 应为 diagnosis，且"发生率被发现"搭配不当）；"Liver metastases occurs in approximately 50%"（主谓不一致）；"in CSC profiles have a high prognostic impact"（句子缺主语）；`## 3.7.` 末尾 "These results demonstrated that the FUBP1 level was post‑transcriptionally by Smurf2"（缺谓语，原意应是"受 Smurf2 转录后调控"）；`## 3.6.` 的 "indicating that Elevated FUBP1 significantly increased"（句中大写）。最需要修正的是 `## 3.6.` 那句 "a potential binding site (TTCCCCTGATTT) in the DVL1‑P3 fragments was the same as the c‑Myc‑binding site"：一句话同时断言"位点相同"与"FUBP1 结合该位点"，而 c‑Myc 是 FUBP1 的已知靶基因，位点相同意味着 FUBP1 可能通过同一基序调控两个基因，这一点在讨论中没有展开。

### 讨论的结构与"首次"表述

讨论按"表型—c‑Myc—DVL1 背景—机制总结—KRAS—Smurf2"这样的顺序推进，最后落到治疗策略，整体逻辑清楚。问题在证据强度的措辞：`## 4.` 中反复使用 "first identified"、"for the first time reported"，而作者自己在前文已经引用过 FUBP1 在神经母细胞瘤、造血干细胞、神经前体细胞中的功能研究（文献 [12]–[15]），"首次"只能限定在"结直肠癌"这一范围，正文却写成 "FUBP1 acts as a transcriptional factor for DVL1" 这样的普遍命题。此外，讨论用一整段解释 APC 突变与 β-catenin 核聚集的关系，这一段与本文数据没有直接连接，读起来像是为了铺垫 DVL1 的合理性而插入的背景，删去不影响论证，保留则稀释了重点。

### 可复现性与声明

可复现性方面做得较好的部分：抗体货号与来源逐条列出（FUBP1 ABE1330、CD133 #86781、DVL1 ab233003 等）；DVL1 启动子五个截短片段的碱基坐标完整（−2100 至 0，P1 至 P5 逐段给出）；sgRNA 序列（5′‑GCATTTTTCTTAAGCGTCGATGG‑3′）与 CRISPR 载体（PX459）给了；iTACQ 质谱由公司完成并注明软件版本（MaxQuant 1.4.1.2）；统计软件与检验方法有交代。不足项：引物在 Table S2、临床资料在 Table S1、限稀结果在 Table S3–S6，均不在正文；没有数据可得性声明，没有原始测序或质谱数据存放编号；`## Ethics approval` 只写遵循中山大学实验动物管理委员会的规范，无批号，人源样本部分在 `## 2.1.` 提到知情同意与伦理批准但同样无批号；`## Conflict of interest` 一句 "The authors declare no conflict of interest"；作者贡献按姓名首字母列出，未对应到具体图。

## 版本与同行评审状态

本文在元数据中没有 peer_reviewed 记录，无法确认同行评审的具体形式。所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，也无法由版式判断是出版方定稿还是接收稿。正文未交代期刊采用开放评审、单盲还是其他形式，也未提及预印本。全文未见勘误、更正或版本更新说明；是否存在后续更正，本批判无法核实。文内引用的编号在本批判所据文本中保留完整（如 [1]–[42]），这一点优于同批其他篇目，但仍无法据此判断参考文献是否经过编辑核验。

DeepSeek
