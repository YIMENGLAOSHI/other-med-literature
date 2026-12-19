# βAR–mTOR–lipin1 通路介导 PKA-RIIβ 缺失诱导的脂肪褐变（*Theranostics*，2024）
证据基础：全文（*Theranostics*，2024；DOI: 10.7150/thno.97046）

## 第三遍：报告规范、可得性与写作

### 组学数据没有登录号

这是本文最容易被忽略、也最影响复现的一条。全文做了 iWAT 的转录组测序（Figure 2A、Figure 6D 的火山图、Figure 6B–6C 的 GO/KEGG），但文末没有 Data availability 一节，也没有任何 GEO、SRA 或 ArrayExpress 编号。唯一的材料线索是"full immunoblots relating to Figure 1-6 are available in Figures S6-S7"，即只公开了免疫印迹全图。对一份以"转录组筛选出 mTOR 与 lipin1"为起点的机制研究，counts 矩阵与差异表达表不公开，等于把最关键的一步留在了作者手里。补充材料段落本身也出现了异常：该节正文之后直接接上了"The genetics of obesity: from discovery to biology""Obesity therapy: altering the energy intake-and-expenditure balance sheet"等参考文献标题，说明排版或 XML 结构在制作环节被破坏，读者难以确认补充文件清单的真实内容。

### ARRIVE 要素大面积缺位

动物实验部分交代了品系来源、饲养温度（22–24 °C 或 30±1 °C）、光照周期、笼养密度（2–5 只/笼）与饲料货号，这些是可复现的骨架。缺的是：随机化（文中明说"assignment of animals to specific experimental groups was carried out based on their respective genotypes"，即按基因型分配，但同基因型内如何分到不同处理组没有说明）、盲法（脂肪细胞面积由 ImageJ 半自动勾画，未提盲法）、样本量依据（n=3 至 n=10 之间大幅跳动，无效能计算）、排除标准（有无剔除、剔除理由均未报告）。"efforts were made to minimize the quantity of animals used"是一句无法核查的套话。

### 伦理与知情同意：这一块报告完整

动物方案号 LA2019340（北京大学医学部实验动物管理委员会），人体方案号 2019PHB205-01（北京大学人民医院伦理委员会），并写明"informed consent was obtained from all patients or their parents/ guardians"、数据匿名化处理。与同批许多论文相比，这一项是达标甚至偏好的。稍微遗憾的是没有说明 47 例受试者的招募起止时间、连续入组还是便利抽样，也没有给出肥胖组与非肥胖组的年龄、性别构成表（正文只说"matching age and sex"）。

### 图表信息量与统计报告不匹配

图注普遍写得详细：给了示意图（A 面板多为实验流程）、染色方法、比例尺（20 μm）、每组 n 与所用检验。这是优点。但统计报告中只有星号，没有精确 P、没有效应量、没有置信区间；而 Methods 声称"for each figure, the sample sizes (n), the specific statistical tests employed, and the corresponding p-values were provided in the respective figure legend"——实际图注给的 P 值只有"*P<0.05"这一档，与这句承诺不符。另外多处图注用"n = 6"却不说明是 mice 还是 wells，只有 Figure 8 系列明确写了 wells。

### 术语与缩写的一致性

RIIβ-/-、RIIβ-KO、RIIβ 缺陷三种写法交替出现；"PKA-RIIβ"在标题、小标题与正文中指向同一对象，但有时指蛋白亚基、有时指基因型，读者需自行判断。DIO（diet-induced obesity）、EE、SNS、iWAT/eWAT 等缩写首次出现时给了全称，这一点合格。Figure 6 一段里"GO (gene ontogeny)"应为 gene ontology，属笔误。

### 结构与论证节奏

引言从肥胖流行病学写到 βAR 与 SNS，再收到"外周机制未明"，铺垫偏长（约五段），真正的研究问题在第四段末尾才出现。结果九节按"表型→交感→去神经→β3AR→DIO→组学→AAV 敲低→体外验证→人群相关性"排列，每一节标题就是一句结论，便于快速抓取。讨论把大量篇幅用于复述他人工作（mTOR 与 lipin1 的既有认识各占一段），自己的数据解释反而压缩在后半段，导致"为什么 Figure 8F 与 Figure S5 方向相反"这类必须回答的问题没有位置展开。

### 一处方法学写作上的含混

"Statistical Analysis: Data collected were subjected to statistical analysis to compare differences in adipocyte size across experimental groups."这句出现在 H&E 染色方法里，却没有说用什么检验、以什么为单位（每只动物的均值，还是每个细胞的面积）。脂肪细胞大小分布是右偏的，按细胞计数会因细胞数巨大而把任何微小差异做成显著；按动物均值则 n 很小。这一句的空转，使 Figure 3B、4C、5B、7C 的"cell size profiling"无法被独立复核。

## 版本与同行评审状态

本文本来自 PMC 全文 HTML，对应 *Theranostics* 2024 年第 14 卷第 13 期（卷期依 Crossref 记录，档案元数据的年份字段为空）。HTML 版含正文、图注、Methods 与补充材料标题列表，不含投稿日期、修回轮次或审稿意见；本文的评审历史无法核实。是否为预印本、是否发布过 Correction 或撤稿声明，无法核实。期刊分区与影响因子无法核实。补充图 S1–S7 与表 S1–S2 的具体内容不在本批判可读范围，凡依赖其细节的判断均标注为无法核实；尤其 Figure S5（公共数据集中 mTOR/lipin1 与 BMI 的正相关）的原始数据集与分析脚本，无法核实。

DeepSeek
