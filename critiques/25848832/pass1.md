# 海洛因经 c-Jun 氨基末端激酶通路激活 ATF3 与 CytC 介导神经元凋亡（*Medical science monitor basic research*，2015）
证据基础：全文（*Medical science monitor basic research*，2015；DOI: 10.12659/msmbr.893827，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 抑制剂那一组缺一个"只加抑制剂"的臂

`Material and Methods` 写"For the administration of inhibitors ... CGCs were incubated in the presence of the following reagents: heroin (Sigma-Aldrich, St. Louis, MO, USA), and SP600125(Sigma-Aldrich). Cells that did not receive drugs received a control vehicle."。`Results` 写"We used 3 groups in our study: NM (control group), H (120 ug/ml heroin group), and H + S (120 ug/ml heroin + SP600125 inhibitor group)."。

三个组，没有 SP600125 单独组。这意味着 Figure 4 里"Group H were significantly higher than in group H+S"这个差值，无法区分两种情形：抑制剂真的阻断了海洛因诱导的死亡，还是抑制剂本身对细胞有独立影响（10 μmol/L 的蒽酮类化合物持续 24 h 暴露，本身就可能影响细胞状态）。缺这一臂，JNK 通路在凋亡中的必要性就没有被证明，只被提示。

同一处还有一个剂量学缺口：抑制剂与海洛因同时加入、同时作用 24 h，没有预孵育，也没有抑制剂的浓度梯度。若要论证"抑制 JNK 可以挽救"，至少应给出 SP600125 在 1、5、10、20 μmol/L 下的剂量反应，说明 10 μmol/L 是有效且无毒的浓度。

### "P-c-jun mRNA" 是一个不存在的测量

`Material and Methods` 列了四对引物：P-c-jun、cytc、ATF3、β-actin，退火温度 55 °C、58 °C、54.2 °C，35 个循环，用 RT-PCR 检测。`Results` 反复写"the expression level of P-c-jun mRNA reached a peak at a heroin concentration of 120 ug/ml"。

问题在于：RT-PCR 扩增的是核酸序列，磷酸化是蛋白质翻译后修饰，mRNA 层面不存在"P-c-jun"。这对引物实际检出的是 c-jun（或 jun）转录本总量。于是全文关于"JNK/c-Jun 通路被激活"的核酸证据，测的是 c-jun 的转录水平——转录上调与磷酸化激活是两个不同的机制，前者可能只是即刻早期基因的普遍上调。

更麻烦的是这句话在 Figure 5A2 与 5C2 里被当成"通路激活"的核心读数，而真正的激活标志（磷酸化 JNK、磷酸化 c-Jun 的蛋白印迹，并以总 JNK、总 c-Jun 归一化）从未出现。标题里的"via c-Jun N-terminal kinase pathways"因此只有一个下游转录本的间接支持。

### 蛋白归一化用了 β-tubulin，分不清"磷酸化增加"与"总量增加"

Figure 5B 的图注写"neurons were assessed by Western Blotting using the indicated the adopt of p-c-jun, cytc, ATF3 and β-tubulin protein (B2–B4)"。以 β-tubulin 作内参，得到的是"每毫克总蛋白中 p-c-jun 的量"。这个量上升，可以来自磷酸化比例上升，也可以来自 c-jun 总蛋白增加，两者无法区分。

要说明"通路被激活"，标准做法是以总 c-jun 归一化 p-c-jun，并同时给出 p-JNK/JNK。本文两者都没有。于是 Figure 5D2 里 H+S 组"protein were decreased obviously ... (*P<0.05)"这个结果，同样无法判断是磷酸化被抑制，还是 c-jun 蛋白总量下降。

### 剂量系列用 t 检验逐对比较，没有方差分析与趋势检验

`Statistical analysis` 全文是"All parameters determined in this study represent the mean standard error. The groups were compared using Student's t-test with control values. The significance is indicated as follows: * P<0.05 and ** P<0.01. The results were analyzed by SPSS17.0 statistical software."。

五点剂量（10、40、80、100、120 μg/mL）加对照，是一个单因素六水平设计，应当用单因素方差分析加事后比较，或直接做剂量趋势检验、拟合剂量反应曲线求半数抑制浓度。现在用五个独立的 t 检验对同一个对照逐一比较，既不控制族错误率，也不利用剂量的有序信息；"the apoptosis rates rapidly increased when the concentration of heroin increased"这句关于趋势的结论，没有任何趋势检验支撑。

Figure 5 的 A2–A4、B2–B4、C2–C4、D2–D4 共十二个柱状图，每个都在与对照做 t 检验，没有任何多重比较校正。凋亡率是百分比数据，在 5.23% 到 57% 之间，用 t 检验而不做反正弦变换，方差齐性假设也不成立。

### 重复数在两处不同，机制图一处都没有

Figure 2 的图注写"Data represent the means ±SEM of five independent experiments"，Figure 3 与 Figure 4 写"three independent experiments"。形态学观察用五次、流式用三次，本身可以理解（形态学需要更多例数才看得出比例），但两处都没有说明"independent experiments"是不同批次的培养、不同窝的鼠，还是同一批细胞的重复孔。若只是同一批细胞的三个复孔，三点无法估计批间变异。

Figure 5 承载全部机制数据（mRNA 与蛋白的剂量反应、抑制剂效应），图注里一个 n 都没有。而这一张图有十二个面板、每面板都要给出均值与误差棒，读者无法知道每个柱子背后是几个样本。

### 凋亡只用一种方法，机制链条的三个环节全空

`Material and Methods` 只描述了 Annexin V-FITC / PI 双染加流式，`Results` 的凋亡率也全部来自流式。形态学（Figure 2）用作旁证，但不是独立定量。

标题承诺的机制是"CytC 与 ATF3 介导凋亡"。要支持这条链，至少需要：细胞质与线粒体组分的细胞色素 c 分离印迹（证明释放，而不是总量变化）、caspase-3 或 caspase-9 活性、线粒体膜电位。三者一个都没有。本文测的 CytC 是总蛋白与总 mRNA，总量上升与释放增加是完全不同的两件事，而"release"这个词在 `Discussion` 里被直接使用（"Heroin induces apoptosis through release of cytochrome"），依据却是别人的文献。

同理，"autophagic"或"apoptotic"的区分也没有做：120 μg/mL 组"more than 50% of cells were shrunken ... with the disappearances of grid structures"，这个描述在高浓度下同样符合坏死，而 Annexin V/PI 无法区分晚期凋亡与继发性坏死（两者都是双阳性），没有 caspase 或 TUNEL 就无法判断 57% 里有多少是凋亡。

### 无法核实（需补充材料）

每组的独立培养批次数与每批的孔数；SP600125 单独组的缺失是否有未发表数据；SP600125 的溶剂、终浓度与预孵育时间；JNK 磷酸化的直接证据（p-JNK/JNK 印迹）；总 c-jun 蛋白水平；细胞色素 c 的亚细胞定位；caspase-3/9 活性或 TUNEL；CGC 培养基中的 KCl 浓度（去极化条件决定自发凋亡水平）；Arc-C 的浓度；血清与 B27 的批号；DIV7 处理前的纯度复核；以及对照组（NM）的绝对凋亡率数值——Figure 3A 只用"neurons remained normal"描述，没有任何数字，而它是 5.23% 这个最小效应量的唯一参照。以上为判断剂量反应与抑制剂效应是否成立所必需，正文均未提供。

DeepSeek
