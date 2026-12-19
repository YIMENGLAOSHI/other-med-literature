# 线粒体自噬介导的 S1P 经 SPHK1-S1PR1/S1PR2 促进慢肌纤维耐力运动适应（*Autophagy*，2025）
证据基础：全文（*Autophagy*，2025；DOI: 10.1080/15548627.2025.2488563）

## 第三遍：写作、报告规范与可复现性

### 动物实验距 ARRIVE 2.0 还差四项关键条目

随机化只写到 "randomly divided"：没有随机化载体（耳号、笼位、随机数表）、没有分配隐藏、没有说明行为学与组织学评估是否盲法。力竭判定是"停留在电击栅超过 10 s"，判定者即实验者且知情分组，而 Fig. 2F–I、4C–E、6C–E 的全部主终点都建立在这个判定上。样本量没有任何先验依据或效能计算，Methods 也没有排除标准、中途死亡与剔除记录。电击栅作为力竭驱动只有一句定义，没有电流参数与福利说明。以 ARRIVE 2.0 的十项必报条目衡量，随机化方法、盲法、样本量依据、纳入排除这四项缺失。

### 人源材料的伦理写得清楚，供者信息却不对称

伦理批号给得明确（北京大学人民医院 2022PHB139–001），在同类论文中属规范。缺的是：剩余组织是否需要单独知情同意（文中只写 "as a by-product of internal fixation surgeries"）、供者例数、年龄、性别、骨折后至取材的间隔。最后一项不只是报告瑕疵——制动本身就会引起肌纤维类型漂移与 SPHK1 表达变化，而本文人源取材恰恰来自胫骨骨折内固定患者，制动天数直接关系到 Fig. 1E–F 的解释。

### 数据可得性只覆盖了转录组

RNA-seq 存于 GEO GSE244547，靶向脂质组以 "table S1" 汇总值形式提供，未提交原始色谱峰或 MRM 通道；没有任何分析代码，DESeq2、clusterProfiler、aPEAR 只列了包名与参数缺省；免疫印迹原图、mt-Keima 双激发比值原始数据、纤维类型计数图均未公开。对一篇核心结论依赖"线粒体组分脂质定量"的论文，缺原始质谱文件意味着第三方无法核对内标归一化与离子抑制，也无法重算 Fig. 5B、5D 的组间差异。补充材料只有这一张表，与正文引用 Fig. S1–S6 的数量不相称。

### 三处单位与措辞需要作者自己校正

其一，Fig. 4O–R 图注写人原代肌管用 "S1P (5 mm)" 处理 48 h，而同一体系的 C2C12 用 5 μM（Fig. 5G–I），相差三个数量级；若确为 5 mM，受体饱和与非特异效应都难以排除，若为排版错误则应更正。其二，正文反复使用 "Muscle-specific knockdown"，实际做法是双侧腓肠肌内注射 AAV9-shRNA，属局部敲低，取样还延伸到比目鱼肌与红腓肠肌；"muscle-specific" 通常指 Myf5/MCK 类驱动子的遗传工具。其三，Methods 承诺 "The exact n number for each experiment is provided in the respective figure legend"，图注实际给的是区间（"n = 3–4"、"n = 7–8"、"n = 4–6"），读者无法知道每根柱子上究竟几个点。

### 图注的检验说明自相矛盾

Fig. 4 图注先写 "Differences between two groups were assessed using two-tailed student's t tests (D-R)"，同段末尾又写 "one-way ANOVA with Tukey's post hoc test (B)"；B 是三组（sed/ex/rec），而 D–R 中的 C–E、F–M、O–R 都只有两组，这条括号覆盖范围本身含混。Fig. 2 的 F–I 与 J–M 都用方差分析，但 J–M 是三种抑制剂对同一对照，Tukey 校正后"两两全比"与"各抑制剂分别对对照"的推断含义不同，图注没有说明比较族。这类不一致不改结论方向，却使每一次检验无法复原。

### 两条前提性证据被放在补充图

"运动诱导慢肌线粒体自噬"是全文第一个前提，其证据——mt-Keima 激发谱偏移（Fig. S4A–C）、线粒体组分 LC3-II（Fig. S4D–E）、fundc1 KO 的耐力表型（Fig. S4G–J）——全部只在补充材料。正文用 "Indeed, mitophagy was significantly increased" 一句承接，主图里看不到这条链的起点。把最需要被检验的一环放在最不显眼的位置，是结构安排上的取舍，读者应知道本文的因果链首段并未在主图呈现。

### 术语与命名一致性

基因与蛋白符号混用：小鼠基因应作斜体 Sphk1、S1pr1，人基因大写斜体，蛋白正体；文中 "S1pr1"、"S1PR1"、"SPHK1-S1PRs" 交替出现，同一句里既有 "Sphk1, S1pr1 or S1pr2 silencing mice" 又有 "SPHK1-S1PRs"。缩写表列得很全（CQ、FCCP、RG、WG、TA、Sol 均定义），这一点做得比同类论文好。抗体清单给了货号与稀释比，但未给 RRID，也未写每种抗体的验证方式（敲低细胞中的条带位移或商品化验证声明）。

## 版本与同行评审状态

本文本来自 PMC 全文 HTML，对应 *Autophagy*（Taylor & Francis）在线版本；元数据未给年份与卷期页码，年份只能依 DOI 后缀推为 2025，卷期与页码在本批判可及文本中无法核实。评审历史、轮次与审稿人身份不在文本内，期刊是否公开评审文件无法核实；是否曾以预印本形式发布、是否有更正（correction）或表达关注，同样无法核实。可确认的只有文本结构：含 ABSTRACT、Introduction、Results、Discussion、Materials and methods、Data availability statement 与 Supplementary material 各节，未附投稿/接受日期。

DeepSeek
