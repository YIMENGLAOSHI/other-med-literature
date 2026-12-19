# 急性心肌缺血触发的心律失常并非由心室肌溶血磷脂蓄积介导（*Scientific reports*，2024）
证据基础：全文（*Scientific reports*，2024；DOI: 10.1038/s41598-024-57047-5，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 差异筛选用未校正的 P 值，Table 1 自带的 FDR 已否掉其中多条

方法写"We screened differential molecules in the identified lipids on the criteria of P < 0.05 in t test and Variable Importance for the Projection > 1 in the OPLS-DA"。这是未校正的筛选门槛。Table 1 却同时给出了 FDR 一列，读者可以看到：LPE(22:6) − H 的 FDR 是 0.251、LPG(16:0) − H 是 0.239、LPE(18:2) + H 是 0.183、LPE(18:0) − Hd 是 0.165、LPC(18:1) + HCOO 是 0.081。也就是说，被计入"30 个共有差异脂质离子"的成员里，有相当一部分按作者自己的 FDR 标准并不显著。全文的核心描述句"all of the differential LPLs were down-regulated (Table 1)"与"28 out of the 30 lipid ions were glycerophospholipids"都建立在这个 30 的集合上；集合里混入 FDR 0.25 的成员，30 这个数字就不再是一个可复现的差异集，而是"P<0.05 且 VIP>1"这两个宽松条件的产物。

### 把同一分子的不同加合物当成不同"离子"求和

Table 1 明确列出 LPC(18:0) + H 与 LPC(18:0) + HCOO、LPC(18:1) + Ha 与 LPC(18:1) + Hb、LPE(18:0) − Hc 与 LPE(18:0) − Hd 等成对条目，正文自己写"there were nine pairs of lipids with the same fatty acid chain but different ionic groups"。这些成对条目来自同一脂质在不同加合形式或不同保留时间下的两三个峰，它们不是独立的分子。随后作者说"Content sums of 7 LPLs (LPC16:0, LPC18:0, LPC18:1, LPE16:0, LPE18:0, LPE18:1 and LPG16:0) ... were used to represent all of the LPL ions in the follow-up study"，但从未说明这个"sum"是把同一分子的 +H 与 +HCOO 两个峰相加，还是只取其一。若相加，等于把同一分子按峰计两次或三次，而不同脂质形成甲酸加合物的倾向并不相同（LPC 比 LPE 更容易），求和后的"LPLs 水平"就会随加合物比例而非分子浓度变化。

### 富集倍数建立在"离子计数"上，而离子数受加合物数支配

Fig. 1B 的比值比是"Odds ratios of LPC and LPE proportions in the differential lipid ions to that in the whole identified lipidomic pool"，即用差异集里 LPC/LPE 的离子条数比上全库中的条数，得到 11.09 与 10.57。这是一个以"离子"为计数单位的富集分析，而上一条已经说明同一分子可以贡献两到三条离子。只要 LPC 类在正负离子模式下形成加合物的数量多于其他脂类，它在"离子条数"中的占比就会天然偏高，富集倍数随之被系统性放大。作者没有按去重后的脂质分子重算，也没有给出每类脂质的分子数与离子数对照，因此 6.50–11.09 这组数字不能读作"LPC/LPE 在差异分子中富集"的独立证据。

### 组数多、每组 4–7 只，没有多重比较校正

Fig. 2C 的分组包括 0.5、3、7、10 min 的无心律失常缺血、1.5 min 室速、15 s 与 >30 s 的三度房室阻滞、15 s 室颤、9 min 缺血伴 >30 s 室颤、两组 26 min 缺血、4 h 缺血，以及右室缺血的对应组；Fig. 2A、2B 又各有四到五组。每组 n 为"4–7"。在这一规模上做十余次组间 t 检验而不校正，α=0.05 下出现两三个"显著"结果是预期内的。文中大量结果的 P 值落在 0.02–0.05 区间（如 0.0036、0.014、0.04、0.02），却都被写成确证性结论；反过来，FC=0.48（P=0.18）、0.66（P=0.56）、0.36（P=0.014）与 0.55（P=0.36）这种"倍数相近、显著性相反"的组内组合，恰恰说明 n 太小导致检验结果由个别样本决定。

### 剂量-时间关系不单调，作者未作解释

在同一个哇巴因模型里，"I°-II° atrioventricular block"持续 30 min 的一组，LPLs 的 FC 是 0.61（P=0.35，n=5）；而"III° atrioventricular block lasting 30 s"的一组，FC 是 0.24（P=0.02，n=5）。若 LPLs 下降由药物暴露时间驱动，30 min 组应当降得更多；实际是 30 s 组降得更多。这说明驱动因素更可能是心律类型（三度阻滞时的心室率与灌注）或抽样波动，而不是暴露时长。作者把两组并置后只写"LPLs level ... decreased in a certain degree ... and decreased further in that with III° atrioventricular block lasting 30 s"，用"further"暗示单调性，掩盖了与自家时间轴相反的事实。

### 电击实验的方法里没有对照组的描述

"Electric shock assay"一节只写了实验组：麻醉、固定、记录 II 导联、"Circuit with 220 V voltage was turned on for 10, 20, 40 s, 2 and 5 min"、到时颈椎脱臼处死。整段没有一句话说明 sham 组如何制备。但结果写"LPLs levels in the ventricular myocardium decreased mildly in group of 10-s electric shock (fold change = 0.55, P = 0.19) and decreased further in group of 20-s electric shock (fold change = 0.36, P = 0.04), compared to that in sham group"，Fig. 2B 的图注也写"n = 5 in each group"。比较对象存在，制备方法却缺失——读者无法判断这个 sham 是只麻醉不电击、还是连电极都不接。

### 人类标本三组严重不平衡，ANOVA 的 P=0.38 被当作等价

"Sixty-six specimens were enrolled in this study, including 16 SCD caused by coronary artery disease, four SCD caused by non-coronary artery disease, and 46 non-SCD"。三组是 16、4、46。作者据此写"we found no significant difference ... (P = 0.38)"，并进一步把死后间隔分成"one day to more than 2 weeks"比较得 P=0.45。以 4 例为一组做组间比较，任何小于两倍的差异都几乎没有检出可能；文中既没有效应量与置信区间，也没有等价性检验，因此 P>0.05 只能说明"未检出"，不能说明"无差异"。这一点直接关系到"LPLs 不能作为 SCD 标志物"这条阴性结论——它其实是由大鼠死后实验支撑的，人类数据只是没有提供反证。

### 无法核实（需补充材料）

Table 1 中每条离子的原始峰面积与各组分布；"7 种 LPL 之和"的加合物去重规则；每组确切动物数与剔除记录；电击 sham 的制备；caspase3 活性测定的方法与单位；人类标本的年龄、性别、死后间隔逐例数据与取材部位；是否使用同位素内标。以上均为复算本文数字所必需，正文与可见图注中均无，本批判无法核实。

DeepSeek
