# 应用改良微滴数字 PCR 在临床场景中可靠定量猴痘病毒（*Microbiology Spectrum*，2024）
证据基础：全文（*Microbiology Spectrum*，2024；DOI: 10.1128/spectrum.00018-24，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 伦理只有机构名称，没有批号，也没有知情同意

`Patients and data collection` 一节写"the study was conducted with the approval of the Ethics Committee of Guangzhou Eighth People's Hospital, Guangzhou Medical University"。这句话提供了批准机构，但没有批准号、没有批准日期；全文也没有任何关于知情同意的表述——既没有说患者签署了书面同意，也没有说伦理委员会豁免了同意。本文采集了粪便、精液、全血、肛拭子与皮损渗出物，并在患者出院后继续做随访调查（"Other clinical and tracking information was obtained directly from the patients through a survey"），这类涉及隐私与敏感行为信息的研究，知情同意的说明属于必报内容。

### 国家诊疗指南的引用位置留成了空白

同一段写"The diagnostic and discharge criteria for MPXV adhere to the guidelines outlined in the " [ Edition]" released by China"。引号里本该是文件名与版本，实际只有一个空方括号加"Edition"。参考文献第 29 条确实是"Diagnosis and treatment guidelines for mpox disease (2022 edition)"，说明作者本意要引它，但正文的占位符没有替换。这类空占位在排版阶段很容易被漏掉，却恰好出现在"诊断标准"这一最需要精确引用的位置。

### 摘要说九类标本，只列了八类，且命名前后不一

摘要写"Eighty-two MPXV samples were tested from nine different clinical specimen types, including feces, urine, pharyngeal swabs, anal swabs, saliva, herpes fluid, crust, and semen"，其后只列了八个名称。缺的是 whole blood（Table 5 里 7 份），而"herpes fluid"在正文其他位置一律写作"exudate"（Table 5 的 Skin 行是"Exudate 11"）。同一批标本在摘要里叫疱疹液、在表里叫渗出物，读者无法确认是否为同一类。Table 5 的分类维度也有内部不一致：表头是"Locations / Specimen types / Number"，Location 列出现"Upper respiratory tract""Alimentary tract""Urinary tract""Genital tract""Blood""Skin"六类，而"Blood"显然不是解剖部位而是标本性质，与其余五类不在同一层级。

### 一句"R² 中等"与一个错误的等效推断

`The optimized ddPCR method demonstrates superior sensitivity in clinical performance compared with optimized qPCR` 一节写"The data indicated a moderate goodness of fit, with an R2 value of 0.9578 and Sy.x of 0.3841"，随后写"The Bland-Altman analysis showed an acceptable agreement between the optimized ddPCR and qPCR methods, with P value > 0.05 in paired t-test"。两处都需要修正。其一，R² = 0.9578 在方法学比较里属于很好的拟合，把它称作"moderate"与数值不符（除非作者想强调的是 Sy.x，但没有展开）。其二，用配对 t 检验 P > 0.05 来论证"两法一致"，是典型的把"未能拒绝零假设"当成"证明无差异"；Bland-Altman 的判读应当基于偏倚的均值与 95% 一致性界限是否落在预设的临床可接受范围内，而不是看 t 检验的 P 值。文中没有预设这个范围，因此"acceptable agreement"没有判定标准。

### 数据处理与质控报告不足

方法给出了 DNA 提取的体积与洗脱体积（"200 µL of VTM ... eluted in 50 µL"），也给了 A260/A280 在 1.7–2.0、A260/A230 在 2.0–2.2 的范围，这两项是加分。但 ddPCR 本身的质控几乎没有：没有报告每次运行的液滴总数（accepted droplets）、没有给阳/阴性液滴的阈值设定方式、没有说每个样本做了几个技术重复（图注只写"Panels C07–E07 were duplicated samples"，即部分孔有重复）、也没有说批间是否做过一致性验证。对一个以"定量"为核心主张的方法学文章，液滴数与阈值是可比性的前提；只有部分样本做了重复，则 CV < 10% 这一结论缺少数据支撑（见第一遍）。

### 数据可得性与补充材料

`SUPPLEMENTAL MATERIAL` 只有一句指向 ASM 的 DOI 链接与一段版权声明，随后是"Please contact the corresponding author directly for reuse"。全文没有 Data Availability 段落，也没有说明原始液滴读数、标准曲线数据或患者层面的标本矩阵是否公开。本文引用了 Fig. S1A、S1B、S2C 三处补充图来支撑"同一样本体积下比较""个体内持续高载量""消化道标本高浓度"三条结论，但这三张图的内容在正文中没有任何文字描述，读者只能依赖链接。对一篇方法学论文，最能复现的部分恰恰是这些原始读数。

### 语言与体例的若干具体问题

摘要的"Optimal annealing temperature of 58°C"与方法的"annealing/extension at 58°C for 1 minute for 40 cycles"一致，但 qPCR 用 60 °C，两处温度并列时正文没有解释为何不同（这一点在第一遍已从方法学角度讨论）。文中"antiadoncus"一词（Table 2，应为 lymphadenopathy 或 adenopathy）在同一张表里与"Lymphadenopathya"并存，前者指咽部体征、后者指淋巴结，但两个词都不是标准英文，读者需要猜。"The operator conducting the experiments has extensive experience"这类表述无法核验，也不能替代盲法与重复。"5′"与"µL"在抽取文本中的写法不统一（"0.1 copies/μL"与"50 µL"混用两种微符号）。这些不改变结论，但集中出现在方法与表格里，抬高了复现的门槛。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录；所据文本为 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为出版方定稿还是接收稿。ASM 期刊通常在文末给出评审类型说明，本抽取文本中没有这一板块，因此其同行评审类型无法核实；文本中也没有审稿意见或作者答复。文中未见预印本、勘误、更正或版本更新的声明，是否存在这些记录无法核实。可确认的是：`SUPPLEMENTAL MATERIAL` 一节给出补充材料的 DOI 链接，伦理批准机构为广州医科大学附属市八医院伦理委员会（未给批号），资助与利益冲突段落未出现在本次抽取的正文中。

DeepSeek
