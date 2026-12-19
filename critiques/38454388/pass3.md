# 单髁膝关节置换术后新发深静脉血栓的流行病学与预后因素：回顾性研究（*BMC Musculoskeletal Disorders*，2024）
证据基础：全文（*BMC Musculoskeletal Disorders*，2024；DOI: 10.1186/s12891-024-07327-y，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 表号与图表顺序错位，ROC 表没有编号

`## Results` 写"Figure 2; Table 1 summarized the optimal cut-off value, area under the curve (AUC) and its corresponding 95% CI for some interested continuous variables"，但在实际排版中，Table 1 是"Variables Cut-off value AUC 95%CI P value"这张 ROC 表，而反映两组差异的表被称为 Table 2、多因素表为 Table 3。也就是说，正文用"Table 1"指代 ROC 表时，读者需要先确认这张表究竟是不是编号为 1；而在抽取文本中，这张表的上方只出现了三行无编号的标题（"Optimal cut-off value and area under the curve (AUC) of variables in ROC analysis"）。表格标题与正文交叉引用不一致，是这类回顾性研究最常见的排版缺陷之一，但它的后果是实质的：读者无法确定 Table 1 与 Table 2 哪个是基线、哪个是 ROC。

### 表头与单元格在抽取后完全粘连，图表不可读

Table 2 的表头与数据被压成一段连续文字，例如"Age > 51.5 yearGender Male FemaleOccupation Agricultural laborer Office clerkResidence, rural area 35 (100.0)6 (17.1)29 (82.9)21 (60.0)14 (40.0)16 (45.7) 310 (98.1)"，变量名、类别名与百分比连成一片，读者需要自行切分。类似的粘连在 ROC 表更严重："Intraoperative blood loss (ml)BMI (kg/m2) 10226.7 0.6360.670 0.522–0.7500.583–0.756 0.008‡0.001‡"，两个变量的名称、切点、AUC 与区间交错在一起。这种情况可能是 HTML 抽取造成的，但即便是原始 PDF，这一表头结构（把两个变量的行合并显示）也需要重新设计。对于一份以"给出精确切点"为卖点的论文，切点本身在表中无法被可靠读取，是报告层面的硬伤。

### 关键数字在三处不一致，且有一处量纲明显可疑

摘要与结果写"BMI > 26.8 kg/m2"，ROC 表与结果另一处写 26.7；随访写"12.9 ± 11.2 months"，平均住院日写"12.9 ± 4.6 days"；`## Introduction` 写"1,100,000 patients received total knee arthroplasty (TKA) in 2012, and the number of populations increased by 11% every year"，没有给国家、数据来源与年份口径，也没有说明"11%"是年增长率还是累计增长率。摘要结论写"would increase the risk of lower extremity thrombosis by 2–4 times"，而三个 OR 分别为 3.707、4.664、2.882，最大值超过 4 倍，与"2–4 倍"的上界不符。这些不一致本身都不致命，但它们全部出现在摘要与结果这类被索引、被引用的位置，读者若只读摘要，会得到与表格不完全相同的数字。

### 缺少 STROBE 声明与流程图人数

本文是回顾性队列研究，应遵循 STROBE；正文没有提到任何报告规范。更实际的是流程图：`## Patient` 写"Flow chart of patients who underwent UKA and enrolled in this study was shown in Fig. 1"，Fig. 1 的图注也只有"Flow chart of patients underwent UKA and enrolled in this study"，没有任何排除人数、排除原因或各阶段样本量。回顾性研究的第一步就是把"从多少例筛到 351 例"写清楚；缺了这一步，读者无法评估选择偏倚，也无法判断"临床资料不完整"这一排除标准排除了多少人。

### 讨论中的六分组结果是首次出现，且不在结果部分

`## Discussion` 写"According to the Chinese reference criteria, BMI was divided into six groups, namely: <18.5, underweight; 18.5–23.9, normal; 24-27.9, overweight; 28-31.9, obesity; ≥32, morbid obesity. There were 9, 15 and 9 DVTs in overweight (9/128), obesity (15/120) and morbid obesity (9/48) patients with an occurrence rata of 7.0%, 12.5% and 18.8% respectively."这一段包含三组新的发生率数据，却没有检验、没有置信区间、没有放在结果部分，也没有与模型中的 26.8 切点衔接。讨论中出现未经检验的新结果，读者无法判断这是预设分析还是事后计算，也无法判断趋势是否显著。同段的"occurrence rata"是"rate"的拼写错误。

### 缺少文内引用，参考文献只有题名

正文从引言到讨论出现大量具体数字与他人的研究结论，例如"1,100,000 patients received TKA in 2012"、"there were nearly 110 million knee osteoarthritis patients in 2016"、"Krych et al. retrospectively reviewed 12,595 consecutive knee arthroscopies"、"Jiang et al. have analyzed the risk factors ... (OR, 4.441; 95% 1.942–10.153)"、"incremental increase in BMI by 1.0 kg/m2 was associated with 4.3% increased likelihood of developing deep incisional SSI"，但全文没有任何编号或作者-年份的引用标记。文末参考文献 21 条只有题名，其中两条给出了完整作者与期刊（Kamalapathy 等、Ying 等），其余十九条只有标题。读者无法核对任何一个背景数字的出处，也无法确认 Krych 与 Jiang 的研究是否真的支持作者的表述。

### 术语、缩写与单位层面的问题

正文的缩写表把 VTE 定义为"venous thromboembolic events"，而标题与摘要用的是"venous thromboembolic events (VTEs)"，两者一致；但正文多处写"VTEs"，与"VTE"混用。单位方面，LMWH 的剂量写作"2500AXa"、"5000AXa"、"10000Axa"，既缺空格也缺单位（应为 anti-Xa IU），大小写不一致；"109/L"与"1012/L"的上标在正文中全部丢失（如"RBC (3.8–5.1*109/L)"），读者需要自行判断是 10⁹ 还是 10¹²。`## Statistical analysis` 写"whitney U-test"（缺"Mann-"）、"an acceptable fitness was enacted as P > 0.05"（enacted 应为 defined）、"founded"（应为 found）、"paly an important role"（应为 play）、"would upgrading by 4-folds"（语法错误）。这些问题的密度说明全文未经母语校对，而其中至少三处（BMI 切点、随访与住院日均值、LMWH 剂量单位）会影响数值的读取。

### 伦理与数据共享写得规范，但批号缺失

`## Ethics approval` 写"This study was performed in line with the principles of the Declaration of Helsinki. Approval was granted by the Ethics Committee of the First Hospital of Hebei Medical University"，`## Consent to participate` 与 `## Consent to publish` 均有知情同意的说明，这几项是本文报告得最完整的部分。缺的是伦理批号与批准日期；对于一篇使用 351 例病历数据、包含可识别手术日期的回顾性研究，批号是核查伦理审查范围的基本信息。`## Data availability` 写"not publicly available due to the sake of patient privacy but are available from the corresponding author on reasonable request"，措辞可以接受，但本文的分析变量（BMI、D-二聚体、出血量、手术时间）完全可以去标识化后共享，一份去标识化的数据表会显著提高本文的可用性。

### 结论段的语法与逻辑都需要重写

`## Conclusion` 全文为"In summary, this study explored the epidemiologic features of postoperative DVT and demonstrated independent risk factors in patients underwent primary UKA. Incidence of DVT in the present study was 9.9%, what's more, extensive intraoperative blood loss, advanced BMI and high level of D-dimer would increase the risk of lower extremity thrombosis by 2–4 times."两个句子：第一句"in patients underwent"缺关系代词；第二句用"what's more"这种口语连接词，且把 OR 直接表述为"增加 2–4 倍风险"。结论段没有提到单中心、回顾性、以肌间静脉血栓为主这三项限定，也没有说明这些因素尚不能构成筛查工具。对一份病例数为 351、事件数为 35 的研究，结论应当把"关联"与"预测"分开写。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，非出版方 PDF 排版版，故无页码与期刊页眉页脚，无法据版式判断是出版方定稿还是接收稿。正文未交代同行评审类型，*BMC Musculoskeletal Disorders* 通常会公开评审历史，但本文文本中没有相应声明或链接，评审方式无法核实。全文未见预印本、勘误、更正或版本更新说明。Table 2 与 ROC 表的单元格粘连、BMI 的 26.7 与 26.8、随访与住院日的两个 12.9，究竟源自原稿还是 HTML 抽取，仅凭文本无法判定，需比对出版方 PDF 与任何已发布的更正。

DeepSeek
