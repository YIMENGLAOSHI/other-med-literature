# 视觉环路激活调控类淋巴系统改善阿尔茨海默病小鼠模型的记忆损害与淡漠（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-024-55678-w）

## 第三遍：写作、报告规范与可复现性

### 报告规范的整体完成度较高，缺的是动物实验的关键条目
文末给出 "Nature Portfolio Reporting Summary" 链接，数据可得性写明 "All data generated in this study are provided in the Source Data"，脂质组学存入 OMIX（accession OMIX008180），抗体全部给到货号与稀释度（c-FOS CST 2250、1:750；Aβ 6E10 BioLegend 803001、1:2000；GFAP ab4674、S100β ab52642、AQP4 AB3594、IBA1 019-19741、CD68 MCA1957GA、LYVE1 ab14917），立体定位坐标与病毒滴度也一应俱全（如 AAV1-hSyn-NLS-Cre BC-0159、1.02E+13 v.g./mL；AAV8-hSyn-DIO-hM4Di-mCherry PT-0020、5.31E+12 v.g./mL）。缺的是 ARRIVE 式条目：没有样本量估算依据，没有随机化的具体方法（只写 "randomly assigned"），没有说明行为学以外的终点是否盲法，也没有报告每组的动物流失。对以行为学为主要终点的研究，ARRIVE 2.0 的这几条不是形式要求：样本量依据决定"阴性结果"能否被解释为等价，随机化方法与盲法范围决定效应量是否被高估。

### 统计段落有一处语义含混，与图注口径不完全对应
Statistical analyses 写 "For the analysis of MRI data, two-way ANOVA with Tukey's post hoc test was used to compare main column effect"。"main column effect" 不是标准表述，读者无法判断比较的是组别主效应、序列主效应还是交互；考虑到 Fig 5g 是 12 个序列的重复测量、每组 n = 4，模型是否含重复测量结构直接决定 P 值。同一段写多组比较用 "Tukey's or Fisher's LSD"，而图注逐图只写其中之一，两处口径需要统一。若模型确为两因素重复测量，应写明因素（组别、序列）与是否含交互，并报告球形性校正。图注中 "two-way ANOVA (g) followed by Tukey's post hoc tests" 的写法也应与正文统一，避免读者以为两者是不同的分析。

### 光剂量报告完整，但几何与均匀性缺席
光参数（472 nm、12.5 ms 亮/灭、0.03 mW/cm²、160–180 lux、1 h/天 × 14 天、笼顶安装）足以让他人复现大致条件，这是本文最值得肯定的一处。缺的是三条：光谱半宽（FWHM）未给，因而无法判断短波长成分；笼内照度均匀性未测（25 × 20 × 25 cm 的笼子顶部单点安装，边缘与中心的照度差可能很大，而小鼠可在笼内自由移动）；"160~180 lux" 与 "0.03 mW/cm²" 两种单位并列给出，却未说明测量仪器、探头位置与换算依据。对照组"待在同样笼内不接受蓝光"的环境照度只写 "~50 lux"，未给实测。这三条都可在一页补充材料里补齐，补齐后"低强度"这一主张才有可比的物理基础。

### 一个伦理批号覆盖了全部程序，程序本身跨度过大
Animals 写 "All animal procedures were approved by the Institutional Animal Care and Use Committee of the Sun Yat-sen University (approval number: SYSU-IACUC-2022-001564)"。这一批号要覆盖：4 月龄与 14 月龄两批 5xFAD 及野生型、颈部切开与 cisterna magna 注射、电凝消融淋巴管、立体定位双侧病毒注射（vLGN/IGL 与 Re 各若干坐标）、每日腹腔给药（TGN020 与 C21）、9.4 T MRI 麻醉，以及 280 µm 脑片电生理。批号只有一个，文中未说明是否另有点对点补充审批；对涉及多类手术与两种麻醉方案的研究，读者难以核对每一程序是否都在批准范围内。相对清楚的是动物来源与饲养条件（JAX 034840、B6/SJL 背景、回交逾 10 代至 C57BL/6 J、SPF、23 ± 2 °C、50–60% 湿度、12 h 明暗），这部分写法可作为同文的正面例子。

### 术语与文字层面的粗糙处
章节标题 "Blue light treatment enhances motivative behaviors and glymphatic drainage in 14-month-old 5xFAD mice" 中的 "motivative" 不是规范英文（应为 motivational）；正文反复使用 "motivation loss-like symptoms"、"apathy-like behaviors"，把人类的临床构念直接套到小鼠的探索行为上，而没有在该段说明"淡漠"在本研究中的操作定义（是探索时间、进臂数，还是对社会刺激的偏好）。脂质组学一节写 "The pie chat represents the proportion of differentially expressed lipids"，"chat" 应为 "chart"。图注中 n 的写法也为读者增加了负担，例如 "n = 12, 7, 8 of mPFC, ACC, CA1, DG, Re, VTA, LS, PVT, S1, VC, Pir, and PAG; n = 12, 6, 8 of RS, CA3, and SPa; ... n = 10, 4, 8 of VLPO"，十二个脑区共用一组 n、另三个脑区另一组 n，读者无法确认每个脑区各自的动物数。这类图注在投稿阶段只需重排一次，却直接影响读者对"哪些脑区被改变"的判断。

### 数据与代码的边界
Source Data 与 OMIX 覆盖了图表数值与脂质组学原始数据，抗体、病毒、药物货号齐全，MRI 参数（TR 30 ms、TE 8 ms、翻转角 20°、FOV 16 × 16 × 16 mm、矩阵 128 × 128 × 64、12 个序列、每个 272.64 s）完整到可复算。未提供的是图像分析脚本（ImageJ 宏）、AQP4 极性计算的原始线剖面数据、以及行为学视频的追踪参数设置；"Ten vessels of 6 µm wide" 这一抽样规则若没有脚本与原始剖面，第三方无法重建极性指数。若能一并公开行为学原始轨迹与 MRI 的逐序列 ROI 强度，本文的可复现性会从"数据可得"提升到"结果可重算"。

## 版本与同行评审状态

所据文本为 Nature Portfolio 出版版 PDF，标注 2024 年 4 月 13 日收稿、12 月 20 日接受、2025 年 1 月 2 日在线发表，卷 16 文章号 63，含完整 Methods、Reporting Summary 链接与参考文献。版式内没有版本号，也没有勘误或更正声明；与部分同刊论文不同，所据文本未包含"Peer review information"段落，因此本批判无法确认审稿人身份是否公开、评审报告是否随文发布，也无法比较接收稿与定稿的差异。写作与报告层面的判断只能按"已发表版本"对待。

DeepSeek
