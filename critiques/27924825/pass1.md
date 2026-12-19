# 中药复方全局定性定量表征的整合策略：以保元汤为例（*Scientific Reports*，2016）
证据基础：全文（*Scientific Reports*，2016；DOI: 10.1038/srep38379）

## 第一遍：研究方法与统计

### 全文没有统计学说，"significantly" 却出现了

这篇文章从头到尾没有 Statistical analysis 一节，也没有任何 P 值、置信区间或假设检验，唯一的离散度指标是相对标准偏差（RSD）。但讨论中写 "the content of isoflavonoids and astragalosides in BYD was significantly greater than those in the single herbs based on direct comparison of the peak areas"，用 "significantly" 描述一个没有经过检验的峰面积比较。在分析方法学论文里，这种用法容易被读成"统计学显著"，而实际只是"看起来更高"。同一句还承认比较基础是"峰面积直接对比"，既未用内标归一，也未做基质校正。在中药分析里，"显著"若不加限定，读者会默认指统计检验；本文既没有重复样本可供检验（单味药只做了一次平行测定），也没有说明比较的是哪一个峰、在哪一个浓度下。这样的措辞在方法学论文中应当避免，或至少改成"峰面积高于"。

### 三十六个化合物的含量加在一起超过了样品本身

Table 2 以 mg/g 为单位列出 36 个成分在六个批次中的含量。把第一批的 36 个数相加，合计约 8272 mg/g，即每克冻干粉含 8.27 克这些成分；按前处理流程（0.2 g 粉末悬于十倍体积、取 500 μL 过 SPE、甲醇洗脱后定容 1 mL），浓度最多被浓缩两倍，不可能出现这种量级。表中最高的单项是甘草苷（Liquiritin）567.75 mg/g 与人参皂苷 Rb1 785.87 mg/g，单是这两项就已接近样品总质量。单位或换算系数必有一处错误，而全文没有给出任何换算说明。这类错误通常源于把"富集后溶液浓度（ng/mL）"直接除以"取样量"得到"含量（mg/g）"时漏掉了稀释倍数，或把 μg 当成 mg。无论哪种，读者都无法用这张表判断保元汤中任一成分的真实含量水平，后续以这些数值为基础的配比讨论也就失去了基准。

### 线性用 r² 表示，基质效应没有评估

方法节写 "At least six concentrations of the solution were analyzed in duplicate"，结果写 "All 36 analytes showed good linear regression (r² > 0.999) within the test ranges"。r² 只反映拟合优度，不反映回算浓度的准确度，线性范围的上、下限也没有在正文给出。更关键的是，生物样本定量必须评估基质效应（提取后加标与纯溶剂标准的响应比），本文只做了加标回收（"approximately 100% of known amounts of the analytes"），回收率上限达 108.92%，这本身就提示存在离子增强，却没有进一步用基质匹配曲线或稀释效应加以确认。方法学论文的可信度很大程度上取决于这些"不显眼"的验证项：线性、检出限、精密度都容易做好，基质效应与回算准确度才真正决定数值能否跨实验室使用。本文在这两项上留了空白，而结论却直接给出六批次的绝对含量。

### 两个非同位素内标要覆盖三十六个结构迥异的分析物

"baicalin was chosen as the internal standard (IS) for the determination of 11 flavonoids, and tenuifolin was used as the IS for 25 saponins"，两个内标都不是稳定同位素标记物，且分别要覆盖从黄酮苷到三萜皂苷的宽极性区间。内标的作用是抵消前处理损失与离子化波动，一旦内标的保留时间、极性或电离效率与分析物相差较远，校正效果会显著下降。文中没有报告每个分析物的内标响应比波动，也没有说明为何选这两个化合物（它们在保元汤中是否存在、是否与目标物共洗脱），复现者难以判断校正是否成立。更实际的一点是：36 个分析物里既有极性很强的二糖苷，也有脂溶性较强的三萜皂苷，两者在同一梯度下的电离行为差异很大，用两个内标各管一半，等于假设每一半内部的响应波动同质，这一假设文中没有检验。

### 六个"批次"是同一批药材的六次煎煮

Methods 写 "Six batches of BYD lyophilized powders were prepared using the procedure described above"，而药材 "were collected from a TCM market (Anguo, Hebei, China)"，由作者之一鉴定。也就是说，所谓六批次是同一批原料的六次平行制备，属于工艺重复，而非来源、采收期、炮制方法各异的市售批次。用这样的六个样本去支撑"quality control of TCMFs"的结论，只能说明煎煮工艺的稳定性，无法说明该方法的批间判别力——真正的批间变异恰恰被这种设计屏蔽掉了。这在中药质控研究里是一个常见的方法论陷阱：以工艺重复代替商品批次，得到的精密度看起来很漂亮，却回答不了"不同产地、不同采收期的药材能否被这套指标区分"这一质控的核心问题。

### UNIFI 的参数靠"折中"确定，验证只用了四十九个已知物

方法写 "The intensity threshold was set at 100cps as a compromise to improve the detection sensitivity while avoiding false positive detection"，质量偏差容限 "5 ppm was set as a compromise"。两个阈值都影响鉴定结果：阈值降低会增加假阳性，5 ppm 在高分辨数据里偏宽松。作者对这一点的验证方式是 "analyzing 49 authentic compounds ... All 49 reference compounds were rapidly and accurately captured by UNIFI"，即只检验了真阳性，没有报告假阳性率，也没有与人工处理的结果做对照。参数选择的合理性因此只有"能找回已知物"这一条支撑。若把阈值从 100 cps 降到 50 cps，鉴定数会上升而假阳性也会上升；作者没有给出这条权衡曲线，读者无法判断 236 这个数字对参数设置有多敏感——而这恰恰是自动化注释最需要交代的一点。

### 二百三十六个化合物里，只有四十九个有对照品

全文把 "236 compounds were identified" 当作核心成果，但分层看：49 个经对照品确证；其余依据精确质量、碎片离子与文献比对推测；其中 "Twenty of the compounds were identified as possibly new compounds"，仅凭 MS/MS 而无分离与核磁。Table 1 的部分条目甚至只给结构片段（如 "g-O-Rha-GlcA-GlcA"），并未给出化合物名称；异构体也按独立化合物计数（如 "it was identified as an isomer of Rg1"、"yunganoside I2 or licorice saponin B2"）。"236"这一数字因此混合了不同置信度的判断。对读者而言，最实用的做法是把它拆成三层：有对照品的、有完整 MS/MS 且有文献支持的、以及仅有精确质量或片段提示的。本文的表格用符号做了区分，但正文从未把这层区分带进结论，数字一旦离开表格就失去了限定。

### 无法核实（需补充材料）

Table 2 含量的换算基准与单位；线性范围上下限与回算浓度；基质效应实验；内标选择依据与响应比；六批次药材的产地、采收期与凭证标本；UNIFI 的假阳性率与人工复核结果；20 个"可能新化合物"的 MS/MS 谱与推断依据；异构体的区分依据——正文与所据文本所列补充材料（Table S1–S4）均未提供，本批判无法核实。

DeepSeek
