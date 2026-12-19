# 丹参酮 IIA 减轻广州管圆线虫感染 BALB/c 小鼠的脱髓鞘并促进髓鞘再生（*International Journal of Biological Sciences*，2019）
证据基础：全文（*International Journal of Biological Sciences*，2019；DOI: 10.7150/ijbs.35266，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 六组各 6 只，到了组织学只剩 3 只，没有一句说明

「Infection of mice with A. cantonensis larvae and subsequent treatment」写「The mice were randomly divided into six groups (all n = 6)」，Figure 2 的图注也写「n = 6 per group and repeated the experiment three times」。但从 Figure 3 开始，图注统一改成「n = 3 animals per group, experiments performed in triplicate」，Figure 4 写「n = 3 animals per genotype」。也就是说，行为学用了每组 6 只，而 LFB 染色、CC1 免疫荧光、电镜、MBP western、O4/Ki67 双标、炎症因子 qPCR、M1/M2 标志物全部只用每组 3 只。这 3 只是随机抽自那 6 只，还是另做了一批感染、还是"三次重复"中的一次，正文没有交代。对一项以病理形态为主要终点的研究，每组 3 只意味着电镜下的髓鞘厚度、g-ratio、轴突直径分布都建立在 3 个动物上（虽然每只动物测至少 200 根轴突），动物间的变异无法与处理效应分离。作者既没有报告动物层面的方差分解，也没有说明 3 只动物是否来自同一批感染（同一批 snails 提取的 L3、同一天灌胃）。

### 方法说用单因素方差分析，五张图的图注却写 t 检验

「Statistics」一节的全部内容是：「One-way analyses of variance (ANOVAs) were used to compare neurobehavioral scores, myelin sheath number, real-time PCR data, and western blotting data among groups」，加 SPSS 19 与 P<0.05。而图注的实际写法是：Figure 3、Figure 5、Figure 6、Figure 7 一律写「Student's t tests were used」；Figure 4 写「Two-way ANOVA with Bonferroni's multiple comparisons test was used」。四张图的 t 检验与方法的单因素方差分析直接冲突，而在六组设计里用两两 t 检验会把六组拆成十五次比较，每一次都不校正，I 类错误会成倍放大。方法段也没有说明事后检验是什么（LSD、Bonferroni 还是 Tukey），没有说明是否做了多重比较校正，没有说明方差不齐时如何处理。Figure 4 用了双因素方差分析加 Bonferroni，说明作者知道多组比较需要校正——但这一认识没有推广到其余四张图。

### 没有"未感染 + TSIIA"这一组，也没有剂量梯度

六个组是：正常对照、感染对照、AB、AB+地塞米松、AB+CPT、AB+TSIIA。另有一个"TSIIA 单用"组，只用于虫体回收。这意味着，凡是关于"TSIIA 对髓鞘的作用"的结论，都在"同时给了 AB"的背景下得出，没有一组是"未感染小鼠 + TSIIA"，因此无法判断 TSIIA 对正常髓鞘是否有影响（例如是否会引起髓鞘过度增厚或胶质增生）。所有药物都只有一个剂量（TSIIA 与 CPT 均为 50 mg/kg/d，AB 20 mg/kg/d，地塞米松 0.5 mg/kg/d），没有剂量—反应曲线，因而无法判断 50 mg/kg 是接近最优还是已经处在平台或毒性区间。给药从感染后第 14 天开始、持续 7 天、第 21 天取材，这个窗口覆盖的是"炎症高峰—脱髓鞘形成"阶段，但研究没有在更早或更晚的时间点取样，因此"减轻脱髓鞘"与"促进再髓鞘化"这两个过程在时间上无法分离——两者被同一个终点、同一个时间点同时读取。

### CPT 的纯度只有 90.5%，用它作"同源但无效"的对照不成立

方法给出的试剂信息是：CPT「C19H20O3; MW: 296.33; HPLC: 90.5%」，TSIIA「C19H18O3; MW: 294.36; HPLC:98%」。两个化合物的分子量与结构接近，作者显然是想用 CPT 作为"同属丹参酮但效果较弱"的对照，以此说明 TSIIA 的作用不是丹参类成分的共性。但 CPT 的纯度只有 90.5%，意味着最多有近 10% 的成分不明；在 50 mg/kg 的给药量下，杂质的总量可达 5 mg/kg，这个量足以产生非特异效应。若 CPT 组无效，无法排除"因为有效成分含量低"；若 CPT 组部分有效，也无法排除"杂质的作用"。要做这类同源对照，两种化合物的纯度应当匹配（都在 98% 以上），并且应当报告溶剂、配制方式与给药体积——后三项本文都没有给，只写"fed the same amount of vehicle (dimethyl sulfoxide, DMSO)"。

### 虫体回收只在两组做，AB 的杀虫效果从未被验证

结果一节的标题是「TSIIA-induced remyelination was not achieved by inhibiting eosinophil infiltration and reducing A. cantonensis but by restraining inflammatory cytokine expression in the brain」，其中"不减少虫体"这一条的实验依据是：「the survival rate of worms in the A. cantonensis-infected and only TSIIA treatment groups was not significantly different」。也就是说，虫体回收只在"感染对照"与"TSIIA 单用"两组做了，AB 组与 AB+TSIIA 组都没有做。这留下一个关键的空白：AB 是本研究的联合用药基础，如果 AB 本身没有减少虫体负荷，那么"AB+TSIIA 优于 AB"这一比较就无法归因于"抗虫 + 抗炎"的协同，而可能只是"两种抗炎药的叠加"。方法里称这一指标为「insect detection rate (number of A. cantonensis/30)」，用词是昆虫学术语（insect）而非线虫（nematode），指标名与实际测量（从脑中逸出的 L4 计数）也不完全对应。除此之外，感染剂量的均一性没有任何验证：30 条 L3 是名义剂量，实际定植率在个体之间通常差异很大，而研究没有在感染后早期做虫体计数来确认各组基线负荷一致。

### 无法核实（需补充材料）

组织学所用 3 只动物与行为学 6 只动物的关系；三次重复实验是否指三次独立感染；随机化的具体方法（是否按体重或虫负荷分层）；除行为学评分外的盲法范围；AB 组与 AB+TSIIA 组的虫体回收数；感染后早期各组虫负荷的基线一致性；TSIIA 与 CPT 的溶剂、给药体积与配制方式；剂量选择（50 mg/kg）的依据；未感染 + TSIIA 组的数据；动物伦理批准编号与 ARRIVE 清单执行情况。以上正文与图注均未提供，本批判无法核实。

DeepSeek
