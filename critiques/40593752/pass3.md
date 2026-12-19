# 结肠炎中升高的 NO 经抑制 AhR-Cyp4f13-NF-κB 轴限制 ILC3 产生 GM-CSF（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-60969-x）

## 第三遍：写作、报告规范与可复现性

### 图注质量在本文里是最强的一环，但仍以星号为主

值得肯定的是，几乎每张图注都写明了检验名称、中心值与离散度（box plots 用中位数与四分位，bar graph 用 mean ± s.d.）、独立实验次数与显著性阈值，这比同类免疫学论文规范。缺口在细节：全篇没有给出一个精确 P 值，也没有效应量与置信区间；Fig. 7 的图注把 "box plots ... (C, C, G)" 里的 C 写了两次而漏掉另一个面板；同一条图注只列了 \*、\*\*，未说明 ns 如何标注，而正文多处出现 "ns" 的比较。这些是校订层面的小错，但读者若要复核 Fig. 7C 究竟有几个面板、哪几个比较不显著，就得回到原始数据。

### 动物实验的报告要素缺 ARRIVE 要求的几项

Methods 只有一句 "The experiments were randomized and blinded to allocation during experiments and outcome assessment"，没有说明随机化的实施层级（小鼠、笼架、还是孔）、盲法由谁执行、盲底何时揭开。样本量一节明确写 "No statistical method was used to predetermine sample size"，随后各图 n 从 3 到 8 不等且无规律（同一模型的 d3 用 8 只、d7 用 4 只），也未解释为何减少。品系、周龄、性别、饲养条件、安乐死流程写得较全，值得保留；缺的是健康监测、福利评分与人道终点，以及对"未排除任何小鼠"这一表述的支撑记录。ARRIVE 2.0 的关键项里，随机化、盲法、样本量依据三项都只到"声称"层面。

### 数据与代码的可及性是本文的亮点

Data availability 一段给出了 GSA 登录号 CRA015773（bulk RNA-seq、scRNA-seq 与 CUT&RUN），声明随文提供 Source data，并逐条列出所用的 11 个公共数据集（GSE165512、GSE208395、GSE116092、GSE116091、GSE126107 等），这在同类文章中属于做得较充分的一档。两处不足：CRA015773 是否包含 CUT&RUN 与 scRNA-seq 的原始 fastq 而不仅是处理后的矩阵，从正文无法确认；"This study did not generate any unique codes" 与 Methods 中大量自定义分析（Seurat 参数、ECDF 比较、轨迹分期）之间存在张力——参数写清了，脚本没有，逐图复算仍需重写代码。

### 术语与命名在人与鼠之间摇摆

小鼠基因写作 Cyp4f13、人基因写作 CYP4F3，这一点处理正确；但正文在 "ILC3" 与 "LTi" 之间反复切换，Fig. 3 讨论的是 LTi，Fig. 4 同时给 NKp46⁺ ILC3 与 LTi，Fig. 7 又统一写 human ILC3 而未说明门控是否区分两个亚群。标题用 "nitric oxide"，实测指标是 DAF-FM DA 的荧光强度与由其派生的 rNOb 比值，二者之间隔着探针的灵敏度与特异性；正文没有一处提醒读者这一层转换。"elevated nitric oxide during colitis" 严格说应是"结肠组织 NOS2 表达升高且 ILC3 内探针信号升高"。

### 伦理与利益冲突披露

人体部分给出北医三院医学伦理委员会批号 2023-734-01，并写明取得知情同意；供者基线放在 Table S1（补充材料），正文未复述年龄、性别、用药与病程，读者无法从主文判断 16 例对照与 22 例 UC 是否可比。动物部分只写 "approved by the Institutional Animal Care and Use Committee of Peking University Health Science Center"，无批号。作者贡献与利益冲突在文末分节列出，后者声明 "The authors declare no competing interests."；资助信息在本文本中未见对应小节，只能列为无法核实。

## 版本与同行评审状态

本文本取自 PMC 的全文 HTML，对应 *Nature Communications* 的在线版本（DOI: 10.1038/s41467-025-60969-x），含 Introduction、Results、Discussion、Methods、Data availability、Competing interests 与参考文献，未见补充材料的正文。评审历史、审稿轮次与审稿人身份不在文本内，无法核实；该刊是否公开评审文件、本文是否曾以预印本形式发布、发表后有无更正或撤稿，同样无法从文本判断。可确认的只有文本形态：这是一份完整的研究型全文，不是摘要或勘误页。

DeepSeek
