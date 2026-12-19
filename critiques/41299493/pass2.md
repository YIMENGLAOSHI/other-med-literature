# 基于尸检的心脏病变评估系统助力心源性猝死的定量诊断：机器学习模型的开发与多中心验证（*BMC Medicine*，2025）
证据基础：全文（*BMC Medicine*，2025；DOI: 10.1186/s12916-025-04529-6，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 对照组是什么，决定了 0.84 的 AUC 意味着什么

「Study design」一节写的是「Non-criminal death cases were consecutively enrolled across the forensic medicine centers in six universities」，SCD 的定义是心脏性自然猝死且「with non-cardiac fatal causes obviated」。因此对照组不是「有心脏病但没猝死的人」，而是尸检中所有非 SCD 的死亡，其中包括交通事故、中毒、溺水、机械性窒息等大量与心脏毫无关系的情形。

在这个对照结构下，模型实际完成的任务是「这份尸检的心脏看起来像不像心脏病的死因」，而不是「这个心脏病变是否足以解释猝死」。前者在尸检场景下当然有用——它能提示阅片者不要漏掉心脏病变——但它与「定量诊断 SCD」是两件不同的事。AUC 0.839 无法回答临床上最常出现的那个问题：一位有严重冠心病、同时也检出酒精中毒的死者，究竟是死于心脏还是中毒。作者在局限性里确实承认「Occurrences of competitive injuries or diseases would account for a few false positive misdiagnosing and lower the model's specificity」，但这一条被写得像是次要偏倚，实际上它决定了模型适用范围的边界——而这恰恰是法医病理最需要判断的情形。

### 多中心的病例构成差异很大，模型却用同一个 cutoff 跨中心套用

五个外部中心的样本量分别是 SMU 741、CMU 567、JNU 216、XJTU 181、GMU 178，SCD 比例从约四分之一到接近一半不等。正文给出的 AUC 从 0.841（GMU）到 0.907（CMU），看似稳定，但所有中心的敏感度与特异度都是用训练集最大约登指数定出的同一个 cutoff（0.36）计算的。

这是预测模型跨中心应用时最容易出问题的地方。一个模型在 A 医院表现好、在 B 医院校准差，通常不是因为排序能力变了，而是因为基线风险不同，导致同一个概率阈值在两边对应的敏感度/特异度完全不同。要判断这一点，需要校准曲线、校准斜率与截距、以及各中心的 SCD 先验概率；文中一个都没有报告。没有校准，0.36 这个阈值在 GMU（178 例，AUC 0.841）是否仍对应 68 % 的敏感度，读者无从判断。对一份要在真实法医实践中部署的工具（还配了 Shiny 在线计算器），这是最关键的缺失。

### 人机融合实验的设计本身无法区分「模型有用」与「第二次看更有用」

实验流程是：病理学家先独立判读 181 例，然后「the predicted probabilities about the SCD diagnosis for each case, along with the overall performance metrics of the developed ML model in both the training set and other external centers (except for the experiment center), were disclosed to the pathologists so that they were able to re-consider their diagnoses」。

这里有三个叠加的偏倚。其一，没有洗脱期与对照阅读：病理学家在几十分钟内第二次看同一批切片，记忆效应与「再看一遍总会更仔细」的效应无法与模型的贡献分开。其二，披露了模型在其他四个中心的整体表现（AUC 0.84 到 0.91），这等于告诉阅片者「这个工具很准」，锚定效应会推动他们向模型靠拢。其三，没有假工具对照臂（例如给一组随机概率或给一份无信息的表格），因此无法排除「任何额外信息都会让人更谨慎」这一解释。

在这种设计下，「one of the four senior pathologists and three of the four junior pathologists achieved a significant improvement of sensitivity」这句结果，与「模型提供了有效信息」之间还隔着两三层替代解释。要让它成为因果证据，至少需要交叉设计（一半人先看模型、一半人后看）、洗脱期、以及一个不含模型输出的对照第二轮。

### 从尸检到超声的换算，前提是两者测的是同一个解剖量

「Clinical translation」一节的转换逻辑是：「the circumferences of heart valves were transformed to the diameters that could be measured using two-dimension cardiac ultrasound according to the practice guidelines」，并把左室壁厚度换算为舒张末期的左室后壁厚度、右室壁厚度换算为右室前壁厚度。

问题在于，尸检时测量的是离体、无压力、已固定的瓣环周长，超声测的是在体、有血流压力、心动周期特定时相的瓣环直径；两者之间的换算不只是一个除以 π 的几何关系，还包含固定收缩、组织塌陷、时相选择等系统性差异。文中没有给出任何一组同一心脏的尸检与生前超声配对数据来验证这个换算，也没有报告换算误差。而恰恰是这个换算构成了「virtual autopsy」这一设想（讨论中写「raises the potential of a virtual autopsy ... which exempts from performing an actual autopsy」）的全部基础。用一个未经配准验证的换算去支撑「可以不做尸检」，跨度太大。

### 临床队列的患病率只有 12.3 %，阳性预测值的迁移性没有被讨论

204 例胸痛患者中 25 例（12.3 %）为 MI。这个比例远低于尸检队列里 SCD 的 30 %，也低于真实急诊胸痛人群里需要紧急干预的比例。在低患病率下，即便敏感度与特异度不变，阳性预测值也会显著下降。

文中报告了 PPV 与 NPV，但都是在各自队列内计算的，没有讨论当模型从一个患病率 30 % 的法医人群迁移到一个患病率 12 % 的临床人群时，同一个 cutoff 的 PPV 会怎么变。讨论部分反而往相反的方向推进：「these preliminary findings suggest echocardiography-derived morphological parameters help in the rapid and quantitative evaluation of the heart burden and may enhance MI risk stratification」。这是把「统计学上可区分」读成「临床上可用于风险分层」，而后者需要的是决策曲线与净获益分析，不是 AUC。

### 「与资深病理学家相当」这一结论，证据只支持一半

摘要与讨论都强调模型的表现「comparable to senior pathologists (> 10 years' experience)」。具体数字是：资深病理学家的 AUC 为 0.787 到 0.862，模型在 XJTU 为 0.841（95% CI: 0.774–0.908），「The nomogram outperformed all of the four junior pathologists and three of four senior pathologists」。

也就是说，模型落在资深组的区间内部而非之上，且没有超过其中一位；同时「comparable」这个词在临床语境里意味着可以互相替代，而作者自己在结论里又说模型应作为「assistant tool」。这两句话在语气上互相抵消。更准确的表述应当是：模型的表现与资深病理学家的平均水平相当，高于全部初级病理学家，作为辅助工具可提升判读的一致性——这与「可比肩资深专家」在读者心中唤起的意思并不相同。

### 缺失数据的处理方式是稳健的，但排除流程只交代了主中心

数据处理的透明度是本文较好的一环：缺失率低于 5 %，用 missForest 插补，标准化参数取自训练集，并做了剔除缺失病例后的敏感性分析（AUC 0.845 对 0.839，外部 0.831 到 0.905）。这一组对照做得规范，值得肯定。

不足在于排除流程。主中心写得很清楚：「Of 2370 initially screened cases in the SYSU cohort (2017-2023), 2284 were finally included」；但五个外部中心的纳入与排除、各中心的病例年份、以及「A case was excluded when the death causes remained unclear」这一条在每个中心分别排除了多少例，正文与 Table 1 都没有交代。多中心研究的排除偏倚往往集中在外部中心，而这部分信息缺失，使得各中心 AUC 之间的差异（0.841 到 0.907）无法归因于人群差异还是筛选差异。

### 无法核实（需补充材料）

各中心的校准曲线与校准斜率；SCD 先验概率在各中心的分布；剔除 LAD、LCX、RCA 与 MI 后的模型表现；人机融合实验的交叉设计与洗脱期安排；假工具对照臂；同一心脏的尸检与超声配对测量数据；换算公式与误差范围；临床队列的决策曲线与净获益；五个外部中心的纳入排除流程图；各中心伦理批件。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
