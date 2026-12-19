# HMGB2 通过碱基切除修复途径促进胶质瘤放疗抵抗并与不良预后相关（*Translational Oncology*，2024）
证据基础：全文（*Translational Oncology*，2024；DOI: 10.1016/j.tranon.2024.101977，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 图注的编号区间自我重叠

Fig. 3 的图注写"(G-I)Univariate analysis of HMGB2. (G-L) Multivariate analysis of HMGB2."两个区间都从 G 起，一个到 I、一个到 L，字面上无法区分哪三个子图属于单因素、哪六个属于多因素。正文相应处写"univariate ( P < 0.01) and multivariate ( P < 0.01) cox regression analysis ( Fig. 3 G-L)"，只引了后半段，等于把九个面板一并算作多因素。读者若要核对某个具体协变量的 HR 与区间，图上找不到对应编号。同类问题出现在 Fig. 8：图注先写"(H)U87 cells and (G)U251 cells"，把 H 放在 G 之前，正文却按"Fig. 8 B,H"与"Fig. 8 A,G"的顺序引用，图与文的对应关系逐处需要读者自行倒推。

### 单位与名词的硬错误集中在方法节

`## Immunohistochemical staining and analysis` 写"The paraffin-embedded blocks were cut into slices of 4 mm thickness"——组织切片应为 4 µm，写成 4 mm 差三个数量级。`## Cell culture and Irradiation` 写"5MW X-ray linear accelerator"，直线加速器的射线能量单位是 MV，MW 是功率。同段把 DMEM 展开为"Dulbecco modified Iger medium"，正确写法是 Eagle。Fig. 2 图注把 IDH 突变的两个亚型写作"IHD mutant"（出现两次）。这些都不是笔误级别的瑕疵：4 mm 与 4 µm 直接影响他人复制 IHC 流程，MW 与 MV 影响照射条件的理解，而这三处都落在最需要精确的方法节。

### 统计软件与阈值在全文出现多个版本

`## Statistical analysis` 写"The statistical analyses were carried out using R software (version: 4.0.1…)"，而 `## HMGB2 expression and its correlations with clinicopathological features` 一处写"R version 4.0.5"、另一处写"R version 3.6.3"，集落拟合又写"prism 9.0 software"，统计节则写"Prism 8"。同一篇论文出现三个 R 版本与两个 Prism 版本，其中至少两个是过时或不存在的组合（R 4.0.5 并非已发布版本号）。显著性阈值同样漂移：统计节"P < 0.05 was considered statistically significant"，Cox 一节"at the significant level of P < 0.001"，结果又统一写成"P < 0.01"。读者无法确定作者在筛变量、判显著、报结果三个阶段分别用了哪条线。

### 表格不自明：Table 3 缺了正文所依赖的两列

Table 3 的表头是"U251Blank | U251NC | U251SI | U87Blank | U87Vector | U87OE"，行是 K、N、D0、Dq，没有任何单位与参数定义。正文却写"The values of SF2, D0, Dq and N decreased while the SER increased""the radio-resistance increased with the decreased SER and the increased SF2,N,D0 as well as Dq"，把 SF2 与 SER 当作核心判据，而这两个量在表中不存在。K 的含义（灭活速率常数）也未说明。表注缺失使得这张表无法独立阅读，也无法让读者核对"抗辐射增强"这一定性判断。Table 2 同样缺表注：P 值列标为"P value (χ²)"，但 Proportion Enhancing% 与 Proportion necrosis% 合并为"0–33/34–100"两档，与 `## Relationship between HMGB2 expression and pre-treatment MRI imaging parameters` 所列的三档（0–33、34–66、67–100）不一致。

### 摘要与正文的信息量不对等

`## Abstract` 的 Methods 只写"With the glioma related on-line and our local hospital databases"，没有给出任何例数：CGGA 的 301 与 325、本院的 64 例（12 对 WB 加 52 例 IHC）、11 例 ADC、两株细胞系、7 株细胞的筛选，全部只在正文出现。Results 段落没有一处 P 值、AUC 或 HR。摘要还写"Protein level evidence of western blot and immunohistochemistry from our center supported the conclusions above"，而本院的 WB 只做了 12 对组织、IHC 只做了 2 例代表性图片（Fig. 2I），"supported"这一动词的分量明显高于实际证据量。Highlights 更进一步写"HMGB2 could be an independent prognostic indicator leading to a shorter survival time"，把相关写成"leading to"，是全篇最靠前的因果表述。

### 报告规范、伦理与数据可得性

全文未声明遵循 REMARK（肿瘤预后标志物研究报告规范）或 STROBE，也未提供患者筛选流程图——Fig. 1 题为"Study flow diagram"，但图注只有"Study flow diagram."一句，正文没有复述其中的任何数字，读者无法知道 64 例如何筛到 52 例、有无排除。伦理段写"The study was approved by the Ethics Committee of the Second Hospital of Hebei Medical University"，具名机构但无批准号；"the publication of patient information was approved by all of the patients after giving informed written consent"只覆盖发表授权，未说明回顾性使用病理与影像资料是否获得知情豁免。数据可得性一栏在 PMC 文本中只剩"## Associated Data"与"## Supplementary Materials"两个空壳标题，既无仓库、无登录号，也无分析代码；`## Footnotes` 只指向 doi 链接。抗体货号、siRNA 序列、qPCR 引物均已给出，这是可复现性的加分项，但缺原始数据与统计脚本，仍无法复算生存模型。

### 表述层面的过度修饰

结果段密集使用"greatly higher""much more than""significantly increased"这类无量化副词，而对应的量化信息（倍数、均值、误差）多在图内、不在文字。讨论反复以"for the first time""first found"强调新颖性，却未区分"胶质瘤中首次"与"肿瘤中首次"：参考文献 28 已报告 HMGB2 调节结直肠癌细胞的放射反应，本文的新颖性应限定在胶质瘤与影像关联两层，笼统的"first"会误导读者以为整条通路此前无人涉及。

### 无法核实（需补充材料）

R 与 Prism 的实际版本；Fig. 3 G–L 各面板对应的模型与协变量；Fig. 1 流程图中的各级例数；Table 2、Table 3 的表注、单位与缺失格；IHC 评分的一致性统计；补充图 A.1、B.1 的可得性；原始数据与分析代码；伦理批准号——正文与可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据无 peer_reviewed 字段；所据文本为 PMC 正文 HTML，不含出版方 PDF 的页码与期刊页眉页脚，因此无法从版式判断其为出版定稿还是接收稿。正文未交代期刊采用的同行评审类型（开放评审、单盲或未声明），仅在 Declaration of competing interest 与 Acknowledgments 中保留常规声明。全文未见预印本、勘误、更正或版本更新记录；`## Footnotes` 仅给出补充材料的 doi 指向。补充材料本身（Supplement Fig. A.1、B.1、Table A.1）在所据文本中不可读取，是否随文公开、审稿意见是否公开，均无法核实。

DeepSeek
