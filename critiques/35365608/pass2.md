# 肠道菌群产生的三甲基-5-氨基戊酸抑制脂肪酸氧化并加重心肌肥厚（*Nature Communications*，2022）
证据基础：全文（*Nature Communications*，2022；DOI: 10.1038/s41467-022-29060-7）

## 第二遍：证据强度、偏倚与结论边界

### 对照人群来自一个更窄的时间窗，且经冠脉造影筛选

Methods 写病例 "1647 participants with HF were enrolled between 2008 and 2017"，对照则是 "control subjects without significant cardiac disease consecutively screened with coronary angiogram and echocardiography were selected at random in the same hospital from October 2013 to March 2017"。两组的时间窗不重合：病例最早回溯到 2008 年，对照只从 2013 年 10 月起。这意味着任何与年代相关的因素（检测批次、治疗规范、随访制度、试剂批号）都可能与"是否患病"共变。更关键的是对照的生成方式——因冠脉造影而被筛出"无显著心脏病"的人，是一群已经被临床怀疑冠心病的受检者，其危险因素谱与一般人群不同，也不是心衰的自然对照。这一组只用于横断面的患病关联（HF 对对照的 OR），而该 OR 的模型 2 置信区间是 "1.60 (95% CI: 1.00–2.56)"，下限正好落在 1.00 上，属于典型的"以边界值支撑独立性"。

### "关键决定因素"这个词超出了单次基线测量的能力

摘要与讨论都用 "a key determinant for the development of cardiac hypertrophy"，讨论首段写 "TMAVA ... accelerates cardiac hypertrophy"。但队列侧只有一次基线血浆测定与 84 个月随访，没有重复测量，没有饮食记录，没有干预，也没有中介分析去检验"TMAVA 升高在先、心肌肥厚在后"。这种设计能说明的是"基线水平较高者的复合终点发生率较高"，不能说明 TMAVA 是决定因素。真正的因果支撑全部来自小鼠：而小鼠的暴露量（见第一遍）比人高两个数量级，两个证据体之间还缺一次"人群体液水平下是否仍有效应"的桥接。

### 肾功能是论文自己提出的最强替代解释，却只用 eGFR 一次校正来应付

讨论中作者主动写道 "we found that eGFR is negatively correlated with quartiles of TMAVA in plasma, which indicates TMAVA may be a readout of renal function"。这是一个严重的替代解释：TMAVA 是小分子季铵化合物，经肾排泄；心衰→肾功能下降→TMAVA 蓄积，方向完全可以是反的。作者的应对是把 eGFR 放进模型 2，而模型 2 的结果本身就很脆：TMAVA 的 HR 1.75（1.06–2.86，P = 0.027）、TML 的 HR 1.72（1.07–2.78，P = 0.025）、γ-BB 的 HR 1.78（1.03–3.05，P = 0.037），三个下限都贴着 1。全文没有任何尿液中 TMAVA 的测定（尿样只在无菌小鼠里测过），也没有把 eGFR 做分层或限制在肾功能正常亚组。用一次共变量校正来消化一个与之方向相反的机制可能性，证据强度不够。

### 交互作用被检出之后，主结论仍是合并的 HR

Results 明确写 "Interaction analysis among the subgroups ... found that there is a significant subgroup interaction between adverse outcomes and hypertension or EF (Supplementary Table 3)"。而被检出交互的两个分层恰好覆盖了绝大部分样本：高血压 1359 例（82.5%），EF < 40% 者占 50.3%、≥ 40% 者占 45%。当效应在占八成样本的分层间不同时，摘要与讨论里那个单一的 "HR 1.76（1.34–2.34）" 就不再是一个可解释的总体估计，而是一个被两个方向不同的分层平均出来的数字。作者没有在正文给出分层后的 HR，只在 Fig. 2c、2d 给生存曲线；也没有讨论交互的生物学含义。

### 有一处把染色结果当成了酶活测定

讨论写 "In line with these findings, NADPH oxidase activity was significantly higher, resulting in enhanced superoxide generation, as assessed by DHE staining"。DHE 反映的是细胞内超氧阴离子水平，不是 NADPH 氧化酶的活性；本文没有做酶活测定，也没有用抑制剂（如 apocynin 或 DPI）做阻断验证，只补了 Nox4、gp91phox、p22phox、p47phox 的 mRNA（Fig. 5j）。紧随其后的 PKC、AKAP121 泛素化、DRP1 磷酸化、OPA1 加工、ROMO1 等环节全部以文献引用形式出现，本文一个都没有测。也就是说，"脂毒性→ROS→线粒体损伤"这条链中，实测的只有 ROS 水平、线粒体形态与呼吸，中间的分子环节是嫁接来的。

### 蛋白组与转录层面的方向与"脂肪酸氧化受抑"相反

Results 写 "The expression of FAO genes, including carnitine palmitoyltransferase (CPT)1α, CPT1β, acyl-CoA dehydrogenase long-chain (ACADL), and acyl-CoA dehydrogenase very long chain (ACADVL) were increased in the heart tissue of the TMAVA-treated mice"，同一段还写 TCA 循环酶上调、线粒体复合体 "showed a trend toward increased abundance"。一个声称"FAO 受抑"的模型，其 FAO 相关基因与 TCA 酶却同步上调，作者用 "likely in a compensatory fashion" 一句带过。这在逻辑上可以成立，但它要求作者给出通量的直接证据（CPT1 活性、酰基卡尼汀生成速率、底物氧化通量），而全文只有一项 3H-棕榈酸释放的 FAO 测定（Fig. 4d，n=4）。转录本与通量方向相反时，单点通量测定的分量被放大了。

### BBOX 敲除的"表型复制"不是通路归属

Fig. 5 的逻辑是：BBOX−/− 出现心肌肥厚、脂质沉积、ROS 升高、EF 下降，与 TMAVA 处理相似，因此 "TMAVA caused cardiac lipid accumulation and hypertrophy through BBOX"。这是一个必要条件的观察，不是充分条件的检验。BBOX 缺失本身直接造成卡尼汀合成障碍，与 TMAVA 是否在场无关；要证明 TMAVA 经由 BBOX 起作用，需要显示"在 BBOX−/− 背景下再加 TMAVA 不再产生额外效应"，而这一步全文没有。加之 BBOX−/− 未测 TMAVA 水平，"TMAVA 通过抑制 BBOX 起效"与"BBOX 缺失与 TMAVA 各自独立地造成卡尼汀缺乏"这两种解释在数据上无法区分。

### 与 TMAO 的关系被写成"通路不同"，但两者同源

讨论与 Results 都强调：加入 TMAVA 后 TMAO 仍显著，加入 TMAO 后 TMAVA 仍显著，"indicating that TMAVA and TMAO may have different metabolic pathways and effects"。可是 TMAVA 与 TMAO 都来自同一条 TML/γ-BB 上游，本文自己报告 TMAVA 与 TML 的 Spearman r = 0.40（P < 0.001）。同源暴露在同一个模型里互为对照，彼此的 HR 都会被对方稀释，这既解释了为什么两者的 HR 都不大（1.76 与 1.78），也意味着"各自独立"更可能是共线性下的残余效应，而不是两条独立通路。作者没有做共线性诊断，也没有报告两者的相关系数。

### 外部效度：从 12 周 HFD 小鼠到心衰患者

动物侧是雄性 C57BL/6J、45% 脂肪供能、饮水给药、12 周；人群侧是住院心衰患者、单点血浆、复合终点（心源性死亡与心脏移植）。两端在暴露途径（口服灌胃 vs 内源生成）、暴露时长（12 周 vs 终生）、终点（心肌肥厚与 EF vs 死亡/移植）上都不同。论文的推论路径是"人群体液水平高→预后差"加"小鼠高水平→心肌肥厚"，中间缺"人群体液水平范围内的浓度能否在小鼠复制表型"这一环。摘要最后一句 "a key determinant" 把这条缺环抹掉了。

### 无法核实（需补充材料）

对照与病例的时间窗差异是否在敏感性分析中处理；TMAVA 与 TMAO 的相关系数与共线性诊断；分层（高血压、EF）后的 HR；尿液中 TMAVA 的排泄数据；肾功能正常亚组的结果；CPT1 活性或酰基卡尼汀生成通量；NADPH 氧化酶活性测定；BBOX−/− 小鼠的 TMAVA 水平；TMAVA 处理叠加 BBOX−/− 的实验；小鼠在人体液浓度范围内的剂量-反应——正文与所据文本所列补充材料均未提供，本批判无法核实。

DeepSeek
