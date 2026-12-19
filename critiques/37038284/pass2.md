# 老年精神分裂症患者事件相关电位 P300 的临床特征及危险因素（*Brain and Behavior*，2023）
证据基础：全文（*Brain and Behavior*，2023；DOI: 10.1002/brb3.2966，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 「预测」二字在这批数据里没有落脚点

结论段写「P300 latency and amplitude were independent risk factors for severe violence in elderly schizophrenics, suggesting that P300 could be used to predict the progression of elderly schizophrenics」，讨论更进一层，写「the latency and amplitude of P300 are reliable tools for predicting violent behavior」，并举出「low price, short time consumption, easy-to-obtain results, and simple operation」作为推行的理由。要支撑「预测」，至少需要一条时间箭头：脑电测量在暴力事件之前，且两者之间的间隔有明确定义。`## Detection and analysis of auditory P300` 说脑电「measured within 3 days after admission」，`## Assessment of BVC` 说量表「twice a day for three consecutive days」，两个窗口重合；结局变量本身又从未定义。在这种情况下，P300 与暴力风险之间即使有统计学关联，也只能读作同期相关。同期相关在临床上有意义，但它支持的是「横断面风险分层」，不是「预测」；两者的差别在于前者无法回答「测完之后多久会发生」。

同一处还有一个未经检验的隐含假设：作者假定 P300 是稳定的个体特质。要成立，需要报告 5 次测量的重测信度或 ICC，而全文把 5 次压成一个数，没有任何一致性指标。若 P300 本身的个体内变异与组间差异同量级，那么靠单次测量做风险分层就是随机分配。

### 没有对照组，所以「延长」「降低」都没有比较基准

`## DISCUSSION` 的局限段自己写了「This was a single-cohort study without a control group」。这句话的代价比作者承认的更大。全文的核心表述是「latency ... was higher」「amplitude ... was significantly lower」，比较对象都是「低危组」，即同一批老年精神分裂症患者中 BVC 得 0 分的那 145 人。这只能说明患者内部的相对差异，不能说明任何一组存在异常。表 2 的绝对值为潜伏期 376.28–389.71 ms、波幅 6.78–7.81 μV，没有健康老年对照、没有年龄匹配的常模、没有同设备的实验室参考值，读者无法判断这些数字属于正常范围还是异常范围。论文标题与摘要使用「临床特征」一词，暗示在描述某种病理特征，而实际上描述的是同一疾病内部按暴力风险划分的梯度。

对照组缺失还影响另一个方向：老年精神分裂症患者的 P300 本身受病程、年龄、用药、共病影响，而这些因素在三组间的分布本就不均衡（表 1 的规律服药 27.87% / 61.76% / 67.59%，自愿住院 11.48% / 28.43% / 44.14%）。没有外部对照，就无法把「P300 差异」与「这批人的 P300 本来是什么样」区分开。

### 效应量与重叠度决定了它不能用于个体判断

把表 2 的数字摊开：潜伏期 389.71、383.29、376.28 ms，三组的标准差分别是 34.91、36.19、33.21 ms；波幅 6.78、7.24、7.81 μV，标准差 2.13、1.98、1.95 μV。高危与低危的均值差在潜伏期是 13.4 ms，在波幅是 1.03 μV；以合并标准差折算，标准化差值约 0.4 与 0.5，属于小到中等效应。换个说法：两组分布的重叠面积在八成以上，绝大多数高危患者的 P300 落在低危患者的取值范围内。要把这样的指标用于个体层面的风险判断，必须报告敏感度、特异度、阳性预测值与 ROC 曲线下面积在某个切点上的表现；全文一个都没有。摘要与结论只写「significantly lower」「p < .05」，把群体层面的统计显著性直接翻译成「可用于评估暴力水平」，这一步跨得很大。

同一组数字还显示，梯度是断的：潜伏期高危对中危无差异、中危对低危无差异，只有两端有差异；波幅同样如此。三组的顺序虽单调，但相邻组之间没有统计学台阶，唯一显著的是极值比较。这种形态更像阈值或抽样波动，而不是随暴力风险线性变化的生物学梯度。作者在讨论里把它描述成「the P300 latency has a tendency to prolong with the increase of the level of risk of violence」，用 tendency 掩盖了相邻组不显著这一事实。

### 「P300—认知缺陷—暴力」这条链只有第一环被测过

`## INTRODUCTION` 铺设的机制是：精神分裂症患者存在广泛认知损害，P300 是认知功能的早期电生理指标，认知损害加情绪调节障碍使患者在特定应激下产生暴力。讨论用近一整段的篇幅复述这条链。但在本文的数据里，只有 P300 与暴力风险分组两个变量；认知功能没有任何量表测量（全文没有 MCCB、MoCA、MMSE 或任何认知测评），情绪状态没有测量，应激事件没有测量。也就是说，链条的中间环节全部是文献推断，不是本文的实测。`## DISCUSSION` 的局限段承认了「the situational stressors and patients' emotional state were not included」，但没有承认认知功能本身也没有测——而这恰恰是链条上最关键的一环。

这一点决定了本文不能声称解释了机制，只能声称观察到一个关联。讨论中「Because P300 is an early indicator of cognitive dysfunction, it may be able to predict violent behavior」这句话，前提（P300 反映认知）来自他人文献，结论（能预测暴力）需要本文数据支持，而本文数据只是一次同期比较。

### 用药状态是最大的未测量混杂，而入组标准与表中数据互相矛盾

`## Subjects` 的纳入标准第 2 条写「being without electric convulsions, not taking antipsychotic drugs or sedatives 2 weeks before enrollment」，即入组前两周未服抗精神病药与镇静药。表 1 却报告「Regular medication」在高危组 17 人（27.87%）、中危组 63 人（61.76%）、低危组 98 人（67.59%），χ² = 28.754，P < .001。若全部患者都已停药两周，这 178 名「规律服药」者指的是什么？最可能的解释是「既往规律服药史」而非当前用药，但正文没有这样写。无论哪种解释，都带来一个无法回避的混杂：抗精神病药物对 P300 潜伏期与波幅有明确影响，而服药比例在三组间相差 40 个百分点，且差异高度显著。服药少的人 P300 更差、暴力风险更高，这条路径足以单独解释表 2 的全部差异。作者在讨论中没有提到用药这一混杂，也没有做任何按服药状态分层的分析。

对老年精神分裂症患者实施两周药物清洗，本身在临床上极难执行，也涉及伦理问题：老年患者的停药风险（复发、激越、躯体并发症）远高于年轻患者。论文对此既未说明清洗的实际执行情况，也未说明伦理委员会如何看待这一设计。

### 「与前人一致」的三处引用都不支持作者的结论

讨论在比较段写「Si Jianli et al. revealed that there was no significant difference in P300 latency between male schizophrenia patients with a high risk of aggression ... and those with no risk of aggression, but the amplitude was significantly reduced」。紧接着的一句是「Our study showed that the latency and amplitude of P300 in the high-risk group were significantly higher than those in the low-risk group. Consistent with the above research results」。这里有两层问题。第一，所引研究的结论是「潜伏期无差异、波幅降低」，本文的结论是「潜伏期升高、波幅降低」，只有一半相同，用 consistent 概括不成立。第二，本文的波幅在高危组是 6.78 μV、低危组 7.81 μV，高危组更低，而这句话写的是「latency and amplitude ... were significantly higher」，把波幅的方向写反了。讨论随后又称「the lack of statistical difference in latency between the two groups in their study may be related to the threshold selection of the BVC risk scale assessment」，用阈值差异解释他人结果与自己的不同，却同时宣称两者一致——这两种说法不能并存。

同一段还引「Jeon et al. pointed out that BVC > 2 was more appropriate as the threshold of high violence tendency, while Lockertsen et al. believed that BVC > 4 was more appropriate」。若这两条引用为真，则本文采用的分界（0 / 1–2 / 3–6）本身处在被质疑的位置上，而作者只是把它当作背景一笔带过，没有做任何敏感性分析（例如改用 > 2 或 > 4 重新分组）。分组阈值一变，三组的 n 与 P300 均值都会变，表 2 的结论未必保留。这是本文最该做而没有做的一项稳健性检验。

### 这篇证据实际能支撑的三句话

剥去因果与预测的语言，本文能支撑的表述是：第一，在这批老年精神分裂症住院患者中，BVC 评分为 3–6 分者的 P300 潜伏期比 0 分者长约 13 ms、波幅低约 1 μV，两端比较的 P 值小于 .05，相邻组之间无差异；第二，既往暴力史、妄想被害、规律服药与自愿住院在三组间的分布不同；第三，多因素模型中 P300 两个参数与分组相关，但模型的编码方向、被校正变量与判别力均未交代。不能支撑的是：P300 可以预测暴力、P300 是独立的危险因素、P300 差异源于认知缺陷、结论可外推到社区老年患者或非住院人群。值得注意的是，作者自己在局限段写了「all results should be interpreted cautiously」，这句话与摘要、结论、讨论中「reliable tools for predicting」的语气并不一致；读者应以哪一句为准，论文没有给出依据。

### 无法核实（需补充材料）

「severe violence」的定义与观察期；BVC 六次评分与 P300 五次测量的汇集方式及重测信度；入组时患者真实的用药状态（停药两周与 27.87%–67.59% 规律服药的矛盾）；抗精神病药种类、剂量与等效氯丙嗪剂量；是否做过按服药状态分层的分析；BVC 阈值敏感性分析；认知功能、情绪状态与应激事件的测量；健康对照或常模数据；ROC 分析、最佳切点与预测指标；既往暴力史的信息来源（自报、家属代述或病历）。以上决定核心关联能否成立，正文均未提供。

DeepSeek
