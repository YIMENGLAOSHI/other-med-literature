# 氢键辅助的间位氮掺杂石墨炔用于单细胞 NADH 实时电催化追踪（*Chemical Science*，2025）
证据基础：全文（*Chemical Science*，2025；DOI: 10.1039/d5sc08242k）

## 第三遍：写作、报告规范与可复现性

### 电化学传感器领域的最低报告集缺了几项

按该领域的通行惯例，一支新电极至少应报告：检测限及其计算方法（3σ/S 或 IUPAC 定义）、线性范围与线性方程（含斜率的标准误）、灵敏度定义（绝对或归一化）、响应时间、选择性系数（最好用分别溶液法算 kij）、重复性（同一电极 n 次）与重现性（n 支电极）、长期稳定性与储存条件。本文给了线性方程与 R²，其余六项全部缺失，尤其缺检测限与电极间重现性——而这两项直接决定单细胞测量里"细胞之间的差别"是否可以归给生物学。

### 关键实验参数散落在正文中且不完整

单细胞实验中四种药物的浓度、预处理时间、MPP⁺ 的作用时长都没有给出，只有"3 mM MPP⁺"这一个数字；H₂S 的化学形式（NaHS、Na₂S 或饱和溶液）与给予方式完全缺失。纳米电极的制备只写"a constant potential of +1.5 V was applied to electrodeposit 3NGYO onto CFNE, yielding nanotips of ∼400 nm in diameter and ∼30 µm in length"，电沉积时间、悬浮液浓度、碳纤维的预处理（抛光、超声、电化学活化）都没有。参比电极与对电极的型号、电解池温度、溶液除氧方式（NADH 与溶解氧共存会引入背景氧化电流）也未交代，这些都会影响电流的绝对值。

### 图注与正文有几处硬性错位

Figure 7 的图注把子图按"(j) … (m) corresponding statistical analysis"的方式跳字母配对，中间夹着 (k)、(l)，读者要来回对照才知道哪条统计对应哪张图；同一条图注写"Statistical analyses for panels (m)–(o) were conducted using one-way"，句子在"one-way"处断掉，缺"ANOVA"与事后检验方法。Figure 2e 把不同单位的灵敏度并列比较（见第二遍）。正文对线性范围的表述在摘要（0–20 µM）、结果（0–700 µM，对应玻碳电极）、结论（0–700 µM，对应纳米电极）三处相互冲突，这是全文最容易被引用者误引的一处。

### 术语与命名的稳定性

材料名在 3NGY（三氮掺杂石墨炔）与 3NGYO（氧化后材料）之间频繁切换，个别句子把 3NGYO 的酸氧化产物仍写作 3NGY（如"the oxidation product of NADH catalyzed by 3NGY is NAD⁺"出现在讨论 3NGYO 的段落里）；电极缩写 CFNE（碳纤维纳米电极）与 CFE（碳纤维电极）混用；"meta-nitrogen"在标题中带连字符，正文多处写作"metanitrogen"。对一篇以材料命名为创新点的论文，这种漂移会让读者难以判断某一性能属于哪一种材料。

### 数据可得性只有一句"合理请求"

Data availability 全文为"The data that support the findings of this study are available from the corresponding author upon reasonable request"。本文的原始数据包括全部 i–t 曲线（单细胞部分尤为关键，因为电流基线漂移与尖峰需要目视判断）、CV 曲线、XPS 分峰拟合参数、DFT 计算的坐标与泛函设置、以及电极制备的批次记录。这些都不在补充材料中。Chemical Science 所属的英国皇家化学会鼓励数据公开，本文没有给出任何仓库或 DOI。

### 细胞与材料的生物学报告不足

SH-SY5Y 只写了来源（ATCC 或细胞库）与培养基，没有传代数、没有支原体检测、没有 STR 鉴定；CCK-8 的细胞相容性只测了一个浓度（7.5 µg/mL）与一个时间点（24 h），没有给出材料在电极表面的实际暴露量。DFT 部分给出了模型与吸附能，但泛函、赝势、截断能、溶剂化处理（是否有隐式溶剂）在正文中没有完整列出，只在补充材料中可能给出——这决定 −5.48 eV 这一数字能否被独立复算。

### 资助与致谢缺失

本文本内没有独立的 Funding 或 Acknowledgements 段落，也没有基金编号。作者贡献与利益冲突声明齐全（"The authors declare no conflict of interest"），但经费来源无法核实。对一篇使用同步辐射以外的常规表征、DFT 计算与细胞实验的工作，资助披露属于期刊的强制项之一，缺失会削弱透明度。

## 版本与同行评审状态

本文本取自 PMC 全文 HTML，对应 *Chemical Science*（英国皇家化学会）的在线版本（DOI: 10.1039/d5sc08242k）。文本保留了 Author contributions、Conflicts of interest、Data availability 与 Supplementary information 各栏，其中 Supplementary information 只写"SI is available. See DOI: ."——DOI 后的编号在抽取文本中为空，属于转换形态问题，不应据此判断原文缺失。文本中没有审稿人姓名、评审轮次、编辑决定信或"peer review file"链接，该刊是否随文公开评审历史无法从文本判断，评审状态无法核实。是否为预印本、有无更正或撤稿，文本中亦无记录，无法核实。文章未标注出版年份与卷期（DOI 前缀 d5 提示 2025 年），年份以 DOI 为准，卷期页码无法核实。期刊分区与影响因子不在文本内，无法核实。

DeepSeek
