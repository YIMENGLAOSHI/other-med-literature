# Hspb1 在帕金森病铁死亡中的双相作用（*Theranostics*，2024）
证据基础：全文（*Theranostics*，2024；DOI: 10.7150/thno.98457）

## 第三遍：写作、报告规范与可复现性

### 摘要与讨论对同一结论给出相反的力度

这是全文最需要编辑处理的一处。讨论写细胞外 Hspb1 “possibly diminishing its role as a primary contributor to cell death in the SNc of PD animal models or patients”，而摘要写 “Hspb1 released from ruptured cells can trigger secondary cell death in neighboring cells, exacerbating neuroinflammatory responses”，结论段再写 “ultimately contributes to neurodegeneration and inflammation when overexpressed”。三处对同一件事使用了“可能削弱”“能够触发”“最终导致”三种力度。读者只读摘要与结论，得到的是一个已经确立的双相模型；读完全文，会发现第二相在体内证据上是被作者自己打折的。

### 统计方法在不同图注之间来回换

方法节只写 “t test or one-way ANOVA with TUKEY post hoc tests”，具体用哪个由各图注决定，而图注的选择并不一致：Fig 2B–2C（杆测试、转棒，四组）用 t 检验，Fig 2G–2I（DAT/TH 免疫印迹，同样多组）用 one-way ANOVA 加 Tukey；Fig 3F–3I 用 t 检验，Fig 3J 改用 one-way ANOVA 加 Tukey——而 3J 的设计是 2×2（野生型与 Nrf2−/− × 有无 CFA），要回答的是“CFA 的升幅是否依赖 Nrf2”，这属于交互效应，单因素方差分析加两两比较给不出这个问题的答案；Fig 6C 是一段 48 小时内多个时间点的两组时间序列，用逐点 t 检验，未做重复测量或时间×组别交互。同一篇里同类数据结构用了三套不同检验，读者无法建立统一的判断标准。

### 正文引用了一张不含该数据的图

正文写 “These KO cells, along with WT cells, were treated with 100 µM CFA and exposed to a range of MPP+ concentrations (0 to 600 µM). We observed that the protective effects of CFA were reduced in the absence of Nrf2 and Hspb1 (Figure 5G)”。而 Fig 5G 的图注是 “Gene editing diagram of the Hspb1-KO and Nrf2-KO SH-SY5Y cell lines using CRISPR/Cas9 system. The cytoprotective effects of CFA against different concentrations of MPP+ were not observed in Hspb1-KO and Nrf2-KO SH-SY5Y cell lines”——一半是示意图，一半是被塞进同一句的结论，真正的浓度-反应数据在全文中找不到对应面板。这是引用与被引对象错位，不是排版小疵：读者按图号去核对时会发现核不了。

### 方法节有一整段重复，还有一节标题与内容不符

“Measurement of mitochondrial function, ferroptosis-related peroxidation and labile iron in vitro” 一节里，C11-BODIPY 与 MitoPeDPP 的段落写了两遍，后一遍几乎是前一遍的复述（连 “washed twice post-harvesting” 这类细节都一样），中间没有新增信息。另一节标题写作 “Whole-genome sequencing analysis”，内容全部是 RNA-seq 建库与测序。这两处都指向同一个问题：Methods 没有经过一次通读。

### 报告规范：ARRIVE 的关键项缺失

动物部分写了品系、周龄、体重、麻醉与灌注，也写了“尽量减少动物数量与痛苦”的原则性表述，但缺 ARRIVE 明确要求的几项：样本量估算依据、纳入与排除标准、每组实际进入分析的动物数、中途死亡或剔除的记录、 humane endpoint 的具体标准、“尽量减少”到底减到多少只。性别只写 “male mice”，没有说明为何只用雄性。毒理与给药部分给了 MPTP 的配制与 CFA 的剂量梯度（0.1、1、10、20、50 mg/kg），但没有给注射体积与溶剂对照组的完整描述（正文只说 CFA 溶于 DMSO，Fig 2A 提到 DMSO 作为载体，MPTP 组的载体写作 0.9% 盐水，两条载体轴并行，四臂设计是否齐全需要读者自己拼）。

### 一个需要核对的称量数字

“male mice (8 weeks old, 24 ± 0.3 g)” 这一句里的离散度对 8 周龄雄性 C57BL/6 而言异常小。若这是标准差，说明样本高度同质（可能只用了同笼同批动物）；若实际是标准误，则真实标准差约为其若干倍。两种读法对“随机化是否有效”“组间基线是否可比”的判断不同，作者应标明是 SD 还是 SEM，以及 n 是多少。

### 数据可得性只有一个“按请求提供”

本文用了三个公共数据集（GSE178265、GSE157783、GSE166790），这部分可核查；但本文自己产生的黑质 RNA-seq（盐水、MPTP、MPTP+CFA 三组）没有任何登录号，iPSC 分化与 CRISPR 克隆的原始数据、上清的蛋白质谱（若做过）也没有。文末写 “The raw data supporting the findings of this study are available from the corresponding author on reasonable request”，对一个以转录组为核心证据之一的研究，这不够——至少应把 RNA-seq 的原始读段与计数矩阵存入 GEO 或 SRA。

### 引用与文本边界

抽取出的文本中 “References” 一节为空，参考文献无法逐条核对（属抽取结果，不是作者问题，但限制了本次核查的范围）。正文对 “Hspb1” 与 “HSPB1”、“Hspb1” 与 “p-Hspb1” 的大小写与修饰状态时有混用，讨论中 “the in vitro experiments have shown that cellular resistance to oxidative stress is more significantly compromised by Hspb1 deletion than by Nrf2 deletion” 一句没有给出对应的定量比较（哪张图、差多少）。

### 无法核实（需补充材料）

各组动物数与剔除记录；MPTP 的真实剂量与四臂设计的完整构成；RNA-seq 的登录号与分析流程；Fig 5G 对应的浓度-反应原始数据；Fig 6C 时间序列的统计模型；iPSC 分化的批次数；CRISPR 克隆的鉴定资料；HMC3 的培养与鉴定；上清中 Hspb1 的定量与清除实验——正文与可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

本文在元数据中没有 peer_reviewed 记录，正文也没有评审历史、审稿人报告或主编信息；所据文本为 PMC/Europe PMC 的 JATS 全文，含完整 Materials and methods、Results、Discussion、Author contributions 与 Data and materials availability，版式上属出版版本，不是接收稿。正文末尾没有出版日期，元数据头把年份记为 2024，二者不冲突但也无法互相印证。期刊的同行评审类型在正文中未声明，本批判无法核实。正文未见预印本声明，也未见勘误、更正或版本更新记录。

DeepSeek
