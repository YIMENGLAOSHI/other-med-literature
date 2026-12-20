# 肠道菌群代谢物辣椒酸酯经靶向 HIF-1α 调控 SLC2A1 表达抑制膝骨关节炎性铁死亡（Aging cell，2023）
证据基础：全文（出版社网页全文；DOI: 10.1111/acel.13807）

## 第三遍：报告规范、可复现性、伦理与写作

## 版本与同行评审状态

所据文本为 Wiley 旗下 Aging Cell 2023 年在线全文，含结构化摘要、Abbreviations、正文、Materials and Methods、Results、Discussion、Limitation、Conclusion、Author Contributions、Funding Information、Conflict of Interest Statement、Data Availability Statement 与 Supporting information 索引，章节完整，属排版定稿。Wiley 的该类期刊不在正文公开审稿人身份，文本中亦无编辑或审稿人署名，故只能确认其为已发表文章，评审轮次与意见无法核实。文本未见预印本标识，是否曾以 preprint 形式出现、与发表版有无差异，无法核实。卷、期、页码缺失，仅有 DOI 与年份。

## 报告规范与本文体裁不匹配

Ethics approval 一节写"This is a single-center, cross-sectional study ... These studies were performed according to the CONSORT standards"。CONSORT 是随机对照试验的报告规范，一项横断面观察加动物实验的研究不适用；动物部分引用了 ARRIVE 的名称，但没有对应的条目化报告（随机化方法、分配隐藏、盲法、样本量依据、排除标准）。观察性人体部分应采用 STROBE，作者未提。结果是：文章既没有按 CONSORT 的结构报告，也没有按 STROBE 交代人群流程（筛选人数、排除人数与原因、缺失数据），读者无法复原 78 例是怎样进入分析的。

## 方法段落存在明显的跨稿移植痕迹

Prognostic nomogram 一节的第一句是"To decrease multivariate data and select risk variables for osteoporosis at rotator cuff rupture"——本文研究对象是膝骨关节炎，与骨质疏松和肩袖撕裂无关。同段还出现"to analyze the calibration of the non-adhesive coating nomogram"与"to find clinically meaningful non-compliance nomograms"，以及"nonadherence risk nomogram for risk prediction in OA patients"。这些术语与本文主题毫无关联，说明该段落是从其他稿件改写后残留。Data analysis 一节的首句写"Gene Expression Omnibus (GEO) was used to acquire clinical information on DR patients"，DR 指糖尿病视网膜病变，本文从未研究该病。三处残留并非文字洁癖问题：它们所处的位置正好是决定统计推断方式的段落，读者无法确信这些方法是被真正执行过的。

## 术语、基因名与单位错误密集

与结论直接相关的一处是 SLC1A3 与 SLC2A1 的混用：SLC2A1 knockout chondrocytes cells 一节的正文写 siRNA 靶向"the mouse SLC1A3 gene"，而全篇其余位置一律写 SLC2A1。两个基因编码完全不同的转运体，靶点写错会让整段敲低实验的归属无法判断。缩写层面的冲突还有：CAT 在本文指辣椒酸酯（capsiate），而 Measurement of GSH, MDA, and H2O2 一节又用 CAT 指过氧化氢酶（"determined catalase (CAT) by coloration method"），同一缩写两种含义共处一文。Fer-1 的写法在 Abbreviations、Methods 与 Results 之间来回切换为"Ferric Inhibitor-1"与"Ferrostatin-1"，而 Results 又称其为"iron-chelating agent ... licensed by the Food and Drug Administration for the treatment of iron overload diseases"，这与 Methods 中"ferroptosis inhibitor"的定位不一致，也与该试剂的实际身份不符。单位错误包括：micro-CT 写成"a spatial resolution of 55 kVp and 145 mA"（管电压与管电流被当作分辨率）、组织切片写"5 m frontal slices"（应为微米）、AAV 关节腔注射写"10 mL"、腹腔注射用"10 μL"注射器、Fer-1 给药写"10 mg/kg ... for 4 h"。

## 补充材料的可追踪性

正文引用 Figure S1 至 S7、Table S1 至 S5，覆盖生信富集、PPI 网络、miRNA 与 lncRNA 预测、qPCR 结果与差异基因清单。问题在于这些引用大多不落到具体面板：例如"Figure S1 shows box plots, major cause analysis plots, UMAP plots, volcano plots, and heat maps obtained from the GEO database using GSE24265"一句同时提及五种图，却不指定哪一幅对应哪一项分析；Data analysis 一节开头写用 GSE98918（12 例 OA 与 12 例非 OA 半月板），紧接着的结果段又说差异基因来自 GSE24265 与 GSE98918 的交集，两个数据集各自承担什么角色、是否有样本重叠，正文没有交代。类似地，qPCR 的六基因结果被一句"have been uploaded in Table S1"带过，没有给出任何条形图或统计量。对一篇结论落在分子机制上的论文，补充材料的这种"有引用无对应"状态，使读者无法逐步复核。

## 伦理与知情同意

人体部分给出上海市第十人民医院伦理批件号 SHSY:6420-1152，动物部分为 SHSY:6420-1222，均写明知情同意与赫尔辛基宣言。三处信息缺口：其一，人体部分被描述为回顾性，回顾性研究通常申请免知情或知情豁免，文本却写"All patients were given information and asked to sign an informed consent form"，与回顾性设计的时间顺序不符；其二，GEO 数据一节写"patient consent and ethics committee approval were unnecessary"，这一自我豁免的判断没有说明依据；其三，动物实验的饲养、麻醉、安乐死方法有交代（戊巴比妥 50 mg/kg 腹腔注射），但未提伦理审查中的疼痛分级与 humane endpoint。

## 数据可得性与资助披露

Data Availability Statement 只有一句"The data used to support the findings of this study are included in the article"。16S rRNA 测序与非靶向代谢组的原始数据体量远超一篇论文的图表容量，既没有 SRA 或 MetaboLights 登录号，也没有补充数据表清单，这意味着菌群与代谢组这两块结果完全无法被第三方复核。资助信息相对具体：上海市第十人民医院临床研究项目 YNCR2C027、上海交通大学医学院附属同仁医院基金 TRYJ2021JC02 与 TRKYRC-xx202215，并声明资助方不参与设计、分析与发表决定。利益冲突声明为无。

## 图表与正文的对应

Table 1 的排版已经错位：Normal 列下出现孤立的"0"，OA 列下出现 21，All 列下出现 22、11、4、2 等数字，高血压四级的计数在列间串行；同表"Stoke, n (%)"为拼写错误（应为 Stroke），且对照 2 例（7.89%）与 All 组 4 例（3.8%）无法相加。Table 2 的标题是"Multiple line regression of iron hemostasis and OA patients"，因变量究竟是 OA 状态还是某个连续指标没有说明，自变量里却混入 LVEF、MI、DM、Size、High、HP[1]–HP[3] 等与骨关节炎无关或含义不明的变量，Size 与 High 未定义。Figure 1 的图注把 (i) 与 (j) 都标为 serum iron，同一指标出现两次。图注样本量在"n = 3 independent experiments"与"n = 9 independent experiments"之间反复，未区分动物数与实验次数。

## 文字表达

摘要是一整段无分节的连续文本，涵盖人群、动物、细胞、生信四类证据，时态在现在时与过去时之间跳跃，其中"SLC2A1 was upregulated but reduced the SLC2A1 and HIF-1α levels in the DMM group"一句的主语与谓语无法搭配，读者只能猜测原意为"SLC2A1 在 DMM 组上调，而 CAT 降低了 SLC2A1 与 HIF-1α 水平"。Discussion 有多处语法破损，例如"which may be related to the inhibition of chondrocyte senescence"缺少先行词，"in complement to the anticipated ferroptosis"用法不当。这些文字问题与前述方法段落的移植痕迹指向同一件事：稿件在成稿前缺少一次彻底的语言与逻辑通读。

DeepSeek
