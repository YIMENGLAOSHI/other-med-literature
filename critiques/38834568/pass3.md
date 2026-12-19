# 鞘氨醇 d18:1 通过抑制巨噬细胞 HIF-2α 促进非酒精性脂肪性肝炎（*Nature Communications*，2024）
证据基础：全文（*Nature Communications*，2024；DOI: 10.1038/s41467-024-48954-2）

## 第三遍：写作、报告规范与可复现性

### 全文没有局限性小节

Discussion 从机制解释直接进入总结段 "In summary, our study found..."，既没有 limitations 段落，也没有在任何位置逐条说明模型、样本量与人群的边界。对这一级别的期刊，这是可以避免的缺失：至少应写出三点——CDAA 模型不具肥胖与胰岛素抵抗、人群为单中心 16 例且无验证队列、HIF-2α 通路在 Kupffer 细胞与单核来源巨噬细胞间的分工未分。作者在讨论其他文献时用的是肯定语气，对自己数据的边界却保持沉默，两者不对称。

### 遗传操作被写成"knockdown"

Hif2αΔLysm 是 Lyz2-cre 介导的缺失，属敲除；结果段却反复写 "knockdown of Hif2a exacerbates the disease symptoms"、"knockdown of macrophage Hif2a does not affect total lipid metabolism"。同一段里 "genetic disruption of macrophage-specific HIF-2α" 又用了正确表述。术语前后不一会让读者在判断"残余表达"时产生误读：敲除与敲低对"是否完全丧失功能"的含义完全不同，而本文恰好依赖"完全缺失"来论证必要性。

### 同一个药物在三个位置有三个身份

FG-4592 在结果段被称为 "the specific HIF-2α agonist FG-4592"，在摘要中称 "the HIF-2α stabilizer FG-4592"，在方法里只写化合物编号与剂量。它实际是脯氨酰羟化酶抑制剂，通过抑制 PHD 间接稳定 HIF-α。三种表述中 "agonist" 最不准确，因为该药并不直接激动 HIF-2α。术语漂移在药理学论文里不是小事：读者会据此推断药物选择性与机制归属。

### 图注里的检验与设计不匹配

Fig. 5 只有两组（Hif2α+/+ 与 LysMHif2αLSL/LSL，各加或不加 So(d18:1)，严格说是 2×2），图注却写 "A–D, F, K, L Statistical analysis was performed using one-way ANOVA"，同时把 G–J 与部分 mRNA 归给 Kruskal-Wallis。四格设计用单因素方差分析会丢掉交互项；而两组比较用方差分析并不错误但浪费了结构信息。Fig. 4 的图注同样只写方差分析，未提是否检验饮食×基因型交互。这些细节决定读者能否判断"过表达对抗 So(d18:1)"是交互显著，还是仅仅两组各自变化。

### 拼写与文字层面的疏漏

结果段与图注里 "Fibrosacn index" 应为 FibroScan；摘要第二句 "Non-alcoholic steatohepatitis has with few well-defined biomarkers..." 语法不通（疑为 "has few" 的排版错误）；"Dunn's time tests" 应为 Dunn's multiple comparisons test。人源部分的 NAS 评分由谁判读、是否盲法、两位病理医师是否一致（κ 值），全文未写；动物组织学评分同样没有盲法说明。对这些可由文字校正的问题不必上纲上线，但 NAS 与纤维化面积是主终点，评分者与盲法属于必须报告的信息。

### 数据与材料的开放程度是本文的强项

RNA-seq 存于 GEO（GSE262135），单细胞数据引用 GSE166504，作者声明 "Source data are provided with this paper"，并按 Nature Portfolio 要求附了 Reporting summary。这比多数同类论文规范。仍需补充的是：人源靶向脂质组的原始峰面积只在 Supplementary Table 1，未给内标回收与方法学验证（线性范围、检出限、批间精密度）；代谢组筛选阶段的统计阈值（VIP  cutoff、FDR）在正文未交代。缺少这些，Fig. 1D 的"So(d18:1) 是变化最显著的活性脂质"这一选择步骤无法复算。

### 伦理与利益冲突

伦理信息齐全：人源样本经北京大学人民医院伦理委员会批准（2021PHB124-001），志愿者签署书面知情同意；动物实验经北京大学医学部批准（LA2020481），动物使用许可证 SYXK（Beijing）2011-0039。利益冲突声明值得单独一提：三位作者为蒙牛营养研究院雇员，研究亦部分由该院资助，作者已如实披露，这在规范上无可指摘；但该资助方向与"NASH 脂质标志物"之间的潜在关联，讨论中未作任何说明，读者在评估"So(d18:1) 可作为进展指标"这一主张时宜把这一背景纳入考虑。

### 随机化与盲法的报告

Methods 只写 "Mice were randomly divided into different groups"，没有随机化方法、笼位分配或分配隐藏。组织学切片的选择（"3 images per mouse"）是随机视野还是代表性视野、判读者是否知道分组，均未交代。对以组织学评分为主终点的研究，这两条的报告价值高于任何补充图。

## 版本与同行评审状态

本文本来自 PMC 全文 HTML，对应 *Nature Communications*（Springer Nature）在线版本；DOI 为 10.1038/s41467-024-48954-2，元数据未给卷期与页码，年份据 DOI 编号推为 2024，具体出版日期无法核实。评审历史、审稿轮次与审稿人身份不在文本内；该刊虽在部分论文上公开 peer review file，本文本未见对应文件，是否公开无法核实。是否曾以预印本发布、是否附有更正或撤稿记录，同样无法核实。可确认的是文本含 Article 结构、Reporting summary 指引、Data availability、Competing interests 与 References 各节。

DeepSeek
