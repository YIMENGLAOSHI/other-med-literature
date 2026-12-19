# 海洛因经 c-Jun 氨基末端激酶通路激活 ATF3 与 CytC 介导神经元凋亡（*Medical science monitor basic research*，2015）
证据基础：全文（*Medical science monitor basic research*，2015；DOI: 10.12659/msmbr.893827，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 100 μg/mL 这个剂量只在正文出现一次，图里没有它

`Material and Methods` 的给药浓度是"10 μg/mL, 40 μg/mL, 80 μg/mL, and 120 μg/mL"。`Results` 在描述 Figure 5A 时写"expression levels of p-c-jun, cytc and ATF3 mRNA began to up-regulate with increasing concentrations of heroin medium (10 ug/ml, 40 ug/ml, 80 ug/ml, 100 ug/ml, and 120 ug/ml)"，多出一个 100。Figure 5 的图注给出的对应是"(a=normal medium, b=10 ug/ml, c=40 ug/ml, d=80 ug/ml, e=120 ug/ml)"，五个泳道，没有 100。

于是这个 100 μg/mL 的组在方法里没有、在图里没有、只在正文的一个括号里出现，还带着一个没有对应面板的"峰值"叙述（"reached a peak at a heroin concentration of 120 ug/ml"）。读者无法判断它是遗漏的第六个泳道，还是把 80 写成了 100。一个五点到六点的剂量系列，出现过一次不存在的数据点，整段剂量反应的可靠性都要打折。

### 引物序列按现在的写法无法合成

`Material and Methods` 给出的四对引物中，有三处会直接卡住复现。cytc 上游写作"5′gGATTGACCAGGAAGCTGCAG3′"，起始是小写 g，且未说明是否带有额外的保护碱基；β-actin 下游写作"5′ TCTTCCTTCTGATCCTGTCAG3"，3′ 端缺少撇号；P-c-jun 上游"5′GAGTCTCAGGAGCGGATCAA3′"没有任何退火或扩增片段长度的说明，下游"5′ CTGTTCCCTGAGCATGTTGG 3"同样缺 3′ 撇号。

同段还有两处单位错误：DNaseI 写作"(100 ul/ml)"，酶活单位应为 U/mL；SP600125 写作"10 umol /L"，中间多一个空格。对一篇方法学论文，引物与酶量是别人唯一能照着做的部分，这几处错误使 RT-PCR 一环无法被复制。

### Arc-C 的浓度被写成"足以抑制胶质细胞生长的浓度"

`Material and Methods` 写培养基含"Dulbecco's modified Eagle's medium/nutrient mixture F-12 ham's containing 10% fetal bovine serum and Arc-C (sigma) at concentrations to inhibit glial cell growth inoculated into 6-well plates and a small dish"。

"at concentrations to inhibit glial cell growth"不是一个浓度，是一句目标描述。 Arc-C（阿糖胞苷）的浓度决定了胶质细胞的抑制程度，也决定了神经元的存活状态：浓度偏高会同时损伤神经元，偏低则星形胶质细胞残留并影响凋亡读数。全段也没有给出每孔的体积、接种体积与换液量，"4×106 cells/ml"这个密度无从换算成每孔细胞数。

同一句里"a small dish"是唯一的容器描述，没有直径；免疫荧光段"sealed in serum albumin antibody dilution 1:200 β-tubulin III for a night at 4°C"里的封闭液成分与稀释液配方也没有。

### 摘要的"材料与方法"一节里没有方法

结构化摘要的四段是 Background、Material/Methods、Results、Conclusions。其中 Material/Methods 一段的全部内容是两句细胞来源："Cerebellar granule cells were derived from 7-day-old Sprague-Dawley rat pups. Neurons were dissociated from freshly dissected cerebella by mechanical disruption in the presence of 0.125% trypsin and DNaseI and then seeded at a density of 4×106 cells/ml in ... medium"。

剂量、给药时长、检测方法、抑制剂浓度、重复次数、统计方法，全部不在摘要的方法段，而是散落在 Results 段里（"the specificity inhibitors SP600125 of JNK/C-jun pathways reduced the levels of C-jun, Cytc, and ATF3mRNA"）。也就是说，摘要的读者拿不到任何可判断证据强度的参数：不知道是 24 小时，不知道最大浓度是 120 μg/mL，不知道 n 是 3。摘要里"ATF3mRNA"这一处还漏了空格，"C-jun"被用来指代正文中的"P-c-jun"，术语在摘要与正文之间换了一次名字。

### 图注把四种技术写成一段，读者分不清哪个面板是什么

Figure 5 的图注是一整段约五百词的连续文字，从"(A) DIV7 CGNs were placed in media with or without different dosage of heroin for 24 h ..."一路写到"(D) ... neurons were assessed by Western Blotting using the p-c-jun, cytc and β-tubulin protein were quantified (D2–D4)"。段内混用"PCR"、"RT-PCR"、"Semi-quantitative"三种说法，读者无法判断 A1 与 C1 是琼脂糖凝胶照片还是柱状图、A2 到 A4 的纵轴是灰度比值还是相对表达量、归一化用的是 β-actin 还是 β-tubulin（A 用 β-actin，B 用 β-tubulin，同一张图里换了一次内参）。

Figure 1 的图注写"In vitro culture cerebellar granule cells after five days, By laser confocal detection and identification Neuronal cell (×400)"，给了放大倍数但没有比例尺；Figure 2 与 Figure 3 给了"Scale bar=10 um"与"×200"。同一篇文章的三组图，标注规范不统一。

### 正文里没有出现任何一个挽救实验的绝对数值

Figure 4 是全文的核心结果：NM、H、H+S 三组的凋亡率。正文对它的全部描述是"The results are shown in Figure 4, and indicate that the apoptosis rates in Group H were significantly higher than in group H+S (* p<0.05)"。三个组的凋亡率数值一个都没有给出，差值有多大、H+S 是否回到 NM 水平、误差棒有多宽，全部只能从图上读。

而前面四个剂量组的凋亡率是给了数字的（5.23%、11.5%、46.3%、57%）。也就是说，越靠近结论的那一步，报数越少。对一个以"抑制剂可以挽救"为卖点的研究，这一处恰好是最需要给出具体数值与置信区间的地方。

### 伦理、数据、作者与资助的声明只剩一项

全文末尾只有一句"Source of support: The study was supported by the National Science Foundation of China (NSFC), China (No. 81260464)"。缺的是：动物实验伦理批号或机构动物伦理委员会文件（本研究处死 7 日龄 SD 大鼠乳鼠）、动物饲养与处死方式、作者贡献、利益冲突声明、数据可得性声明、以及是否遵循 ARRIVE 的报告规范。

其中动物伦理一项尤为关键：`Material and Methods` 只写"Cerebellar granule cells were isolated as described above: CGCs were derived from 7-day-old Sprague-Dawley rat pups"，没有麻醉或安乐死方式，没有动物数量，没有性别，没有来源。任何一份 2015 年后的动物实验报告规范都要求这些，本文一项未给。

### 参考文献的形态无法核实支撑关系

参考文献区只有题名，没有作者、期刊、年份与卷页。多处题名带有明显的拼写或串行痕迹，例如"Activation of caspase-3 and c-Jun NH2-terminal kinase signalinging pathways involving heroin-induced neuronalapoptosis"（signalinging、neuronalapoptosis 两处粘连），"Responsive ATF3 gene expression in human vascular endothelial cells: activation of c-Jun NH(2)-terminal kinase and promoter res19onse element"（"res19onse"里嵌了一个数字）。

无法判断这些是原刊排版错误、数据库抽取错误还是作者录入错误。但只要题名本身不可检索，读者就无法核对正文中"Francis et al. found that ATF3 has dual functions"、"Oliveira et al. indicated"这类指称是否对应得上——全文没有一处给出引用编号与文内标记的对应关系，只能靠题名顺序猜。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法据版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段；正文未附审稿历史、编辑姓名或评审报告，*Medical science monitor basic research* 采用何种评审模式在文本中查不到交代。是否存在预印本、勘误、更正或版本更新，正文一字未提。可确认的是 DOI 10.12659/msmbr.893827 与基金号 81260464；参考文献缺作者与年份，也无法据此判断本文与该领域既有工作的先后关系。

DeepSeek
