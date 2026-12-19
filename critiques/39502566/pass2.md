# 生命不同阶段多重应激事件与代谢综合征发病的关系（*Frontiers in Endocrinology*，2024）
证据基础：全文（*Frontiers in Endocrinology*，2024；DOI: 10.3389/fendo.2024.1419443，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 一个 OR 被写成了两句因果句

`## Discussion` 的首句是「In this study, workers who had been exposed to multiple stressful events during their fetal period, childhood, and adulthood were at significantly increased risk for developing MetS」，`## Conclusions` 的第一句是「Exposure to multiple traumatic events in distinct life stages increases the risk of developing MetS」。这两句的主语都是暴露，谓语都是「增加风险」，而支撑它们的只有一个 3.134 的比值比。比值比在横断面数据里是患病比值之比，既不携带时间信息，也不携带发生率信息；把它展开成「increases the risk」需要三个额外假设——暴露先于结局、结局在暴露后新发、无未测量的共同原因。本文一个都不满足：产前暴露确实先于结局，但童年与成年暴露是同一时点回顾的，结局是同一时点测定的。

这个越界不是修辞性的，因为摘要与结论会独立流通。读者从结论拿走的是「多重创伤使人得代谢综合征」，而不是「在唐山矿工中，报告三重创伤者的 MetS 患病比值约为无暴露者的三倍，置信区间下限刚过 1」。两者在临床与公共卫生场景里的分量完全不同，后者几乎不能用于任何决策。

### 成人期暴露与结局在同一次访视里测量，反向路径比正向路径更短

`## Subject evaluation` 写「trained interviewers gathered socio-demographic information ... during in-person interview」，`## Physical measurements` 与 `## Biochemical measurements` 写的是同一天完成的体检与晨起空腹采血。也就是说 LES 的 32 分阈值与 MetS 的判定来自同一个上午。反向因果在这里不是理论上的可能性，而是一条更短、更具体的路径：一个已经患有腹型肥胖、高血压、糖代谢异常的中年矿工，会因此就诊、服药、被单位调整岗位、承担医疗支出、家庭角色改变，LES 记录的生活事件条目自然会更多。文中引用的一处旁证恰好指向这个方向——「A cohort research on middle-to-old-age subjects found that persons suffering more Life Event Scale (LES) factors at baseline had a significantly increased waist circumference during the 6.5-year follow-up」，那是前瞻设计，本文不是。

童年创伤这一支至少有时间上的先后，但它依赖 CTQ-SF 的回顾性自评，测量时受当前情绪状态、依恋风格与作答倾向影响，而当前情绪状态又与慢性病共存。作者没有报告量表的缺失率与内部一致性，也没有做任何敏感性分析（例如只保留产前暴露这一客观变量重跑模型）。对一篇结论如此肯定的论文，缺这一项很关键：产前暴露是唯一不依赖自报的暴露，单独用它做分析，能立刻告诉读者三个自报暴露贡献了多少。

### 机制目标落空，讨论仍按机制成立的语气展开

`## Introduction` 的最后一段明确设定了机制目标：「It is unclear that repeated, multiple stresses throughout the human life span contribute to the increased risk of MetS by dysregulating the CRH system. Therefore, this study explored the mechanism of multiple stress and MetS by examining basal plasma CRH levels.」这等于把 CRH 立为中介变量。结果是 `## Association of exposure to stressful events and CRH levels` 一节的「No significant differences among the four groups were observed in CRH levels」，四组均值 147.5、143.5、158.8、133.8，最大相对差约 10%。

讨论没有据此撤回假设，反而用「mild higher」「mild lower」把这些差异重新描述成一种形态，再以 McEwen 的 allostatic overload 解释「两期暴露偏高、三期暴露偏低」这一方向相反的图景。问题在于：如果三期暴露组（MetS 率最高）的 CRH 最低，那么「多重应激通过 CRH 系统失调导致 MetS」这一链条在本文数据里是被否证的，而不是被支持的。作者用「耗竭」补上这个缺口，但正文既无皮质醇、也无 ACTH、也无昼夜节律采样，耗竭假说无法在本数据内检验。把无差异的指标写进机制讨论，会让只读讨论的读者以为机制已被证实。

值得注意的是，CRH 这条线在摘要与结论里完全消失了。摘要在 Results 里只报 MetS 率与两个 OR，Conclusions 只有两句。一个被写进 Introduction 作为研究目的的核心指标，在结论中不作任何交代，属于选择性报告：结果不利的预设目标被静默移除。

### 选择偏倚没有被承认，反而被一句引用不存在结果的话挡了回去

`## Subjects` 写「Miners from Tangshan, China, were recruited ... Workers of the Kailuan Mining Group were evaluated」，结果一节写「We screened Kailuan Mining Group's employees, and 672 employees agreed to participate」。从「screened」到「agreed」之间没有人数，因此应答率无法计算，这是本篇最基础的不可复现之处。更要紧的是这条链条上的三重筛选：其一，只有在岗职工被纳入，MetS 严重者可能已因病离岗或退休，健康工人效应会压低暴露组的患病率、也压低对照组的患病率，方向不确定；其二，1976 年地震的亲历者能活到调查年份并仍在岗，本身已通过死亡与失能的双重筛选——文中自己写了地震「led to 242,000 deaths and 164,000 serious injuries」；其三，暴露窗内出生的人与窗外出生的人在同一个矿区的同一个工种里被比较，工种分配是否与出生队列相关，文中没有交代。

`## Limitations and future research` 处理性别问题的方式尤其需要点出。原文写「Moreover, the majority of subjects were men, hence limiting the generalizability of results to women. Nevertheless, there was no significant difference in the incidence of MetS between men and women in the four groups (Table 1).」但表 1 只有四组的性别构成（168/15、237/25、145/5、30/1，检验值 7.254，P = 0.064）与四组的 MetS 计数，没有任何按性别分层的 MetS 率，也没有性别与暴露的交互检验。表 1 无法支持「男女之间 MetS 发生率无差异」这句话。这是用一个不存在的结果来消解一条真实的局限：全样本女性仅 46 人，其中 3-exposure 组只有 1 人，任何性别比较都不具备检验效能，正确写法是承认无法评估，而不是宣称已评估且无差异。

### 与既有文献的「一致」建立在不可比的设计上

讨论把本文结果与荷兰饥荒队列、ACE 累积研究、Hoorn 研究并置，多次使用「consistent with」。但这些研究的设计与本文不在一个量级上：荷兰饥荒队列有出生体重、有孕期分层、有医疗档案与长期随访；Jacqueline 等人的 ACE 研究用的是 ≥4 次的累积剂量与前瞻性的腰围、BMI 变化；Hoorn 研究是队列随访的 incident MetS。本文是一次横断面调查加回顾性量表，暴露强度只有 0/1/2/3 的计数，结局只有一次判定。把一个 3.134 的横断面比值比说成与前瞻队列「一致」，会把不同证据等级混为一谈。

同样被放大的还有「cumulative」这个词。讨论写「Our study suggests that the risk for developing MetS is cumulative, and the risk increases as more stressors are encountered at later stages of life」，但本文没有任何一处检验过「later stages」的修饰作用——若要检验，需要暴露次序与时间的交互，而三个暴露变量的时间先后在数据里是固定的（产前、童年、成年），本可以做次序分析却没有做。二重暴露的三个亚组（d 20.3%、e 20.0%、f 11.8%）彼此差异明显，e 组几乎等于 3-exposure 组的一半，这恰恰提示「哪两个阶段组合」比「几个阶段」更重要，而作者只用「童年影响较轻微」一句带过。

### 这篇证据真正能支撑的三句话

把上面几条叠加起来，本文可以支撑的表述相当有限：第一，在这批唐山男性矿工中，同时报告产前地震暴露、童年创伤与成年生活事件者的 MetS 时点患病率（48.4%）高于其余各组；第二，这一差异在校正教育、收入、吸烟、饮酒与糖尿病/心血管病史后仍然存在，但未校正年龄；第三，CRH 在四组间无差异，HPA 轴通路在本数据中未获支持。不能支撑的是：多重应激「导致」MetS、风险随暴露数目「线性累积」、结论可外推到女性或一般人群、机制经由 CRH 系统。把这三句能支撑的话与那三句不能支撑的话并列，就是本文的证据边界。

### 无法核实（需补充材料）

产前暴露组母亲在地震时的居住地与孕周分布；CTQ-SF 与 LES 的缺失率、内部一致性与重测信度；成年生活事件的发生时间是否早于 MetS 诊断；是否做过只保留客观暴露（产前）的敏感性分析；按性别分层的 MetS 率与性别×暴露交互项；在岗状态、离岗与退休人员的流向；工种、粉尘与噪声等职业暴露；饮酒量的量化（文中只有 current/ex/never 三分）；吸烟的包年数；收入与教育的缺失比例。以上信息决定 3.134 这个数字能否被当作独立效应，正文未提供。

DeepSeek
