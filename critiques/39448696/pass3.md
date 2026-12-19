# 右心室流出道形态学表型与心血管结局及早死相关（*Scientific reports*，2024）
证据基础：全文（*Scientific reports*，2024；DOI: 10.1038/s41598-024-77023-3，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要把标准化系数当成年份差来写

摘要在描述 tS 与早死的关系时写"tS ≥ 3.0 mm was associated with premature death in disease-dominant death (β=-0.16, 95%CI: -0.20 to -0.11, p < 0.001) and SCD (β=-0.15, 95%CI: -0.21 to -0.10, p < 0.001)"。β 是标准化回归系数，无量纲，读者读不出"早死多少年"。真正的年数差在 Table 4 与正文里：B=−4.587，"the age at death in cases with tS ≥ 3.0 mm was 4.6y younger"。摘要选了信息量更低的那个统计量，同时又在同一段的其他位置用"OR"与"%"混合表述，三种量纲（β、OR、%）交替出现而无一句换算说明。这种混排会让转引者把 β=−0.16 误读成"减少 0.16 年"。

### 两套年份分组互相穿插，读者难以对齐

Table 1 按"2017–2020 (n = 1305)"与"2021–2023 (n = 1065)"分组，而 machine learning 一节按"cases collected in 2017–2021 were selected as internal dataset"（1,716 例）与"cases collected in 2022–2023 were used as a test set"（654 例）分组。同一批 2370 例被两套边界切开：一套以 2021 年为界，一套把 2021 年拆给了内部数据集。1305+411=1716、654+411=1065 可以对上，但正文从未说明 411 这个数，读者要自己反推才能明白两套分组的关系。此外，stage one 与 stage two 的定义在 Results 与 Methods 里也各说一次（"stage-one study"、"stage-two study"、"internal dataset"、"test set"），四个名称指代三个不同的样本集合。

### 基线数字与分组之和有一处需要交代

正文写"A total of 2,370 cases were reviewed (1,759 men ...), 1,746 of which (73.7%) were classified as diseases-dominant death and 613 (25.9%) were violence-dominant death"。1746+613=2359，与 2370 差 11 例。Table 1 的脚注给出了解释："The cause of death in 11 decedents was undetermined due to incomplete information in 2370 cases"。解释是有的，但正文没有把这 11 例写进那句话里，读者若只看正文会以为有 11 例凭空消失；同一脚注还把 1305 例中的 8 例与 1065 例中的 3 例分别列出，两处小计与 11 相加正好对上，说明作者是清楚的，只是没在正文交代。

### 图与图注：信息量大而标注不足

Fig. 1 的图注实际上是缩略语表（"CAS = coronary atherosclerosis; CM = cardiomyopathies ..."），只有第一句 Flowchart of the study design and cases selection. It says "2370 cases were reviewed and analyzed"，没有给出各阶段排除的人数，也没有给出 stage one 与 stage two 的样本流。Fig. 2 的图注写"N = 15 (CAS) and 15 (non-CAS)"与"Scale bar: 50 μm"，这一处是规范的；但五个取材部位的名称在正文与图注中不一致（"anterior septum, middle septum, posterior septum"对"RVOT posterior septum"），且没有说明每个部位取了几张切片、每张切片取几个视野。Fig. 3 的图注把十二个面板（A–L）压成一段，A、B 面板描述 LASSO 的路径与系数，却没有给出被选中的 6 个变量的系数值；C–E 的 ROC 曲线未标各模型的颜色对应；F–H 的校准曲线未给校准斜率。列线图（Fig. 3L）既然要用于临床，系数就必须以表格形式给出，现在只能从图上量。

### 测量定义被放进补充材料，正文无法自证

"Gross examination and tissue processing"一节写"six morphological characteristics of RVOT were measured in 1,305 hearts collected in between 2017 and 2020, including pSBV, pSPV and pMV, iSCPV, tS and tF (Fig. 4B) (details in Supplemental Method 1)"。六个指标每一个都是本文的核心变量，其操作定义（pSBV 在哪个平面、用什么工具、沿心内膜还是心外膜、固定前后）全部不在正文。图 4B 只用彩色虚线标出位置，"tS (wathet dash line)"里的 wathet 也不是颜色名（疑为 wathet blue 的残留）。审稿与复核都需要这些定义，而它们在 PMC 正文 HTML 中不可读。

### 排除标准列了四条，却没有一条的排除人数

方法给出四条排除标准："(1) under 16 years old, (2) with a medical history of pulmonary valve surgeries or heart transplants, (3) diagnosed with pulmonary hypertension or other diseases that could cause pulmonary hypertension, or presenting pathological changes of pulmonary hypertension (mainly pulmonary vascular fibrosis), and (4) without postmortem reports"。四条都写得具体，但全文没有给出任何一条排除了多少人，也没有给出同期尸检总数。Fig. 1 的图注只写"2370 cases were reviewed and analyzed"，等于把"从多少例中筛出 2370 例"这一最关键的分母留在了图外。STROBE 式的样本流（筛查数—各步排除数—分析数）在本文完全缺失，读者无法判断第三条排除（肺动脉高压相关病变）是否系统性地剔除了 RVOT 扩大最明显的那批人——而这恰是本文暴露的核心变异来源。

### 术语、语法与体例

多处需要编辑处理："The criteria of patients referred for autopsy was unknown or disputed cause of death"（主谓不一致，且句意应是"送检原因"）；"comprehensive and direct observations ... remain lacked"（remain lacking）；"The histological structure of RVOT is interspersed with heterogeneous distribution of fibrous and fat tissue ... which could render RVOT more vulnerable to myofiber disarray.."（句末双句点）；"A patient was given a point for each included variable"（在列线图说明里突然改用"A patient"，与前文的病例系列叙述脱节）；"Epidemical information"（应为 epidemiological）；"we’ve come out an imaging method"（口语化）。缩写首次出现处的处理也不统一：pSBV 在摘要里给了全称，pSPV、pMV、iSCPV、tF 只在 Fig. 1 图注里给，正文首次使用时不解释。

### 数据可得性、代码与伦理

数据可得性只有"The datasets used and/or analyzed during the current study are available from the corresponding author on reasonable request"，没有去标识化的个体数据，也没有建模代码；对一个以机器学习为核心方法之一的论文，随机种子、划分方式、超参数搜索范围都未给出，第三方无法复现 0.763 这个 AUC。伦理写"The Medical Ethics Committee of Sun Yat-sen university approved this study (Approval No. 2018-006) and waived the requirement for written informed consent"，并说明家属同意使用遗体组织与病历；但纳入年份是"January 2017 to December 2023"，2017 年的病例早于 2018 年的批件，回顾性研究通常有追溯条款，本文没有说明。资助列了国家自然科学基金 81920108021、国家重点研发计划 2023YFC3303902 与 2023YFA1800901、广州市科技项目 202201011792，作者贡献与共同第一作者（Danmi Mao、Chao Li、Da Zheng、Kaisheng Jiang）标注清楚，利益冲突为无。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段；正文未附审稿历史、编辑姓名或评审报告，Scientific Reports 采用何种评审模式在文本中无法确认。是否存在预印本、勘误或更正，正文没有提及。可确认的是 DOI 10.1038/s41598-024-77023-3、补充材料入口"The online version contains supplementary material available at 10.1038/s41598-024-77023-3"以及共同第一作者声明；其余版本信息无法核实。

DeepSeek
