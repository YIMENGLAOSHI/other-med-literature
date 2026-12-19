# 柚皮素靶向巨噬细胞 TFEB–14-3-3ε 界面抑制腹主动脉瘤（*Cell Discovery*，2022）
证据基础：全文（*Cell Discovery*，2022;8:21；DOI: 10.1038/s41421-021-00363-1）

## 第三遍：写作、报告规范与可复现性

### 致谢与作者单位插进了方法学的中间

按 PDF 的排版顺序，正文在 Discussion 之后进入 "Materials and methods"，而 "Acknowledgements" 与 "Author details" 两段被插在 "Identification of naringenin-binding proteins" 与 "siRNA transfection" 之间，把方法学的后半段（siRNA 转染、流式分析、统计）与前半段（质粒、动物、细胞、IP、CETSA、ITC）拦腰切开。读者按顺序读会以为方法已经结束，尚未展开的 siRNA 序列与流式抗体信息因此很容易被漏掉。

### 图注自明性参差，同一篇文章里有两种标准

值得肯定的是，多数图注写了误差棒与检验：Fig. 1c 的 "one-way ANOVA followed by Bonferroni test"、Fig. 1d 的 "chi-square test" 与 "unpaired t test"、Fig. 3b 的 "means ± SEM of six independent experiments" 都可核。但另一些图注只给星号：Fig. 5b 写 "The data were analyzed by nonparametric Kruskal–Wallis test with a dumn post hoc test"（原文 "dumn"，事后检验的名称缺失），Fig. 5a 只写 "two-way ANOVA followed by Bonferroni" 而未说明两个因素是什么（基因型与给药？），Fig. 4g 的人体免疫荧光写 "n = 4 for each group" 却未说明 4 是例数还是视野数。同一篇内标准不统一，读者无法判断哪些比较做了多重校正。

### 一处数值与文字方向相反

Results 写 "TFEB overexpression strongly repressed CaPO4-induced aortic dilation (AAV2-TFEB vs AAV2-GFP: 1.97 ± 0.18 mm, n = 9 vs 1.55 ± 0.12 mm, n = 9, P < 0.05)"。按字面读，AAV2-TFEB 组直径 1.97 mm 大于 AAV2-GFP 组的 1.55 mm，"过表达 TFEB 抑制扩张"就变成了"过表达 TFEB 加重扩张"。这要么是标签顺序写反，要么是数值抄错；无论哪种，它出现在支撑"TFEB 过表达可模拟柚皮素保护作用"的唯一句子上（Supplementary Fig. S3e, f）。同类问题还有 TFEB 敲除基线句："No significant difference of infrarenal aortic diameter was observed ... (TFEBflox/flox mice vs TFEBMφKO: 1.01 ± 0.09 mm, n = 6 vs 0.91 ± 0.12 mm, n = 6)"，声称无差异而不给 P 值，读者无法判断这是检验结果还是描述。

### 方法段里残留了另一套实验体系的文字

荧光偏振结合实验的操作写 "Ten microliters of the 2× Spindlin1 dilution and 10 μl of 10 nM p-TFEB-FITC were dispensed on the microplate"。Spindlin1 是另一类蛋白-肽结合研究中的名词，与 14-3-3ε–TFEB 体系无关；同段后面又写 "a 2× concentrated pool solution containing 20 nM His-14-3-3ε and 20 nM p-TFEB-FITC"，与"终浓度 10 nM"的表述并存。这类残留说明方法段是拼接而成，也意味着读者无法据此复现该实验的加样方案。

### 数据可得性缺一整节

全文没有 Data availability 声明。RNA-seq（"643 genes were upregulated, whereas 374 genes were downregulated"）没有 GEO 或 SRA 编号，Fig. 3d 的热图是唯一呈现；差异基因清单、peak 注释、CMap 检索脚本都没有随文提供。更关键的是，Discussion 用 "we observed no induction effects of doxycycline on macrophage lysosome biogenesis (Data not shown)" 来支撑"多西环素无效、柚皮素有效"的对比，而这句"未展示的数据"恰好是区分两个 CMap 高相关化合物机制的核心对照。以未展示数据承担论证功能，等于把可核性让给了读者对作者的信任。

### 伦理信息只到"遵守指南"

Animals 一节写 "All animal studies followed the guidelines of the Animal Care and Use Committee of Peking University"，没有批准号、没有批准日期。人源部分更薄弱：Fig. 4g 使用了 "human AAA arteries and control arteries"，正文与 Methods 均无伦理委员会名称、批号、知情同意方式与样本来源。对一篇含人组织免疫荧光、且以此推出"人 AAA 巨噬细胞 TFEB 降低"的论文，这一节的缺失属于报告规范的硬缺口。

### 术语与文字的粗糙处

ZKSCAN3 在正文被写作 "Zkacan3"（"without affecting the expression of TFE3, MiTF, and Zkacan3"），而同一段的括号里又用 "Zkscan3"；Results 小节标题 "Naringeninactivates TFEB and lysosome biogenesis in macrophages" 断成了 "Naringenin" 与 "activates" 的连写，读者第一眼会读成"柚皮素使 TFEB 失活"，与全文结论正好相反；"Elastin Van Gieson staining" 的染色名与 "dumn post hoc test" 的拼写也未校对。这些不是修辞问题：小节标题的方向性歧义会让快速浏览的读者拿到相反结论。

### 资助、贡献与利益冲突

资助列了七个国家自然科学基金编号（81730010、91539203、81921001、91839302、31930056、81900261、81970440）、PKU-Baidu 基金（2019BD014）与 111 计划（B07001），但未说明资助方在研究设计、分析与投稿中的角色。作者贡献按图逐一写明了谁产数据、谁拼图，这在同类论文中属较规范的做法；统计分析没有指定负责人。利益冲突声明为 "The authors declare that they have no conflict of interest"，与柚皮素作为"天然产物候选药"的商业暗示之间没有需要回避的关系披露。

### 无法核实（需补充材料）

ARRIVE 清单是否随投稿提交；样本量估算依据；随机化的具体实施者与盲法（组织学定量是否盲读）；AAV2-TFEB 与 AAV2-GFP 两组直径数值的标签顺序；Spindlin1 段落的来源与荧光偏振实验的实际加样；RNA-seq 数据沉积号与差异基因表；"Data not shown" 的多西环素实验原始图；动物伦理批号与人源样本伦理批号——正文与可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

本文文本来自出版方 PDF：每页页眉为 "Jia et al. Cell Discovery (2022)8:21"，页脚为 "Page x of 21"，首页带 Springer Nature 的开放获取版权声明与 DOI 链接，可确认读到的是排版后的出版版本而非接收稿。文末给出 "Received: 28 July 2021 Accepted: 8 December 2021"，但元数据中没有 peer_reviewed 记录，也没有随文附带的审稿报告或编辑决定信。期刊的同行评审类型（单盲、双盲或透明评审）在正文中未作交代，无法从文本判断。全文未提及预印本、勘误、更正或版本更新，Supplementary information 仅以 DOI 链接形式给出；是否存在后续更正无法核实。

DeepSeek
