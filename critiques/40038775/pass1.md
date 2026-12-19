# 驱动蛋白 KIF13B 通过调控肝脏代谢防治代谢功能障碍相关脂肪性肝病（*Military Medical Research*，2025）
证据基础：全文（*Military Medical Research*，2025；DOI: 10.1186/s40779-025-00594-3）

## 第一遍：研究方法与统计

### 二乘二设计用两两 t 检验读出了"加重"

Fig. 2 是典型的基因型×饮食二乘二结构：Kif13b+/+ 与 Kif13b−/− 各分 CD 与 HFD 两臂，CD 喂 16 周、HFD 喂 8 周；MCD 4 周与 WD 20 周另成一组。图注末尾统一写 "P-values were calculated by unpaired two-tailed Student's t-test"。在这一结构下，逐臂比较只能回答"同一饮食内两种基因型是否不同"，无法回答"Kif13b 缺失是否使 HFD 的损害大于 CD 的损害"。但正文写 "spontaneous accumulation of lipids in the liver, which was exacerbated by HFD"，"exacerbated"正是一个交互作用断言。同一篇里 Fig. 6 与 Fig. 7 用了 two-way / one-way ANOVA 加 Tukey，说明作者掌握该工具，Fig. 2 却退回 t 检验，最可能的原因是交互项不显著。

### 未配对喂养，"自发脂肪肝"与肥胖分不开

Kif13b−/− 小鼠在 CD 与 HFD 下体重都升高（Fig. 2a），肝重/体重比不变而肝内 TC、TG 升高；肝细胞特异性敲除株在 CD 下则出现"food intake、VO2 与 EE 均升高"（Additional file 1: Fig. S4a–f）。摄食增加、体重增加、能量消耗同时升高，是典型的体型驱动型代谢表型。全文没有配对喂养（pair-feeding）实验，也没有按体重分层或协变量校正。于是"Kif13b 缺失直接导致肝脏脂质沉积"与"Kif13b 缺失导致摄食增加、继而肥胖、继而脂肪肝"两条路径在本设计下不可区分。作者在讨论中把 LKO 的肥胖归因于肝内代谢紊乱，但这恰恰是需要排除的替代解释。

### 人体样本的分组与图注数字对不上

Methods 写 "5 healthy controls and 19 patients with MAFLD"，Fig. 1b 图注写 "HC (n = 3) and patients with MAFLD (n = 18)"。两者相差两人，文中没有说明这两人为何未进入染色，也没有给出 5 与 19 的年龄、性别、BMI、糖尿病患病率。对照组定义为"free of metabolic abnormalities and liver injury"的志愿者，病例组为经皮肝穿确诊者，两组在采样指征上本就不同（穿刺本身意味着临床怀疑），KIF13B 的表达差异可能部分来自取材部位、炎症程度与标本处理时间。Fig. 1a 的火山图来自公共数据集 GSE126848，与 Fig. 1b 的本地免疫荧光是两套样本，正文却连写成同一结论的两条证据。

### 单次免疫沉淀加 1174 个蛋白，支撑不起"特异结合"

Fig. 7b 的做法是在 HepG2 中过表达 KIF13B-GFP，用 GFP 抗体拉下后做 LC–MS/MS，"1174 identified protein was observed exclusively in the Kif13b-GFP group"。文中的定量信息只有一个数字：1174。没有重复实验、没有对照组的非特异结合列表、没有肽段数或富集倍数、没有 FDR。以单次 IP 定义"互作组"，假阳性率无法估计。随后 Fig. 7d 用"蛋白二级结构分析"推出 "KIF13B is specifically bound to AMPKα1"——二级结构预测或分子对接可以提出假设，不能证明结合特异性；真正的检验是分别对 AMPKα1 与 AMPKα2 做共沉淀，或在 α1 敲低背景下看结合是否消失。文中没有这两项。

### 敲低 AMPKα1 的实验缺一个臂

Fig. 7e 的三组是 LV + AAV8、LV-KIF13B + AAV8、LV-KIF13B + AAV8-shAMPKα1。缺的是 LV + AAV8-shAMPKα1，即"只敲低、不过表达"的臂。缺这一臂时，观察到的差异既可能是"KIF13B 的保护作用依赖 AMPKα1"，也可能只是"AMPKα1 敲低本身足以致病，与 KIF13B 无关"，两种解释在同一组数据下无法分开。三组设计只能证明"同时敲低会抵消过表达的效应"，这是相加关系的最低证据，不是依赖性证据。冒号里的 n = 5 也使每组只剩五只。

### 动脉粥样硬化终点与胆固醇水平同行

LDLR−/−Kif13b−/− 与 LDLR−/− 各 5 只，WD 喂养后前者血浆 TC、TG、non-HDLC 与 MDA 均升高，FPLC 显示 CM/VLDL 与 LDL 组分胆固醇更高，随后整条主动脉病变面积更大（Additional file 1: Fig. S7d）。斑块面积与血浆胆固醇同步变化，而血浆胆固醇本身就是斑块的最强决定因素。文中没有把病变面积对胆固醇做校正，也没有主动脉根部切片或斑块成分分析。因此"Kif13b 缺失加速动脉粥样硬化"目前只能读作"Kif13b 缺失使血脂谱更致动脉粥样硬化"，两者是同一链条上的因与果，不能当作两条独立证据。

### 统计报告与分布假设

统计节声明用 Shapiro–Wilk 检验正态性，但正文与图注没有任何一处报告某面板因此改用非参数检验，所有面板一律 t 检验或 ANOVA；数据以 mean ± SEM 呈现，n 为 5 至 8 时 SEM 会系统性小于 SD，读者容易把离散度读小。全部结果为星号，精确 P 值仅在个别图注出现阈值说明，没有效应量与置信区间。样本量依据、随机化方法（"randomly assigned"之外）、组织学评分的盲法与评分者一致性均未报告；组织学由"an experienced pathologist"单人半定量评分，MAFLD activity score 0–8 的重复性没有 kappa 值。

### 只在讨论里出现的甲基化实验

Discussion 写作者比较了 KIF13B 启动子三个 CpG（cg02835742、cg18875839、cg23731836）在健康与 MAFLD 肝组织中的甲基化，"these three KIF13B promoter CpGs exhibited increased methylation"。这一结果没有出现在 Results，也没有出现在 Methods，样本量与检测平台（芯片还是焦磷酸测序）均未交代，却承担了"解释 KIF13B 为何在患者中降低"的关键角色。未进入结果节的新数据，读者无法核对其质量控制与统计。

DeepSeek
