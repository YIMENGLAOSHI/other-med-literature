# 视神经夹挫对侧视觉皮层树突棘减少（*Investigative ophthalmology & visual science*，2020）
证据基础：全文（*Investigative ophthalmology & visual science*，2020；DOI: 10.1167/iovs.61.10.55，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 只开了右侧颅窗，树突棘因此没有同体对照

以 "In Vivo Long-Term Transcranial Two-Photon Imaging" 为标题的那一节写 "The right-side V1 region was identified based on stereotactic coordinates (2.7 mm lateral to midline and 3.5 mm posterior to the bregma)"，全文只对右侧 V1 成像；而 ONC 做在左眼，所以右侧 V1 是对侧、左侧 V1 是同侧。免疫组化部分明确把两侧都做了（"the staining area did not increase in the V1 region ipsilateral to the ONC eye"），说明作者有能力取同侧组织，唯独最核心的树突棘指标只有对侧数据。后果是：树突棘的比较只能是"ONC 鼠右 V1"对"正常鼠右 V1"的组间比较，缺少同体、同脑、同一次开窗的同侧参照。而 ONC 手术本身包含 "the lower bulbar conjunctiva of the mice was incised by 180°"、5 秒钳夹、术后抗生素与激素软膏，这些操作带来的应激、炎症与麻醉暴露在 NC 组不存在。没有同侧 V1 的树突棘数据，就无法排除"手术与应激"对棘突更新的非特异影响。

### 自由度与动物数各说一套

正文给动物总数 "The total number of mice used was 110, including 95 C57BL/6 mice and 15 Thy1-YFP transgenic mice"，并按实验分列：FVEP 与 SD-OCT "five C57BL/6 mice"、石蜡 IHC "25"、荧光 IHC "25"、WB 与 co-IP "25"、TEM "15"、2P "15 Thy1-YFP"。可报告出来的 F 值自由度与之不匹配。NeuN 写 "F (1, 36) = 0.2991"；GFAP 写 "F(1, 31) = 16.8"；CNPase 写 "F(1, 34) = 1.83"；CD68 写 "F(1, 40) = 0.5442"。若真是两侧 × 五个时点、每格 5 只的 2×5 设计，误差自由度应为 40；四个指标给出四个不同的分母自由度（36、31、34、40），说明各指标的实际观测数不同，而正文与图注一律写 "n = 5 animals per group"。蛋白层面更明显：TrkB、Ndfip1、Rab5、Rab7、Rab11 全部是 "F(4, 10)"，若按每组 5 只、五组设计，误差自由度应为 20；F(4,10) 对应每组 3 只。图注却写 "n = 5 animals per groups"。读者无法判断究竟哪一组用了 3 只、哪一组用了 5 只，也无法判断被剔除的是哪些样本。

TEM 的自由度问题最突出。方法写 "Five random, non-overlapping images were taken of V1 tissues from three animals in each group ... A total of 75 neurons images were taken"，5 张 × 3 只 × 5 组正好 75；结果却写 "F(2, 134) = 40.26"。分母自由度 134 与 75 张图、与五组设计都对不上（若按三组、每组 45 张才近似）。自噬泡计数的核心统计量因此无法复算，而"自噬增强"这一结论正建立在该统计量上。

### 配对 t 检验用在两组独立动物上

"Statistical Analysis" 一节写 "One-way or two-way ANOVA followed by Bonferroni's multiple comparison test was performed (Figs. 2, 3; see also Figs. 5678–9). Two-tailed paired t-tests were performed (Fig. 4)."，Fig. 4 即树突棘。Fig. 4 图注写 "n = 4 animals per groups"——"groups"是复数，说明 NC 与 ONC 是两个独立的动物组。若两组动物互不相同，"配对"就没有配对依据：配对 t 检验要求同一对观测之间存在自然联系（同一个体、同一窝、同一批处理），而正文没有任何关于配对规则的说明（是按窝配对、按成像日期配对，还是按体重配对？）。把独立两组当作配对处理，会削掉组间方差、抬高 t 值。文中 "t = 47.85, df = 3, P < 0.00001" 这样的数值，正是配对设计在 n=4 时可能出现的结果；若改为独立样本检验，同一批数据（18.66 ± 0.58% 对 10.27 ± 0.68%）的 t 值会显著下降。

### 重复测量被当作普通方差分析

FVEP 与 SD-OCT 的设计是同一批动物在 0 天、3 天、1 周、2 周、4 周反复测量，正文亦写 "the examinations corresponded to the different time points in the same animal"。这种数据结构应使用重复测量方差分析或混合模型，并在必要时做球形性校正；文中只写 "One-way or two-way ANOVA followed by Bonferroni's multiple comparison test"，未提重复测量，也未提球形性。更矛盾的是同一批数据给出两套自由度：N1 潜伏期 "F(4, 20) = 4.091"、P1 潜伏期 "F(4, 20) = 3.708"，而 N1–P1 振幅 "F(4, 56) = 6.576"。5 只动物 × 5 时点，若按时点为组做单因素分析，分母自由度应为 20；若按 25 个观测做，也解释不了 56。振幅这条主结果的检验结构因此不清楚。

### 15 只成像鼠剔除 7 只，脱落率与手术直接相关

"Among these Thy1-YFP transgenic mice, three mice were excluded because of a neovascular membrane covering the cranial window, three mice were excluded because of tissue edema in the V1 region, and one mouse died during the two-photon imaging."——15 只里剔掉 7 只，最终 "n = 4 animals per groups" 只剩 8 只。三种剔除原因（新生血管膜、脑水肿、麻醉中死亡）全部与开窗手术和 Avertin 麻醉相关，而不是与 ONC 本身随机无关。这构成选择偏倚：能进入分析的是"开窗顺利、脑组织反应轻、耐受反复麻醉"的那一半动物。作者对 Avertin 的风险写得很坦白（"not recommended for repeated anesthesia unless necessary"、"reported to the Animal Ethics Committee"），却没有做任何"剔除动物与纳入动物基线是否可比"的说明，也没有给敏感性分析。

### 免疫组化定量的阈值与抽样没有交代

以 "Immunohistochemistry" 为标题的那一节把 GFAP、CNPase、CD68 的"染色面积"作为主要读数： "The staining areas of GFAP, CNPase, and CD68 were qualified by using Image J software and an IHC toolbox plug-in. The areas were expressed as a percentage of the total evaluated area."。三个问题没有被回答。其一，阈值由谁、在何种条件下设定，是否在不知道切片分组的前提下设定；DAB 显色的深浅受孵育时间影响（"DAB ... was added until an acceptable staining intensity was reached"），这种以肉眼判断"可接受"为终点的显色方式，会让不同批次之间的染色强度系统性漂移，而染色面积百分比恰恰对此敏感。其二，抽样写 "The sections from each animal were studied at intervals of 30 µm, and the sections from different animals were studied at intervals of 100 µm"，又写 "sections from different animals with the same stereotaxic coordinates were grouped together"，即按坐标配平切片——这实际上是一种事后匹配，能减少前后位置差异，但也意味着被选入的切片不是随机的，切片数在组间是否相等没有报告。其三，每只动物只取一张切片进入统计（"25 sections from 25 animals were used for NeuN staining"），单切片代表性有限，而 V1 的 GFAP 反应性在皮层内呈梯度分布。

### 无法核实（需补充材料）

各指标真实的每组动物数与样本剔除清单；配对 t 检验的配对依据；FVEP 与 RNFL 是否做了重复测量模型；TEM 的自噬泡计数分组结构与 F(2,134) 的来源；树突棘同侧 V1 数据是否存在；ONC 组与 NC 组的窝别、体重、成像日龄是否匹配；自噬相关指标是否做过通量阻断实验；免疫组化定量的阈值与盲法安排——正文与图注均未提供，本批判无法核实。

DeepSeek
