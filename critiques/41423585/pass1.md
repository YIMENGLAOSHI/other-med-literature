# 升高的 CD36 通过激活 Hippo-YAP 介导的失巢凋亡抵抗驱动乳腺癌淋巴结转移（*Communications Biology*，2025）
证据基础：全文（*Communications Biology*，2025；DOI: 10.1038/s42003-025-09346-4，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 157 例队列在三张子图里给出三个不同的分母

Methods 的 "Clinical specimens" 一节把队列算得很清楚："77 human breast cancer (BC) samples … at Sun Yat-sen University Cancer Center" 加 "80 cases … at The Seventh Affiliated Hospital of Sun Yat-sen University"，"In total, there were 157 cases of BC, 5 cases of adjacent tissue, and 6 cases of normal breast tissue"。Fig. 1B 的 6 + 5 + 157 与之一致，Fig. 1D 的 N0 34、N1 59、N2 40、N3 24 相加也正好 157。

问题出在另外两张子图。Fig. 1F 写 "non-metastatic specimens (n = 123) and metastatic BC specimens (n = 32)"，相加为 155，比总数少 2 例；Fig. 1G 写 "Stage Ⅰ-Ⅱ: n = 73, Stage Ⅲ-Ⅳ: n = 67"，相加为 140，比总数少 17 例。三个数字都来自同一批 157 例的组织芯片评分，却没有一处交代缺失的病例去了哪里——是分期信息不全、是远处转移状态未记录，还是单纯的分组归类漏项。

这不是可以忽略的排版差。Fig. 1F 是全文唯一直接支持"CD36 与远处转移相关"的人体证据，而远处转移正是本文用来论证 LNM 临床意义的下游终点；Fig. 1G 支撑"CD36 与临床分期相关"。分母差 2 例时，若这 2 例恰好都在高表达组且都发生了转移，组间差异的方向不变但幅度会变；分母差 17 例时，任何基于四格表的检验都可能翻转。审稿层面，至少要给出这三处分母不一致的病例清单。

### 所谓"按中位数分组"实际切出的是 68 与 89

Methods 的 "Immunohistochemistry staining" 一节写 "157 breast cancer cases were divided into 68 cases with high CD36 expression and 89 cases with low expression of CD36 according to the median score"。157 例的中位数切分只能是 78 对 79（或 79 对 78），不可能是 68 对 89。

68 与 89 是 43% 对 57%，偏离中位数切分十个百分点以上。这意味着作者实际用的不是中位数，而是一个事先设定的染色指数（SI）阈值，或者在有并列评分时把整档归入某一侧。无论哪种，Methods 的描述与实际操作不符，而这一分组直接决定了 Fig. 1H、1I 两条生存曲线的形状——分组阈值上移或下移一档，高表达组的例数与事件数都会改变，log-rank 的 P 值随之改变。全文没有报告这个阈值是多少，也没有报告分组是否在看过生存数据之后才确定。

### 生存分析只有单变量，而分期是必然存在的混杂

Fig. 1H、1I 的两条曲线是本文最接近临床价值的产出。Methods 的 "Statistical analysis" 一节写明 "Kaplan-Meier survival curves and their Log-rank statistical analysis were performed using GraphPad Prism 8"，全文没有多变量 Cox 比例风险模型，也没有对分期、分子亚型、年龄、治疗方式做任何调整。

这在本文的数据结构下是致命的，因为作者自己在同一批数据里报告了 CD36 与 N 分期（Fig. 1C–E）、远处转移（Fig. 1F）、临床分期（Fig. 1G）都相关。既然 CD36 高的病人分期也更晚，那么"CD36 高者预后差"完全可以是"分期晚者预后差"的同一句话的另一种说法。要把它拆开，必须把 CD36 与 N 分期放进同一个模型，看 CD36 的 HR 在调整后是否还显著。这一步没做，Fig. 1H、1I 就只能算相关性的可视化，不能算独立预后因素。

### 分子亚型被讨论到了，却没有进入任何模型

讨论里有一整段处理亚型问题："Studies have reported that the incidence of LNM in aggressive TNBC is lower than that in luminal BC, which was also validated in the in vitro experiments, TCGA database and scRNA-seq dataset (GSE176078)"，接着又说 "In our study, luminal T-47D cells exhibited higher CD36 expression and incidence of popliteal LNM than TNBC 231 cells"。

作者已经知道 CD36 表达与分子亚型强相关（管腔型高、三阴性低），也已经知道亚型与 LNM 发生率强相关（三阴性低）。两个已知的相关性叠加，意味着 Fig. 1C–E 里 CD36 与 N 分期的关系很可能大部分由亚型构成解释：如果 N2、N3 组里管腔型比例更高，而管腔型本身 CD36 就高，那么"CD36 随 N 分期升高"不需要任何生物学机制就能出现。全文没有报告 157 例的亚型分布，也没有做亚型分层或调整。这是本研究临床部分最需要补的一张表。

### 细胞模型的选择让"过表达/敲低"与细胞身份完全共线

Methods 的 "Cell lines and culture" 一节列了 MCF-10A、T-47D、MDA-MB-231、MCF-7、HCC1937 与 4T1，并写 "All cell lines were maintained in DMEM supplemented with 10% FBS"。这一句对 MCF-10A 是不成立的：这株正常乳腺上皮细胞需要 EGF、胰岛素、氢化可的松与霍乱毒素的无血清配方，在普通 DMEM 加 10% 胎牛血清中会迅速失去上皮表型。用这样培养的 MCF-10A 作为"正常对照"去比较 CD36 表达（Fig. S2A），比较的两端不在同一培养条件下。同一节也没有 STR 鉴定、支原体检测与传代次数的交代。

更实质的问题是设计：全文所有过表达实验都在 CD36 缺失的 MDA-MB-231 上做，所有敲低实验都在 CD36 高表达的 T-47D 上做。这本身是合理的选择（避免在已高表达的细胞里再叠加），但它使"CD36 剂量"与"细胞系身份"完全共线——任何 231 与 231-CD36 之间的差异，都无法与这两株细胞在遗传背景、亚型、增殖速度上的固有差异分开。作者用了 EGFP 空载体对照来对冲转染本身的影响，这一点做得对；但对冲不了细胞系身份。真正能拆开的是在同一株细胞里做双向操作（例如在 T-47D 里过表达、在 231 里敲低后再回补），本文没有做。

### 棕榈酸的处理条件缺少赋形剂说明，浓度也未与生理暴露对接

所有离体实验的关键刺激是 "palmitic acid (PA, 800 μm)"，Fig. 3B、Fig. 4 与 Fig. 5G 都用这个浓度。Methods 的 "Detection of mitochondrial membrane potential" 只写 "5 × 10⁵ BC cells treated with suspended palmitic acid (PA, 800 μm) conditions for 24 h"，没有说明 PA 是否与无脂肪酸 BSA 耦联、耦联比例是多少、培养基里最终游离 PA 浓度是多少。

这一步不是细节。PA 在水中溶解度极低，不耦联 BSA 时会在培养基里形成胶束与沉淀，实际作用于细胞的单体浓度远低于标称值，且不同批次血清的载脂能力会带来批次间漂移；耦联 BSA 时，6:1 与 3:1 的比例会让同一标称浓度产生数倍的生物学效应差异。同时，800 μM 的标称浓度远高于人血浆总游离脂肪酸水平，更远高于其中棕榈酸所占的份额。因此"PA 800 μM 诱导失巢凋亡、CD36 高表达者可抵抗"这一组结论，既无法与其他文献的剂量对齐，也无法换算成人体的暴露量。

### 统计方法与数据结构不匹配的两处

Methods 的 "Statistical analysis" 一节规定 "One-way analysis of variance (One-way ANOVA) was used for comparison of multiple groups, and least significant difference t-test (LSD-t) was used for pairwise comparison between groups"。LSD 法不做多重比较校正，在四组以上时家族错误率会显著膨胀；本文 Fig. 2E、2J、2O 这类多组图（对照、CD36 过表达、CD36 过表达加 YAP 敲低、加 verteporfin 等）恰好落在四组以上的情形。

第二处更明确：Fig. 6D 图注写 "The contingency plot showed the frequency of lymph node metastasis in each group. n = 4 for each group (Chi-squared test)"。每组 4 只动物、结局是二分类的"是否转移"，四格表的期望频数必然低于 5，卡方检验的前提不成立，应当用 Fisher 精确检验。同一句图注还写 "*p < 0.05, p = 0.1573"，把一个不显著的 P 值与星号阈值并列，读者无法判断那个 0.1573 对应哪一组比较。用这样的样本来支撑"敲低 YAP 削弱 CD36 促转移"这一关键回补结论，统计功效本身也不足：每组 4 只、转移率若从 100% 降到 50%，Fisher 检验的 P 值也在 0.14 左右，这正是图注里那个 0.1573 的量级。

### 无法核实（需补充材料）

三处分母不一致（155、140 对 157）的病例清单与缺失原因；高/低表达的 SI 实际阈值与分组是否先于生存分析确定；157 例的分子亚型、分级、治疗方式分布，以及是否有亚型分层或多变量 Cox；MCF-10A 的完整培养基配方、各细胞系的 STR 与支原体检测记录；PA 的 BSA 耦联比例与实测游离浓度；淋巴液的采集部位与脂质成分定量（Fig. S1E–G 只给结论）；动物实验的随机化、盲法与样本量依据；体内"失巢凋亡抵抗"的直接读数（体内无法观察循环中的凋亡，本文以淋巴结体积与生物发光替代）。以上均未在正文或可见补充说明中给出，本批判无法核实。

DeepSeek
