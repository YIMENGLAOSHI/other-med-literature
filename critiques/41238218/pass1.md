# 肿瘤相关巨噬细胞介导实体瘤对溶瘤病毒 M1 的耐药（*Journal for Immunotherapy of Cancer*，2025）
证据基础：全文（*Journal for Immunotherapy of Cancer*，2025；DOI: 10.1136/jitc-2025-012858，PMC 正文 HTML）

## 第一遍：研究方法与统计

### "强相关"建立在四个模型、四个点上

摘要的 Results 写 "TAMs infiltration was positively correlated with resistance to OVM across tumor models"，"WHAT THIS STUDY ADDS" 一栏进一步写 "This study identifies a strong correlation between TAMs infiltration and resistance to OVM therapy across multiple tumor models"。

支撑这句话的是四个同系模型：MC38 结直肠癌、KPC1199 胰腺癌、RM1 前列腺癌、B16F10 黑色素瘤。四个模型各提供一个"TAM 浸润比例"与一个"对 OVM 的应答程度"，合计四个点。在四个点上做相关，相关系数的置信区间几乎覆盖整个 −1 到 1；而"strong"这个词在这个规模上无法由数据支撑。

更实际的问题是这四个点的构成。四个模型在免疫原性、生长速度、MHC 表达与基线巨噬细胞含量上都差异很大（B16F10 是典型的"冷"瘤，MC38 是"热"瘤），它们之间的差异可以被任何一个混杂变量解释——包括肿瘤生长速度本身。生长快的瘤在固定时间点取材时体积更大，坏死更多，巨噬细胞浸润本来就更明显。作者没有把肿瘤体积或坏死比例作为协变量，也没有在更多模型上扩展这个相关。

### 把 TAM 清除后的瘤内病毒载量升高，直接归因于"瘤内屏障被移除"

主要干预是两种 TAM 清除工具：静脉注射氯膦酸盐脂质体（"200 µL of control liposomes or clodronate liposomes were injected via the tail vein, administered once every 3 days for a total of four times"）与 CSF1R 抗体（"300 µg/mice, Bio X Cell … every other day; for the first day, mice were injected 1 mg"）。读数是瘤内病毒 RNA 拷贝数（"2 hours, 50 hours, 96 hours, and 144 hours after OVM was given via the tail vein"）。

问题在于这两种工具的作用范围都不限于肿瘤。静脉注射的氯膦酸盐脂质体首先被肝与脾的巨噬细胞摄取，而肝脏 Kupffer 细胞正是静脉给药病毒最主要的清除细胞之一；CSF1R 抗体则同时清除循环单核细胞与组织驻留巨噬细胞。因此，清除 TAM 之后瘤内病毒载量升高，至少有两条通路：肿瘤内吞噬细胞对病毒的截留减少（作者的解释），或全身清除减少导致血中病毒暴露升高、进入肿瘤的病毒总量增加（未被检验）。

区分这两者的读数很直接：血浆病毒滴度的时间曲线、肝脾内的病毒载量与 Kupffer 细胞数量。本文一项都没有测。在缺少这些读数的情况下，"TAM 在瘤内限制病毒持久性"这一机制叙述与"清除工具降低了全身清除"这一替代解释，在现有数据上无法分开。这一缺口同时影响后面所有关于"病毒持久性"的结论。

### 统计节把全部细节下放给图注，而图注的体例不统一

Methods 的 "Statistical analysis" 一节只有一段，原文关键句是 "All statistical analyses were performed with GraphPad Prism V.9.0. All statistical methods and sample sizes are exhibited in the corresponding figure legend. There were no statistical methods used to predetermine the sample size and no generated data excluded. Data were analyzed by Student's t-test, one-way analysis of variance (ANOVA), and two-way ANOVA…"。

"没有用统计方法预设样本量、没有剔除数据"这两句是诚实的自我披露，值得肯定——多数论文不会写这一句。但它同时意味着每组 5 只左右的分组规模是经验性的，而本文的核心结局包含肿瘤生长曲线（重复测量）与 Kaplan-Meier 生存（时间-事件），这两类结局对样本量最敏感。

图注一侧，n 的标注方式不统一。例如 figure 2 的 "Mice administration pattern for CD8α-Ab treatment (n=5)" 把 n 写在给药示意图上，而不是写在呈现数据的统计图上；同一张图的肿瘤生长与生存曲线（E–G、H–J、M–O）的 n 需要读者到别处去找。对一个把"n 与检验全放图注"作为统计策略的论文，图注本身的规范化程度直接决定了统计信息的可读性。

### 亚型归属与检测手段之间缺一环

全文出现 "M1-like" 达二十七次，结论段明确写 "TAMs, particularly M1-like subsets, play a critical role in mediating resistance"。但正文中可检索到的巨噬细胞亚型标志物只有 CD206（M2 型标志），没有 CD86、iNOS 或 MHC-II 的报告。

这意味着"M1-like"的界定方式在正文中不可见：它可能来自 figure 3 的 CyTOF 聚类（该图的图注写 "t-SNE plot of CD45+ immune cells"、"Heatmap of normalized marker expression for each cell clusters"，但未列出用于定义 M1/M2 的具体标志物组合），也可能来自转录组的基因集打分。无论哪种，读者都无法判断这个亚型判断是基于蛋白标志物还是基于转录本推断。

这一环之所以重要，是因为结论本身与领域常识相反。M1 型巨噬细胞通常被视为抗肿瘤、促炎的一群，而本文认为恰恰是 M1-like 亚群在介导耐药（作者的机制解释是它们释放 TNF-α 等抗病毒因子、限制病毒持久性）。这个反直觉的结论如果要成立，需要一个可核查的亚型定义与一套亚型特异的干预——而全文的两种清除工具（氯膦酸盐、CSF1R 抗体）都是清除全部巨噬细胞，没有做过 M1 亚群选择性清除或 M2 亚群保留的实验。

### 盲法与随机化做到了，这一点应当记下

值得肯定的地方有两处，都是报告规范上的加分。随机化："After MC38-derived tumor volumes reached 50–100 mm³, mice were randomly grouped"；盲法："Tumor measurements were performed by researchers blinded to the group allocations"。肿瘤体积测量是本文最主要的疗效读数，明确写出手法盲法，在本批论文里属于少数。

人道终点也写清楚了："Mice were sacrificed when their tumor's longest diameter was over 2 cm, and their survival was recorded"——把生存分析的终点定义落到了具体阈值上，这在肿瘤生长曲线与生存曲线并存的论文里是必要的。

### 无法核实（需补充材料）

四个模型各自的 TAM 比例与疗效数据点、相关系数与 P 值；各组 n 的具体数值与图注对应关系；血浆病毒滴度与肝脾病毒载量；Kupffer 细胞数量与功能；M1-like 与 M2-like 的界定标志物组合（CyTOF panel 或基因集）；是否有亚群选择性清除实验；转录组测序的样本数与差异分析阈值；SRA 数据的受限访问是否影响复算；OVM 的给药剂量与疗程在各图中的一致性。以上在正文与可见图注中均未给出，本批判无法核实。

DeepSeek
