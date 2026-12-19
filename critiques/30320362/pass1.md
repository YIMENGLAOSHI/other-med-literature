# 靶向肝母细胞瘤细胞系中的 LRH-1 导致增殖下降（*Oncology Reports*，2019）
证据基础：全文（*Oncology Reports*，2019；DOI: 10.3892/or.2018.6793）

## 第一遍：研究方法与统计

### 七天增殖曲线被当作七个独立的单点比较处理

Fig. 4C 的读出是连续七天的 CCK-8，统计一节只写 "One-way ANOVA and Dunnett's multiple comparison post hoc test, or Student'st‑test (two-tailed) were used to analyze the differences between the experimental and control groups"。逐日与对照比较会做七次检验，全文没有对多时间点多端点做任何校正，也没有用重复测量模型或时间×处理的双因素方差分析来回答"生长速率是否改变"这一真正的问题——而后者才是增殖实验要回答的。作者的文字 "the proliferation rates were significantly decreased after 5 days of exposure to 10 µM LRA and after 7 days of exposure to 1 µM LRA" 实际上是把"某一天出现显著"当作"生长受抑"的证据，缺少速率的整体估计。图注只写 "as analyzed by ANOVA multiple comparison analysis testing"，没有指明是与同一时间点的对照比，还是与第 0 天比，两种比较回答的是不同问题。CCK-8 的读数也没有换算成活细胞绝对数：Methods 提到"For the cell proliferation assay, wells that contained known numbers of viable cells were used to create a calibration curve"，但 Fig. 4C 只给相对增殖，标准曲线本身未展示。

### IC50 只有点估计，三株之间近两倍的差异没有做检验

Results 给出 "the IC50 values of LRA in hepatoblastoma cell lines were 40.11 µM in HepG2, 29.66 in HuH6 and 53.23 µM in HepT1"，Methods 只说 "IC50 values were calculated using nonlinear regression in GraphPad Prism"。缺少的四项是：95% 置信区间、Hill 斜率、拟合优度（R² 或残差）、以及重复次数。29.66 与 53.23 之间接近两倍，作者据此写 "HepT1 was relatively resistant to LRA treatment"，但没有对两条曲线的平行性做检验，也没有说明该差异是否超出批间变异。剂量范围 0.1–100 µM、单一 72 h 时间点，若曲线在高浓度端未达平台，IC50 的外推本身也不稳。三株细胞的接种密度同为 2×10⁴/孔，但倍增时间不同，72 h 后对照孔的汇合度可能已接近饱和，饱和效应会把高浓度端的活力差别压缩，从而抬高 IC50。文中也没有说明拟合时以活力百分比还是以相对存活率为因变量，两者的基线定义不同，会给出不同的半效浓度。

### 联合用药只有一个固定比例，无法区分相加与协同

Fig. 7 的设计是 "10 µM LRA combined with increasing concentrations of dox (0‑10 µM) for 48 h"，用 MTT 读出。要判断"增强"是否等于"协同"，需要至少三样：LRA 单药在同一时间点、同一浓度的完整剂量-反应曲线；dox 单药的 IC50 及其在联合条件下的位移；以及 Chou-Talalay 联合指数或 isobologram 分析。文中只有一条联合曲线与一条 dox 单药曲线的并列，LRA 单药在 48 h、10 µM 的活力值没有单独报告。因此 "the viability ... was much lower following combination treatment compared with dox treatment alone" 只能说明两药同时存在时活力更低，而这是相加效应的定义，不是协同。图注同时写了 "sorafenib or dox"，但正文只报告 dox，联合实验的实际分组数比读者以为的少一半。读出方式也在两种之间切换：单药活力用 CCK-8，联合实验改用 MTT，两者对代谢活性的敏感度不同，跨实验比较因此带上一层系统偏差。

### 稳定敲低株没有回补，也没有排除 NR5A1 的交叉敲低

两株稳定株（HepG2、HuH6）用慢病毒 shRNA 建立，puromycin 筛选 10 天，敲低效率写作 mRNA 降低 70–80%、蛋白降低约 80%。全文没有 shRNA 抗性 LRH-1 的回补实验，也没有检测最近缘的同源基因 NR5A1（SF-1）是否被一并敲低——两者在 DNA 结合域上高度同源，这是核受体领域做敲低时的常规对照。稳定株 "routinely cultured in puromycin‑containing media until 2 days prior to experimentation"，停药两天对 LRH-1 表达与表型的残余影响未评估。缺回补这一步，后续所有"LRH-1 敲低导致"的表述都建立在单一试剂之上。三个 shRNA 构建体（V2LHS_17029、V2LHS_17033、RHS4 430‑98486912）的筛选过程写得比多数论文详细，Fig. 2A–C 也给了三条序列的并列比较，这是加分项；但筛选只在 mRNA 与蛋白层面做，没有看三条序列对增殖表型是否一致。

### 机制段是三组平行敲低，而不是一条被打通的通路

作者用三段实验拼出机制：LRH-1 敲低后 CCND1 与 c-Myc 下降（Fig. 3）、LRA 处理后 CCND1 与 c-Myc 下降（Fig. 5A）、CCND1 或 c-Myc 单独敲低后增殖下降（Fig. 6）。三段各自成立，但彼此之间缺一个必需的连接：若增殖下降确实经由 CCND1/c-Myc，则在这些细胞中过表达 CCND1 或 c-Myc 应当部分挽救 LRH-1 敲低造成的增殖缺陷；本文没有做。于是"LRH-1 通过 CCND1 与 c-Myc 调控增殖"仍是三个平行相关的串联叙述，而非被阻断验证的通路。CCNE1 不变这一结果也没有做阳性对照来证明检测体系有效。作者在讨论中引用 ref 14、15 说明 CCND1 与 c-Myc 是 LRH-1 的转录靶基因，但本文既无 ChIP 也无荧光素酶报告，等于把文献结论借作本文机制。

### 细胞周期只做 PI 单染，无法区分阻滞与比例重分布

"Propidium iodide (PI) staining" 一节用 70% 乙醇固定、RNase A 与 PI 染色 30 min、LSR-II 上机，处理为 0、1、10 µM 24 h。单染 PI 只能给 DNA 含量分布，无法区分 G1 期阻滞与"选择性杀死 S 期/G2 期细胞后比例被动偏移"。10 µM 已接近 HuH6 的 IC50（29.66 µM）三分之一、且文中承认高浓度有细胞毒作用，因此这个混杂是实质性的。全文没有 sub-G1 定量、没有 Annexin V、没有活细胞计数与细胞周期的联合分析，Fig. 5D 的 "the percentage of cells in G1/G0 phase was increased" 因此只能算一个未去混杂的观察。流式分析用 FlowJo 与 FACSDiva 两个软件处理同一批数据，也没有说明门控策略与聚合体排除方法。Fig. 5C 给的是代表性直方图，Fig. 5D 才是汇总，但汇总没有给每个浓度下的细胞总数与 sub-G1 比例，读者无法判断 10 µM 组是否已出现明显凋亡峰。

### 软琼脂培养三周，给药暴露量实际不可控

Fig. 4D 的做法是 "HepG2, HepT1 and HuH6 cells ... added to the mixture at 1x104 cells/well with increasing concentrations of LRA (1‑10 µM) at 37˚C for 21 days"，培养期间只在胶面上加 "500 µl" 培养基 "to prevent drying"。三周内没有换液、没有补药，LRA 的水解与吸附会使实际浓度随时间下降；同时 Methods 的剂量写作 1–10 µM，而 Fig. 4D 图注写 "(0, 1, 10 and 50 µM)"，50 µM 这一档在方法里不存在。软琼脂的集落计数也没有说明是否盲法、是否区分集落大小阈值（克隆形成实验给了 ">30 cells" 的标准，软琼脂没有）。三周的培养周期对 HepG2 这类倍增较快的细胞足以形成饱和集落，图注未给每孔集落数的绝对值，只有相对值，饱和效应无法排除。接种密度写作 1×10⁴/孔，而克隆形成实验是 5×10³/孔，两种密度下细胞对药物的旁分泌与接触抑制环境不同，结果不宜互证。

### 两套集落实验的终点定义与用途不一致

本文同时用了软琼脂与克隆形成两个集落读出，但两者的角色并不对称。克隆形成写作 "the cells were plated at 5,000 cells/well in 6‑well culture dishes and left to form colonies over a period of 3 weeks"，并给出判定阈值 "Colonies containing >30 cells were counted"；它只用于 shRNA 敲低组（Fig. 2H、2I）与 shCCND1/shc-Myc 组，从未与 LRA 联合。软琼脂用于 LRA（Fig. 4D、4E），却没有给集落判定阈值、没有给接种效率（plating efficiency），也没有报告每孔实际铺入的活细胞数。于是"药物是否影响锚定依赖的生长"这一问题在本文中没有被回答，而"敲低是否影响锚定非依赖生长"同样空缺，两条读出各自只覆盖了一半。补全的方式很简单：软琼脂里加一组 shLRH-1 细胞，或在克隆形成里加一组 LRA 处理，两组交叉之后才能说明药物与基因扰动是否作用于同一环节。

### 无法核实（需补充材料）

七天增殖曲线的逐日原始值、标准曲线与重复测量分析；三个 IC50 的置信区间、Hill 斜率与拟合优度；LRA 单药在 48 h、10 µM 的活力值；联合指数或 isobologram；shRNA 抗性 LRH-1 的回补与 NR5A1 敲低检测；CCND1 或 c-Myc 过表达对 LRH-1 敲低表型的挽救；sub-G1 与 Annexin V 数据；软琼脂 21 天内的药物浓度监测与集落判定阈值——正文与图注均未提供，本批判无法核实。

DeepSeek
