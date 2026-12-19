# 靶向肝母细胞瘤细胞系中的 LRH-1 导致增殖下降（*Oncology Reports*，2019）
证据基础：全文（*Oncology Reports*，2019；DOI: 10.3892/or.2018.6793）

## 第三遍：写作、报告规范与可复现性

### 培养箱条件写成 5% CO2 加 95% O2，照此执行会改成高氧培养

Materials and methods 的 Cell culture 结尾写 "All cells were incubated at 37˚C in a humidified atmosphere containing 5% CO2 and 95% O2." 常规培养箱的气相是 5% 二氧化碳加 95% 空气，氧分压约 21%；按字面写成 95% 氧气，等于把细胞放在接近高氧的条件里，会改变线粒体代谢、活性氧水平与药物敏感性——而本文测的恰恰是增殖与药物反应。这一处要么是笔误（把 95% air 写成 95% O2），要么是真实条件未在任何地方说明。无论哪种，复现者按方法做都会得到与作者不同的基线，而全文没有呼吸/代谢相关读数可供交叉验证。作者在 Results 里提到 HepG2 的增殖相对快于 HepT1，若真有高氧处理，这一比较也失去可移植性。Fig. 4C 的七天曲线没有标注换液频率，而 96 孔板七天不换液会使营养耗尽先于药物效应出现。

### 裂解液的抑制剂浓度高出常规三个数量级

"Protein isolation and western blotting" 给出的配方包含 "10 mg/ml aprotinin; 10 mg/ml leupeptin; 1 mM benzamidine"，其中蛋白酶抑制剂的常用工作浓度在微克每毫升级，写 10 mg/ml 相当于 10–1000 mg 每升的百倍至千倍量级，既不符合常规配方，也不经济。同一句还有拼写问题："0.25% Na‑deoycholate"（应为 deoxycholate）、"1 mM phenylmethyl‑sulfonyl fluoride" 与后文 "dithiothreitol" 的大小写不统一。配方是方法学里最容易被照抄的部分，这类偏差会让读者无法判断是笔误还是真实浓度，也会在复现失败时无从归因。同一节还写 "Proteins (50‑100 µg) were separated by 4‑12% gradient SDS‑PAGE"，上样量给的是区间而不是每孔定值，对以条带强度比较为目的的定量印迹，这个区间足以造成两倍以内的读数差异。抗体稀释比统一写作 1:1,000、二抗 1:5,000，这部分是清楚的。

### 细胞活力一节自己与自己矛盾

Cell viability assay 写 "the cells were treated with increasing concentrations of LRA (0.1‑100 µM) for 72 h. Cell viability was measured for consecutive days using the Cell Counting Kit‑8 (CCK‑8) assay"。前半句是单一 72 h 终点，后半句是连续多日读数，两者不能同时成立；同一节随后又写 "After 2 h incubation at 37˚C, absorbance was measured at 450 nm"，这是 CCK-8 的显色时间而非处理时间，混在同一段里更易误读。相比之下，Cell proliferation assay 一节把接种密度（2×10³/孔）与处理浓度（1–10 µM）分开写清，可读性明显更好，说明问题出在校对而非设计。同一段末尾的 "For the cell proliferation assay, wells that contained known numbers of viable cells were used to create a calibration curve" 也没有说明标定的细胞数与线性范围，读者无法判断该方法在低细胞密度下是否仍线性。CCK-8 的孵育条件（10 µl/100 µl 培养基、37 °C、2 h）与 MTT 的（9% MTT、4 h、DMSO 溶解、550 nm 读数）分列两处，读者需要自己注意到联合实验用的是另一套读出，这一点最容易在复现时被忽略。

### 图 7 的图注里多出一个正文从未描述的药物

Fig. 7 图注写 "HepG2 and HuH6 cells were seeded in 96‑well plates and treated with 10 µM LRA combined with increasing concentrations of sorafenib or dox (0‑10 µM) for 48 h." 但 Results 中 "LRA significantly enhances the cytotoxic effects of dox on hepatoblastoma cells" 一节只描述 dox，正文与摘要都没有 sorafenib 的任何数据或结论。sorafenib 在全文只出现在引言引用的 ref 4（顺铂/多柔比星方案）里。一条图注凭空多出一个联合药物，会让读者怀疑是否有一组未报告的结果，也会让引用者误以为本文测试过 sorafenib 联合。若确有一组未展示的数据，按报告规范也应说明"数据未显示"或放入补充材料，而不是只留在图注里。sorafenib 在引言里以 ref 4 的顺铂/多柔比星方案形式出现一次，说明作者熟悉该药，这使图注的措辞更像定稿残留而非随机笔误，宜核对原始稿件以确认是否有未报告的分组。

### 基因与细胞系命名在同一篇里有多套写法

细胞系层面："HuH6"（Methods、Results）与 "Huh6"（Fig. 5C 图注 "HepG2 and Huh6 cell lines"）并存；"HepT1" 全篇一致，但来源只写 "a generous gift from Dr Stefano Cairo"，没有 STR 或原始文献的建系信息。基因层面："CCND1"（斜体基因名）与 "cyclin D1"（蛋白名）混用，Fig. 3 图注写 "CCND1, CCNE1 and c‑Myc"，正文写 "cyclin D1 (CCND1) and c‑Myc"，而 Methods 的 TaqMan 探针写作 "MYC (Hs00905030_m1)"。LRH‑1 与 NR5A2 也时而并列、时而单用。命名不统一本身不致命，但它使读者难以判断某一处指的是基因转录本还是蛋白，而本文的结论恰恰建立在 mRNA 与蛋白两层数据上。图 3 与图 5 的纵轴标签都只写 "Relative expression"，未说明相对于哪个对照归一，而两组实验的对照并不相同（分别是 shCTL 与 DMSO）。TaqMan 探针编号给得完整（LRH-1 Hs00187067_m1、CCND1 Hs00765553_m1、MYC Hs00905030_m1 等），这一点方便复核，属于优点。细胞系来源也大多给了目录号或赠予者，只有 HepT1 缺建系文献之外的鉴定信息。

### 数据可得性只有一句话，图像完整性没有声明

Availability of data and materials 全文为 "The datasets used and/or analyzed during the current study are available from the corresponding author on reasonable request." 没有原始板读数据、没有免疫印迹的未裁剪图、没有流式的原始 fcs 文件。2019 年的 Oncology Reports 尚未强制要求未裁剪膜图，但作为一家对图像完整性有专门政策的出版社，本文没有给出任何图像处理声明（如是否调整对比度、是否有拼接），而 Fig. 2B、2C、3C、3D、5A、6A、6B 共七处印迹涉及多条泳道与多次曝光。对以印迹为主要证据的论文，这一项的缺失降低了可复核性。同一节还写 "Images of the plates were also captured" 与 "Representative histograms"，说明作者保留了原始图像，只是没有公开。流式原始 fcs 文件与板读文件若一并上传，本文的可复核性会有实质提升。

### 敲低效率与效应量的报告粒度不足

Fig. 6A 与 6B 只展示 shCCND1 与 shc‑Myc 的印迹，没有对应的定量柱状图；Fig. 2B 的敲低效率有定量（"reduced by ~80%"），Fig. 6 没有。Fig. 6C 与 6D 的 CCK-8 只给相对增殖，没有给绝对细胞数或倍增时间。Fig. 3A 与 3B 的实时 PCR 给的是相对表达，但没有给每个样本的 Ct 值与内参稳定性检验。作者在 Fig. 2 中给出的 "n=3‑5 independent experiments" 与其余面板的 "n=3" 也不统一，未说明为何不同面板的重复次数不同。更值得补的是 Fig. 4A 的原始曲线：IC50 由非线性回归拟合，但文中既未附拟合曲线也未附残差，读者只能接受三个两位数的小数点后两位，而无从判断这些点是否落在曲线的陡峭段上。三个 IC50 精确到小数点后两位，与其来源（三到五次独立实验的均值拟合）所支持的精度并不匹配。

### 无法核实（需补充材料）

培养箱的实际气体组成；裂解液抑制剂的真实浓度；sorafenib 联合实验是否存在；四株细胞的 STR 图谱与支原体检测记录；免疫印迹的未裁剪原图与图像处理声明——所据文本均未提供，本批判无法核实。

## 版本与同行评审状态

元数据没有 peer_reviewed 字段，本文是否经过同行评审不能当作来自元数据的事实。所据文本是出版方 PDF 的抽取形态，保留了期刊版式痕迹（页眉 "ONCOLOGY REPORTS 41: 143‑153, 2019"、页眉第二行 "JIN et al: LRH-1 DECREASES HEPATOBLASTOMA PROLIFERATION"、页码 143 至 153、篇末 CC BY-NC-ND 4.0 声明），结构为：Abstract、Introduction、Materials and methods（含 Statistical analysis）、Results 六个小节、Discussion、Acknowledgements、Funding、Availability of data and materials、Authors' contributions、Ethics approval and consent to participate、Patient consent for publication、Competing interests、29 条参考文献。可确认的稿件信息只有时间线 "Received March 26, 2018; Accepted September 7, 2018"，从投稿到接受约五个半月；文本中没有 "Reviewed by"、没有评审人姓名、没有评审报告，也没有致谢审稿人的段落。Spandidos 出版社在 2019 年不随文公开评审材料，因此评审形式无法确认。文中没有预印本平台标识，也没有勘误、更正或撤稿声明；是否存在预印本版本或后续更正，本批判无法确认。另可确认的是本文的通讯作者单位在贝勒医学院／德州儿童医院，北京大学医学部为第五署名单位，署名结构本身不影响上述判断。

DeepSeek
