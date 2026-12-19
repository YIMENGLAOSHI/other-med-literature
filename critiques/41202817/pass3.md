# 以移植人胃类器官模拟体内诱导胃源性产胰岛素细胞（*Stem Cell Reports*，2025）
证据基础：全文（*Stem Cell Reports*，2025；DOI: 10.1016/j.stemcr.2025.102708）

## 第三遍：写作、报告规范与可复现性

### 统计节过短，且与图注的分工脱节

"Statistical analysis" 一节只有五句：软件 Prism 6.0、qPCR 用未配对 t、GSIS 用配对单尾 t、血糖曲线每个时间点用 t 检验（与 Fig. 5B 图注的 two-way ANOVA 不一致）、显著性阈值 0.05。其余一切交给图注。问题在于图注本身采用的检验五花八门（two-way ANOVA with Dunnett、two-way repeated measures ANOVA、Student's t、paired t），却没有统一说明"何时用哪一种、为何"。Prism 6.0 是较旧版本，文中也未给样本量依据或效能估计。

### 图注、正文与讨论对同一实验给出三个时间轴

这是本篇最容易被读者发现的报告问题：Fig. 5A 说 Dox 2 周，结果段说 5 周，讨论说显著性窗口是 day 10–24。再加上"three doses of STZ (50 mg/kg)"与"three rounds of low-dose STZ over 5 days"两种描述，以及把血糖单位写成 "200–300 mg/kg"，实验的时间与剂量骨架在文本内部无法自洽。若这些是排版与笔误，应作更正；若是每次实验设计不同，则必须逐一说清是哪一批动物用了哪种方案。

### 伦理与合规：动物批号缺失，hESC 监督未提

动物部分只写 "All animal experiments are approved by the Harvard Institutional Animal Care and Use Committee and the Institutional Animal Care and Use Committee of Peking University"，没有批号。人胚胎干细胞研究另有专门的合规要求（胚胎干细胞研究监督委员会或等效机构的方案批准、供体知情同意与来源声明），文中未见任何相关表述，只写 HUES8/HUES9 购自 Harvard Stem Cell Institute。以 hESC 为基础并涉及人体移植前实验的研究，这一栏的缺失属于报告层面的硬伤。

### 材料与数据的可得性一半好一半弱

好的一半：bulk RNA-seq 与 scRNA-seq 提交至 GEO（GSE279772），并附 FigShare 链接（10.6084/m9.figshare.30290740.v2），这在类器官论文中算规范。弱的一半："All materials used in this study will be available upon request"——对质粒、打靶载体与工程化 hESC 系，按当前惯例应存 Addgene 或细胞库；"upon request" 在实践中常意味着不可得。致谢中的资助编号在文本里呈空缺状态（"financial support from the ."），可能是抽取丢失，但读者无法据此核对资助来源。

### 图与图的计量标准不统一

Fig. 2 的比例以流式细胞为分母（36% 的 Cherry⁺ECAD⁺ 细胞表达 C 肽），Fig. 4 的比例以切片计数为分母（"over 500 insulin+ cells from at least 10 sections"），两者都称"比例"却不可直接比较；前者是单次流式的结果还是多次的平均，图注未写。免疫组化的比例没有说明是否按小鼠平均，也没有给每组的切片数与视野数。读者若想把"36%"与"abundant GINS cells"对应起来，会缺少中间的量纲。

### 写作层面的取舍

优点：结构清晰（Summary、Introduction、Results、Discussion、STAR Methods 式编排），讨论写得坦率，主动列出单细胞系、无法微注射、血糖未稳定三条局限，并指明了后续方向（多供者 iPSC、mRNA 或 AAV 局部递送）。缺点：摘要与高亮过度压缩了限定条件；"in situ" 一词在标题、摘要与讨论中的所指不一致；关键数字（血糖 mg/dL 数值、GSIS 刺激倍数、移植物胰岛素含量）没有进入正文。

## 版本与同行评审状态

本文本来自 PMC 全文 HTML，对应 *Stem Cell Reports*（Cell Press）在线版本；DOI 为 10.1016/j.stemcr.2025.102708，元数据未给卷期与页码，年份只能依 DOI 编号推为 2025，具体出版日期无法核实。评审历史、审稿轮次与审稿人身份不在文本内；该刊是否公开评审文件无法核实。是否曾以预印本（如 bioRxiv）发布、是否附有更正或撤稿记录，同样无法核实。可确认的结构包括 Summary、Introduction、Results、Discussion、Methods、Statistical analysis、Resource availability、Acknowledgments、Author contributions 与 References 各节。

DeepSeek
