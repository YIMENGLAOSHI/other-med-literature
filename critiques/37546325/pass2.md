# 夜班工作对早年经历地震应激成人代谢综合征的影响（*Frontiers in Public Health*，2023）
证据基础：全文（*Frontiers in Public Health*，2023；DOI: 10.3389/fpubh.2023.1139113，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 讨论把「婴儿期暴露」写成 greatly higher，而作者自己的调整模型里它不显著

`## Discussion` 中有一句「More importantly, our findings suggest that workers exposed to earthquake stress during infancy have a greatly higher risk of MetS, and this risk increases further for those who work night shifts.」这句话包含两个断言。第一个断言在表 1 里的支撑是 21.3% 对 17.8%，在表 3 里是 OR 1.278（95% CI 0.843–1.937，p = 0.247）——置信区间跨过 1，p 远大于 0.05。用 greatly higher 描述一个在调整后不显著的结果，不是措辞选择，而是与自己的输出相反。第二个断言（夜班使其进一步升高）在表 3 里没有任何对应项，因为班次变量根本没进模型。

摘要的 Conclusion 走得更远：「Earthquake exposure during pregnancy is an independent risk factor for MetS.」这里的 independent 依赖模型是否真正校正了主要混杂，而模型既无年龄，也无童年创伤、成年生活事件与职业因素。在暴露由出生队列决定的设计里，independent 这个词没有着落。

同一段还写「Specifically, our findings confirm that individuals exposed in infancy are more susceptible to MetS - especially if they experience sleep rhythm disturbances in adulthood.」confirm 是一个比 support 强得多的动词，而本文既没有重复测量，也没有外部验证，只是一个 870 人的单中心横断面调查。

### 夜班是「当前班次」，MetS 是「当前状态」，中间的时序是空的

分组依据是调查时点的排班（「participants were classified into the day shift ... and the night shift」），结局是同一时点按判据算出的 MetS。两者之间没有时间差，因此无法排除三条反向路径。第一，健康工人效应：长期上夜班需要较好的体力，代谢状况差的人可能已主动或被动调离夜班，这会把夜班组的 MetS 患病率压低。第二，临床调岗：已诊断高血压、糖尿病或肥胖的矿工，在职业健康管理中被建议转白班，这同样会稀释夜班组的风险。第三，顺序不明：究竟是夜班导致代谢异常，还是代谢异常者被安排到夜班（例如资历较浅者），数据无法区分。

夜班年限完全缺失使这一问题更加棘手。若暴露组中上夜班者多为近期入职、夜班年限很短，那么观察到的关联就更可能来自选择而非暴露。讨论引用的既往研究讲的是「permanent night shift」与「permanent day work」的长期对比，本文的分组没有说明是否固定，这一点决定了结果能否与文献并置。

### 一个 86 人的格子承载了全文的核心，而这个格子与同批其他格子矛盾

表 2 的六格中，只有婴儿期暴露组的夜班格达到显著（31.4% 对 15.8%，χ² = 8.053，p = 0.005）。其余五格是：未暴露组 21.6% 对 16.1%（p = 0.210）、产前暴露组 27.3% 对 26.0%（p = 0.833）。把六格并排看，夜班与 MetS 的关系在三个组里的方向一致（夜班都略高），但幅度差别极大，且只有一格跨过显著线。这种形态要么说明存在真实的效应修饰（夜班只对婴儿期暴露者有害），要么说明这是六次比较中的一次偶然。要区分两者，需要交互项检验与多重性校正，本文两样都没有。

若按效应的合理性推演，产前暴露组是全文认为风险最高的组（26.4%，调整后 OR 1.644，p = 0.012），而这一组的夜班效应几乎为零（27.3% 对 26.0%）。也就是说，在作者自己认定为「最脆弱」的人群里，夜班没有额外作用。这一内在不一致在讨论中完全没有提及，作者只写「in the unexposed group (21.6% vs. 16.1%, p = 0.210) and the prenatal exposure group (27.3% vs. 26.0%, p = 0.833 Table 2), night shift workers had slightly higher rates of MetS」，用 slightly 把产前组的零效应抹平。

### 童年创伤与成年生活事件测了却没有用，而它们是这条路径上的关键混杂

表 1 里有 CTQ 与 LES 两行：CTQ ≥26 者占 90.4%、91.8%、90.8%，LES ≥32 者占 27.2%、24.2%、30.0%。这两组数据在此后的任何分析中都不再出现——既没有进入表 3 的模型，也没有在讨论里被解释一句。这一点很重要，因为童年创伤与成年生活事件本身就是 MetS 的已知风险因素（作者在别处引用的文献正是这么说的），而且它们与「是否经历地震」在时间上重叠（地震发生在 1976 年，童年创伤量表覆盖的正是此后若干年）。不校正它们，地震暴露的系数里就混着童年逆境的贡献。

CTQ 的数据本身还暴露出一个测量问题：以 26 分为界，超过九成的人被判为「有童年创伤」。这个比例意味着界值几乎没有区分度——在一个几乎人人都是「暴露」的变量上，任何与之相关的分析都不可能得到有意义的结果。作者既没有报告 CTQ 的分布，也没有说明为何选 26 分，更没有对这个显然失效的界值作出任何评论。相对地，LES 的界值（≥32）在有创伤组与无创伤组之间至少给出了 24% 至 30% 的划分，这一项本来是可以用的。

### 母亲孕期疾病的排除标准在 38 年后无法核实，而且排除的正是可能的中介

`## Subjects` 写「Individuals whose mothers had infections, hypertension, epilepsy or seizures, diabetes, thyroid disease, or coronary heart disease during pregnancy were excluded. Individuals whose mothers experienced other traumatic events apart from the earthquake during pregnancy were excluded.」`## Subject evaluation` 说明这些信息来自「the participants' mothers' conditions during pregnancy」的访谈，即受试者本人的回忆。让 38 至 40 岁的人回忆母亲在 1976 年前后的感染、癫痫、甲状腺疾病与冠心病，其准确性极低；而「母亲孕期是否经历过地震以外的其他创伤」这一条，恰恰与地震本身高度相关（同一场灾难中的丧失、迁移、饥饿），回忆的方向性偏倚难以估计。

更实质的问题是这类排除在因果结构上做了什么。母亲孕期的感染、高血压、糖尿病与胎儿的不良代谢编程直接相关，它们既是地震应激的下游后果（灾后医疗中断、营养不良、感染流行），又是子代 MetS 的上游原因，属于典型的中介变量。把带有这些情况的人排除，等于在暴露与结局之间切断了最可能的一条通路，会使观察到的效应偏向零；同时，被排除者的数量与特征完全没有报告，读者无法判断这一刀切掉了多少人。若被排除者集中在暴露组（灾后孕期并发症更常见），样本的组成就被系统改变。

### 机制部分全部是文献搬运，本文一个激素也没测

讨论用四段篇幅铺陈机制：母体营养不良与特定氨基酸失衡、钙锌与维生素 D 缺乏、胎盘 DNA 甲基化、HPA 轴与皮质醇觉醒反应、肠道菌群失调、瘦素与胃饥饿素、内源性大麻素 2-AG。这些内容在本文数据中没有任何对应测量：没有出生体重、没有母体营养指标、没有甲基化检测、没有皮质醇、没有 ACTH、没有菌群测序、没有瘦素或胃饥饿素。`## Conclusions and future research` 自己写「Future research should use larger sample size to explore hormonal indicators related to early-life stress such as HPA axis-related hormones」，这句话实际上承认了激素指标尚未测量。

把六条机制并列陈述，在读者那里产生的效果是「机制已被充分理解」，而实际状态是「一条都未在本研究中检验」。对一篇以流行病学关联为主的论文，机制段落应当收窄到与实测变量对应的范围，或者明确标注为推测。

### 这篇证据实际能支撑的三句话

剥去因果与机制语言，本文可以支撑的是：第一，在这批 870 名开滦矿业集团矿工（男性 805 人）中，产前经历 1976 年唐山地震者的 MetS 时点患病率为 26.4%，未暴露者为 17.8%，调整性别、吸烟、睡眠时长与地震暴露后 OR 为 1.644（95% CI 1.115–2.423）；第二，婴儿期暴露组的夜班工人 MetS 患病率（31.4%）高于同一组的白班工人（15.8%），这是未校正的单格比较，p = 0.005，未做多重性校正；第三，当前吸烟与每晚睡眠不足 7 小时与更高的 MetS 患病比值相关。不能支撑的是：夜班「导致」MetS、婴儿期暴露是独立的危险因素、地震应激通过 HPA 轴或肠道菌群起作用、结论可外推到女性或非矿工人群。

值得单独指出的是，作者在 `## Limitations` 里写了「Other factors that were not included here such as diet and exercise may confound our analysis」，并在同一段强调已校正性别，却没有提到年龄、童年创伤、夜班年限这三项。局限段的取舍本身就是一个信号：被写进去的局限是无关痛痒的（饮食与运动确实难量化），被略去的局限是致命的。

### 无法核实（需补充材料）

夜班年限、轮转方式与最近一次夜班的时点；因代谢异常而调离夜班的人数；六次比较是否做过多重性校正；night shift × earthquake exposure 交互项的检验结果；CTQ 与 LES 为何未进入模型；CTQ 26 分界值的来源与本样本分布；母亲孕期疾病的核实来源与被排除者的人数、组别分布；31 名拒绝采血者的问卷数据；出生体重与孕周；是否有皮质醇、胰岛素、瘦素等任何激素测量；饮酒量是否量化。以上决定核心关联能否成立，正文均未提供。

DeepSeek
