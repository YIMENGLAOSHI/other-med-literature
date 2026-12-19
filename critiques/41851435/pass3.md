# 器官转移谱刻画晚期 NSCLC 中 PD-L1 阻断的总体与部位特异性免疫相关不良事件（*npj Precision Oncology*，2026）
证据基础：全文（*npj Precision Oncology*，2026；DOI: 10.1038/s41698-026-01375-4，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 两张图的 C 与 D 面板在正文和图注里是对调的

`Fig. 2` 的图注写"Kaplan-Meier curves comparing cumulative hazard per metastatic organs among intrathoracic metastatic organs (C) and extrathoracic metastatic organs (D)"，即 C 是胸内、D 是胸外。正文却是"the cumulative risk was significantly different among extrapulmonary metastases (Fig. 2C), whereas no difference was observed among intrapulmonary metastases (Fig. 2D)"，即 C 是胸外、D 是胸内。同样的问题出现在 `Fig. 3`：正文写"liver metastasis (Fig. 3D) and adrenal metastasis (Fig. 3E)"，图注写"Kaplan-Meier analyses of adrenal insufficiency in patients with or without adrenal gland metastasis (D) and hepatitis in patients with or without liver metastasis (E)"，D 与 E 又对调。两张关键图的四个面板全部错位，而正文与摘要的结论（胸外转移有差异、胸内无差异）恰恰取决于哪一张是 C。读者若按图注阅读，会得到与摘要相反的印象。

### 摘要与正文的 P 值不是同一套

摘要写"irAEs were less frequent in patients with bone (OR = 0.52, p = 0.039) and pleural effusion metastases (OR = 0.65, p = 0.039), while more frequent in those with brain metastasis (OR = 1.96, p = 0.023)"。正文写的是：骨转移"OR, 0.52 [95% CI, 0.34–0.69]; p < 0.001"，胸腔积液"p = 0.01"，脑转移"p = 0.02"。三个 OR 完全相同，三个 P 值全部不同，而且骨转移从 p < 0.001 变成 p = 0.039，跨越了两个数量级。OR 0.52 配 95%CI 0.34–0.69 时，p 值不可能等于 0.039；这只能是摘要抄错了另一套（可能是单因素）分析的结果，但正文与摘要都没有说明。同理，摘要的"Cumulative irAEs risk differed significantly for patients with extra-thoracic (p = 0.034) but not intra-thoracic metastases (p = 0.680)"这两个数在正文里根本找不到，正文只给了"significantly different"与"no difference"的定性描述。

### 术语在同一篇里换了三套

同一个分组在摘要里叫"extra-thoracic / intra-thoracic"，在正文里叫"extrapulmonary / intrapulmonary"，在 `Fig. 2` 图注里又回到"intrathoracic / extrathoracic"。胸外（extra-thoracic）与肺外（extrapulmonary）并不等价：纵隔与胸膜属于胸内但不属于肺，胸腔积液更是液体而非脏器。本文的九类转移里同时包含"lung""pleura""pleural effusion""mediastinum"，把它们分成"胸内/胸外"与"肺内/肺外"会得到两组不同的成员，而结果的方向完全依赖分组。`Metastatic landscape and irAEs` 一节也没有给出这两组的成员清单。

### 没有报告规范声明，也没有筛选流程图

全文未声明遵循 STROBE，对预测模型更应遵循的 TRIPOD 同样没有提及，也没有附清单。`Fig. 5` 只是研究流程示意图（"Schematic diagram of the study"），不是病例筛选流程图：1403 例如何变成 708 例，OAK 与 POPLAR 各自排除了多少例、排除原因是什么，正文只给"a subset of 708 patients who received atezolizumab was included: 575 from OAK and 133 from POPLAR"，没有给对照臂人数与缺失数据情况。验证队列 516 例（358 BIRCH + 158 IMpower110）同样只给结果数，并注明"due to the data availability"，这句说明缺失并非随机，却没有任何敏感性分析。

### 伦理、资助与利益冲突的表述

`Study design` 只有一句"All patients enrolled provided signed informed consent in accordance with the protocols of the corresponding studies. Deidentified individual-participant data of these clinical trials were accessed according to Roche's policy and process for clinical study data sharing."。这是二次分析，作者既未说明本次分析是否经过本机构伦理审查（或获得豁免），也未说明数据使用协议的范围。全文没有 Funding 小节——正文从 `Author contributions` 直接到 `## Data availability`，再是 `## Competing interests`，找不到任何资助来源或资助方角色说明；考虑到数据来自 Roche 资助的试验，这一项缺失会被读者理解为回避。

### 数值全部散在散文里，没有一张主表

全文的核心结果是一串 OR 与 HR：骨转移 0.52、胸腔积液 0.65、脑转移 1.96、脑对骨 2.74、肝炎 0.55、甲减 0.27、皮疹 0.63、肺炎 3.25、肾上腺功能不全 12.71 与 15.22、眼部毒性 21.17、肾上腺转移的 HR 12.54、肝转移的肝炎 HR 1.81、结肠炎 HR 5.49、皮疹 HR 0.57。这些数字分布在 `1. Results` 的四段文字里，读者要自己拼一张表才能比较；而 `Fig. 1D`、`Fig. 3A, B` 的森林图没有给出事件数与分母。对一篇以"提供临床参考"为目标的论文，缺一张"转移部位 × irAE × 事件数/总数 × OR/HR（95%CI）× P"的主表，是可读性上最实际的损失。`Supplementary Table 1` 被用来承载两队列的基线特征，`Supplementary Tables 2–3` 承载 irAE 分级与停药，`Supplementary Table 4` 与 `6` 承载多变量结果，四张表全部在补充材料里，主文一张表也没有；读者要核对任何一个 OR，都必须同时打开三个文件。

### 把比值比写成"主要终点"

`Study design` 一节写"In this study, the irAE incidence was defined as the primary endpoint represented by odds ratio (OR), and the time to irAEs was the co-primary endpoint represented by hazard ratio (HR)."。发生率可以作为终点，OR 与 HR 只能是效应量的度量，不能作为终点本身；把一个统计量写成 primary endpoint，会让读者无法判断"主要终点"究竟是"是否发生 irAE"还是"OR 的大小"。同一句还把"co-primary endpoint"用在时间-事件上，却没有说明两个共同主要终点如何使用 α 分配、是否需要同时显著。这类术语误用不影响数字，但影响对研究是否为"验证性"的判断：若真是预设的主要终点，就应当有样本量估算与 α 控制；本文两者都没有，实际仍属探索性分析。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，没有页码、没有期刊页眉页脚，因此无法从版式判断它是出版方定稿还是接收稿。正文没有 `Peer review` 小节，只有 `Author contributions`、`Data availability`、`Competing interests` 与参考文献，故期刊采用的评审类型（开放评审、单盲或双盲）在文本中没有任何交代。正文未见预印本、勘误或版本更新声明。元数据没有 peer_reviewed 记录；`## Data availability` 指向 Vivli 平台（Data Request ID: 10158, 11201）并声明"The authors do not have permission to share data"，说明个体数据需经第三方申请，评审文件是否公开无法核实。

DeepSeek
