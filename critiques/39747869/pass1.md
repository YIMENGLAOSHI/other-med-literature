# 视觉环路激活调控类淋巴系统改善阿尔茨海默病小鼠模型的记忆损害与淡漠（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-024-55678-w）

## 第一遍：研究方法与统计

### 光参数写得足够细，唯独没有一条"非 40 Hz"的对照臂
Light treatment 一节给出中心波长 472 nm、40 Hz（12.5 ms 亮、12.5 ms 灭）、0.03 mW/cm²、160–180 lux、每天 1 h、连续 14 天，笼具 25 × 20 × 25 cm，环境暗光约 50 lux。这套记录在同类文献中属于较完整的。但分组只有 WT-Con、AD-Con 与 AD-BLUE 三类：AD-Con 待在同样的笼里"without blue light exposure"，即对照之间的差异既包含"有没有光"，也包含"有没有 40 Hz 调制"。引言明确把 40 Hz 与"constant light or other frequencies"对立，讨论又写 "suggesting the frequency instead of intensity of light treatment may play a critical role"，但全文没有连续光组、没有 10 Hz 组、没有同强度白光组。频率特异性因此是引用文献得来的，不是本文测出来的。缺少对照臂还有一层后果：0.03 mW/cm² 与 160–180 lux 属于"低强度"主张的依据，但若没有同强度连续光组，"低强度已足够"这一说法也只能与文献比较，无法与本文的 40 Hz 条件分离。

### 承载机制结论的两个终点只有四只动物
行为学的样本量在 10 至 15 之间（Fig 1c 为 15/10/11，Fig 1e 为 15/10/10，Fig 6 与 Fig 7 为 10/6/7 与 10/6/6），但两个关键生化/影像终点明显更小：Fig 2e 的可溶性 Aβ42 为 n = 4, 4（仅 AD-Con 与 AD-BLUE 两组），Fig 5g 的 Gd-DOTA 增强曲线为 n = 4, 4, 5, 4。四个样本的组间比较在 Prism 里可以给出 P < 0.05，却几乎无法支撑"蓝光提高脑内引流速率"这一机制核心；同一篇里行为学 n = 9 与 MRI n = 4 是否来自同一批动物，图注也没有说明。四个样本还意味着每剔除一个点就变动 25%，这与同一节里 ROUT 剔除规则叠加后，组间差的稳定性很难评估。若按每组 8 只重做，Fig 2e 与 Fig 5g 的结论才具备与其他图同等的权重。

### 离群值按 ROUT 事后剔除，剔除数量与分布未报告
Statistical analyses 写 "The ROUT (Q = 5%) method was applied to identify and exclude outliers in the datasets"，全文没有一处说明各面板剔除了几个点、落在哪一组。事后剔除对小组数据的影响是非对称的：若 AD-Con 组剔除一个高值、AD-BLUE 组剔除一个低值，效应量会被同时放大。与此并列的还有两处排除标准：NOR 因探索时间不足排除 1 只，i.c.m. 因死亡或示踪剂渗漏排除 4 只——都没有写明属于哪一组，而按组报告排除数是评估 attrition bias 的最低要求。四只因 i.c.m. 死亡或渗漏被排除的动物占该实验初始样本的比例不低，若集中在一组，等效于改变了随机化的结果。

### 多组比较在两套事后检验之间来回切换
统计一节写 "one-way ANOVA with Tukey's or Fisher's LSD post hoc test was used for normally distributed datasets"，即作者可在这两者之间选择。Fisher's LSD 不做多重性校正，在三组以上比较中使用会抬高假阳性率；Fig 1f 的 c-FOS 计数涉及十余个脑区、每组 n 从 4 到 12 不等，图注统一写 "one-way ANOVA followed by Tukey's post hoc test, except ... SPa, which are analyzed by Kruskal–Wallis"，但正文并未说明哪些面板用了 LSD。Fig 8 的图注则同时出现 Kruskal–Wallis 加 Dunn 与 one-way ANOVA 加 Tukey，按面板逐一分配。读者因此无法知道：同一张图里哪些比较经过多重性校正、哪些没有，而 Fig 1f 是本文"蓝光激活哪些脑区"这一结论的全部依据。合理的做法是在图注中逐面板标注检验与校正方式，或全部统一为 Tukey。

### 雌雄混用，未作分层也未报告构成
Animals 写 "Female and male 5xFAD mice aged 4 and 14 months, along with their wild-type littermates, were used in this study"，并写 "were randomly assigned to different experimental groups"。全文没有给出每组的雌雄比例，也没有把性别作为因素纳入模型。5xFAD 的淀粉样负荷、行为表型与寿命均存在性别差异，而本文的核心终点（Y 迷宫、NOR、淡漠样行为、AQP4 极性）都可能有性别效应；在 n = 6 至 10 的组里，性别构成的小幅不均就足以产生组间差异。最低限度的补救是在图注中给出每组雌雄数，并在统计模型中把性别作为协变量。若样本量不允许分层，至少应报告各组雌雄数，使读者能判断组间差异是否可能由性别构成解释。

### 行为学与影像的读数定义清楚，但两处口径不统一
NOR 的 DI 定义为（新物体探索时间 − 旧物体探索时间）/ 两者之和 × 100%，Y 迷宫的交替率定义为正确交替 /（总进臂 − 2）× 100%，进臂以"后肢完全进入"为准，这些定义可照做。不统一之处在于：AQP4 极性的量化写 "the line-plot tool was used to analyze 50 μm segments centered on blood vessels (as identified by vascular-shaped AQP4 localization). Ten vessels of 6 µm wide (range of 5–8 µm) were chosen"，即"血管"是按 AQP4 的形态选出来的；MRI 的 ROI 写 "manual identification of the dorsal hippocampus"，未给勾画者是否盲法、是否重复勾画。两处都会把主观判断引入自变量的测量。相对地，NOR 的排除标准（训练期探索不足 20 s、测试期不足 10 s）与 Y 迷宫的进臂定义写得可照做，这两处值得作为同文的正面例子。

### 无法核实（需补充材料）

- 连续光、10 Hz 与其他波长的对照实验；
- Fig 5g 的 4 只与 Fig 5b 的 9 只是否为同一批动物；
- 各面板 ROUT 剔除的点数与所属组别；
- 每组的雌雄构成及性别作为因素的分析；
- 哪些面板使用了 Fisher's LSD；
- MRI ROI 勾画者是否盲法、勾画一致性；
- AQP4 极性测量的血管选取是否盲法；
- 光在笼内的照度均匀性与光谱半宽；
- 14 月龄组是否也做了 AQP4 抑制或环路操控；
- 5xFAD 小鼠的视网膜功能或 ipRGC 完整性评估。

DeepSeek
