# 心脏运动对乳腺癌放疗中心脏与左心室心肌剂量的影响（*Frontiers in Oncology*，2025）
证据基础：全文（*Frontiers in Oncology*，2025；DOI: 10.3389/fonc.2025.1503131，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 坐标轴的定义在正文与图注之间对不上

正文三处一致地把 Y 写作头脚方向、Z 写作前后方向："Superior–inferior (Y-axis) motion was negatively correlated with the heart V 15, V 20, V 30, and D mean""Anterior–posterior (Z-axis) motion was positively correlated with changes in both the heart dose and the LAD V 5, V 15, and V 20 doses"。Figure 4 的图注却是"(a) Left–right (LR/X-axis). (b) Anterior–posterior (AP/Y-axis). (c) Superior–inferior (SI/Z-axis)"，把 Y 与 Z 完全调换。Table 2 的数值侧面支持正文：心脏的 Y 方向 Σ=2.87 mm、M=4.10 mm，恰是头脚方向位移通常最大的量级，而 Z 的 1.67/2.42 mm 更接近前后方向。于是至少有一处标注是错的，而读者若按 Figure 4 阅读，会把"前后位移最重要"这一核心结论安到错误的轴上。

### 摘要把 r=0.14 写成"positively correlated"，丢掉了量级

摘要句"The lateral (X-axis) motion of the heart was positively correlated with the heart V 15 and V 20 and the LAD D max"，在正文对应的是"For the X direction, motion displacement showed weak correlations with the heart V 15 (r = 0.14) and V 20 (r = 0.14)"。正文自己用了 weak，摘要把 weak 去掉只留"positively correlated"，同段还把 r=0.33 的 LAD D max 与这两个 0.14 并列。摘要是唯一被广泛阅读的部分，这种"保留方向、删除强度"的改写会让读者以为 X 方向位移与心脏低剂量区体积存在实质关联，而实际可解释方差不足 2%。

### 全文没有报告任何一个绝对剂量值

Results 通篇只有 r：心脏 V5、V15、V20、V30、D mean、D max 与 LAD 各指标的均值、范围、逐例数值一概没有，Table 2 与 Table 3 只装 Σ、σ、M 三列。这带来两个后果。其一，读者无法判断这 10 例的基线心脏剂量是高是低，也就无法判断"剂量变化"的绝对幅度是否有临床意义——r=0.67 可能对应 D mean 从 2 Gy 变到 2.3 Gy，也可能从 5 Gy 变到 8 Gy，两者含义完全不同。其二，V 指标的单位从未交代：Figure 2 图注只写"cardiac dose parameters (in centigray)"，而 V5、V30 本质是体积百分比，写成"centigray"属于图注错误。表格因此不自明，必须回读正文才能猜出含义，而正文又没有给出数值。

### 分次间与分次内两个词在全文互换使用

方法学部分测量的是每次治疗前 CBCT 与计划 CT 的差异，即分次间（inter-fraction）；Discussion 也多次写"inter-fraction displacement""inter-fraction dose discrepancies"。可局限段却写"a focus solely on the intra-fraction heart motion, neglecting inter-fraction target contraction"，把本文的对象说成了分次内。这不是同义词替换：分次内指单次照射期间的心跳与呼吸，分次间指 25 次治疗之间的位置漂移，二者对应完全不同的采集方式（4D-CT/cine 与逐次 CBCT）与不同的外扩策略。局限段这一句使读者无法判断作者是否清楚自己测的是哪一类运动，也削弱了前文"exclusively attributable to intrinsic cardiac motion"的可信度。

### 报告规范、伦理与数据可得性的表述

全文没有声明遵循 STROBE 或任何放射治疗报告清单，也没有流程图或患者筛选表；10 例如何从科室病例库中选出（连续？方便抽样？）无从判断。伦理部分写"The studies involving humans were approved by Ethics Review Committee of the Second Hospital of Hebei Medical University"，具名了委员会却没有批准号，也没有说明回顾性使用 250 份 CBCT 与病历是否需要豁免知情；同一段又写"The participants provided their written informed consent to participate in this study"，把临床治疗知情与科研数据使用混在一起。数据可得性只有一句"The raw data supporting the conclusions of this article will be made available by the authors, without undue reservation"，既无仓库、无数据集编号，也无分析脚本；在只有 10 例、指标全部为常规 DVH 参数的情况下，去标识后完全有条件公开。

### 结构与交叉引用

PMC 正文 HTML 只保留了"## References"一个显式标题，Introduction、Materials and methods、Results、Discussion 均以裸行出现，因此正文中"in this study""as described above"这类回指缺少可点击的锚，读者核对"哪一段属于方法"要多花一步。图表编号本身连续（Figure 1 至 Figure 5、Table 1 至 Table 3），但 Figure 2 的九个子图 A–I 在正文被引用为"Figures 2A, B""Figure 2C"……"Figure 2I"，而图注对每个子图的变量对没有逐一列出单位，只有统括性说明。图注普遍缺 n、缺误差棒定义、缺检验方法：Figure 3 与 Figure 5 只写"Distance (in centimeters)…at different times"，读者不知每个点是单次 CBCT 还是患者均值。

### 无法核实（需补充材料）

Y/Z 轴定义以哪一处为准；X 方向 r=0.14 的 P 值；心脏与 LAD 各剂量指标的绝对值与分布；V 指标是相对百分比还是绝对体积；患者纳入是否连续；伦理批准号与知情豁免形式；数据与分析代码是否可获取；分次内运动数据——正文与可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据无 peer_reviewed 字段，所据文本为 PMC 正文 HTML，不含出版方 PDF 的页码、页眉与页脚，故无版式线索判断其为出版定稿还是接收稿。正文与文末均未交代期刊采用的同行评审类型（开放评审、单盲或未声明），仅在 Publisher's note 中保留出版社的标准免责声明。全文未见预印本声明、勘误、更正或版本更新记录；Data availability 与 Generative AI statement 齐备，说明至少经过一轮编辑加工。是否另有补充材料、审稿意见或修订历史，无法核实。

DeepSeek
