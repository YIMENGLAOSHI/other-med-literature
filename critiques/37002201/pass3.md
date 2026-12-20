# Nodal 通过调控 SCD1 介导的铁死亡抵抗促进结直肠癌存活与转移（Cell death & disease，2023）
证据基础：全文（出版社网页全文；DOI: 10.1038/s41419-023-05756-6）

## 第三遍：报告规范、可复现性、伦理与写作质量

### 版本与同行评审状态
期刊为 Cell death & disease，按文本头记为 2023 年，DOI 为 10.1038/s41419-023-05756-6。文本含 "Edited by Dr Jean-Ehrland Ricci" 与 Springer Nature 的出版者注记，说明有学术编辑负责处理，但未附审稿意见、未提供评审历史链接，也无 Received、Revised、Accepted、Published 四个日期，因此评审形式与轮次无法核实。是否预印本：文本内没有任何预印本声明，是否曾在 bioRxiv 或 Research Square 上传无法核实。版本信息：仅有年份与 DOI，缺卷、期与文章编号；补充材料以 "The online version contains supplementary material available at 10.1038/s41419-023-05756-6" 一句带过，图 S1 至 S8 的实际内容在本文件内不可见。

### 数据可用性：一处达标，其余不达标
RNA 测序数据已存入公共库（PRJNA944601），这是本文可复现性最强的一点，值得肯定，也说明作者知道该怎么做。但同一节紧接着写 "All data during this study are available from the corresponding author upon reasonable request"，与期刊现行的数据政策不符：图背后的原始数值、患者层面的临床数据、纳米粒表征原始曲线都应以表格或文件形式随文发表。以"应要求提供"作为默认，实际上使绝大多数读者无法核查。

### 伦理：人体规范，动物缺编号
人体部分写明伦理批号 SHSY-IEC-4.1/21-228/01、赫尔辛基宣言、术前未化疗、病理复核，这几项都规范。动物部分只写"经上海第十人民医院附属同济大学动物实验伦理委员会批准"，没有批号。同批次的 36774339 在人体与动物两处都给了编号（2020-KN174-01 与 SHDSYY-2020-0600），对照之下本篇的动物伦理信息明显不足。另有一处表述值得追问：知情同意写为 "patients or their relatives granted their written consent"，成人肿瘤手术患者由亲属代签的适用条件（无行为能力、临终等）未说明，若普遍由亲属代签，伦理上需要交代依据。

### 署名、贡献与利益冲突
贡献分工写得很细，按角色列出实验执行、统计、样本与临床信息收集、技术支撑、监督、设计（"KX performed the statistical analysis"、"FW and ZZ collected the CRC samples and clinical information"、"LF and LY designed the research"），接近 CRediT 体例，属正面。利益冲突为 "The authors declare no competing interests"。基金来源在文本内完全没有出现，对一项涉及纳米递送与动物实验的研究，缺基金信息会影响对其资源与合规背景的判断。

### 表格规范：缺总计、缺缺失值、分类名与变量名不符
表 1 是本文唯一的临床表格，问题集中在三处。第一，没有 Total 列，读者只能自行加总；加总后发现肿瘤部位一行不平：结肠合计 43 而分列为 10 加 32（42），直肠合计 32 而分列为 12 加 21（33）。第二，没有缺失值行，无法判断每行分母是否都是 75。第三，"Tumour invasion" 一行的分类是 T1 加 T2 与 T3 加 T4，这实际是 T 分期而非"浸润"，命名与内容不符；同时表中未标注所用检验（卡方、Fisher 还是趋势检验），P 值给到 "<0.0001" 却无统计量。

### 图注与坐标的一致性
图 6 的双荧光素酶部分，图注列出 WT（−2000 至 +100）、De1（−800 至 +100）、De2（−320 至 +100）、Mut1（删除第一个结合位点）、Mut2（删除第二个结合位点）五类质粒，正文却把 De2 的活性下降解释为"−2000 至 −320 区间对 SCD1 转录活性是必需的"，而两个预测位点分别在 −1308 至 −1296 与 −437 至 −425，De2 同时截掉了两个位点，无法用它定位到任一位点。Mut2 的结果（"almost eliminated"）与 De2 的结论之间的逻辑关系也没有交代清楚。图 4B 只写"载体组与过表达组各脂肪酸含量"，未给内标、单位与归一化方式，UPLC-MS/MS 的定量基础因此不可复核。图 5C 的半数抑制浓度拟合方法（四参数逻辑回归还是线性插值）未说明，而正文给出 7.472 这样三位小数的数值，精度与拟合方法不相称。

### 写作质量：可核查的错误与不当表述
"maximum value of the Yoden index" 应为 Youden；"monosaturated fatty acids" 与 "monounsaturated fatty acids" 在正文与图注间混用，而二者含义不同（前者应为 saturated，后者是单不饱和），同一段内还出现 "SCD1 catalyses the desaturation of monosaturated fatty acids"，语义自相矛盾。"The sample sizes were large enough to measure the effect size" 是一句没有依据的自我背书，75 例是否足以估计效应量取决于效应量与事件数，文中未做任何功效计算。"Additionally, previous studies and our findings (data not shown) suggest that the abnormally high Nodal expression in CRC is possibly induced by hypoxia" 中的 "data not shown" 属不可核查论断，应删除或补数据。半数抑制浓度一处写 7.472（三位小数），其余为 5.83、13.29、3.89、12.64、26.69、7.48、12.88（两位），精度不统一。

### 方法透明度：强项与弱项
强项是试剂与参数给得细：RSL3、Fer-1、CQ、Nec-1、SB431542 与 C11-BODIPY 均带货号；siRNA 与引物列在表 S1；纳米粒合成给出 BSA 用量、戊二醛体积、离心条件；动态光散射给出仪器、激光波长与散射角；UPLC-MS/MS 给出色谱柱规格、柱温、流动相组成与质谱模式；图形摘要注明用 BioRender 制作。弱项是缺关键的方法学说明：CCK-8 的归一化方式只写"以未处理细胞为百分之百"，未说明复孔数与板间校正；Transwell 未给膜孔径与基质胶浓度（只写 8 μm 与 matrigel）；免疫组化未给抗体稀释度与抗原修复的具体条件（只写柠檬酸缓冲液与 95 摄氏度 10 分钟）；动物实验未给每组只数。

### 结构与篇幅分配
结果分七节，图 1 至图 8，补充图 S1 至 S8，信息密度高。问题是对补充材料的依赖过重：Nodal 敲低后的全部体外表型、SCD1 敲低后的表型、两组救援实验、以及纳米粒的体外功能与 SCD1 回补实验，全部放在补充图里。正文对这些结果的描述只有一两句，读者若不读补充材料，会误以为主图已经覆盖了完整证据链。合理的做法是把双向救援中的一组提到主图，因为它才是"SCD1 中介"这一主张的关键。

### 补充材料的编号与引用
正文对补充图的引用基本能对上（图 S1 至 S8 各有归属），但有两处只写"Fig. S4E"或"Fig. S7A"而无任何说明，读者必须先打开补充文件才知道该图支持哪一句。对以补充材料承载关键对照的论文，正文应至少用一句话交代该图展示的是什么，否则正文论证会出现空指。

DeepSeek
