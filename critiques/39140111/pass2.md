# 河北省医学生自杀意念流行率及相关因素（*Frontiers in Psychiatry*，2024）
证据基础：全文（*Frontiers in Psychiatry*，2024；DOI: 10.3389/fpsyt.2024.1398668）

## 第二遍：证据强度、偏倚与结论边界

### "EMOTIONAL ABUSE HAS THE STRONGEST EFFECT (OR=2.76)"的表述超出了横断面数据能支撑的范围

文中将 OR=2.76（95% CI: 1.72–4.42）作为情感虐待"effect size"最大的证据，但这是横断面数据。横断面 logistic regression 中的 OR 描述的是关联（association），不是效应（effect）。童年情感虐待发生在自杀意念之前很多年（受试者当前年龄 20–25 岁，回忆创伤发生在 16 岁前），时间顺序上合理，但仍然无法排除混杂因素——比如童年情感虐待和后来选择学医可能共同反映了某种家庭结构特征（如高成就导向的父母 + 高家庭冲突），而后者也独立影响自杀风险。作者在 Abstract 和 Results 里用"strongest effect"这个暗示因果的措辞，需要谨慎。

### 童年创伤和自杀意念的报告之间存在共同来源偏倚

BSSI 和 CTQ-SF 都是自我报告问卷，同一受试者填写——这意味着两者之间的关联可能部分源于共同的回答偏倚（如对"痛苦经历"敏感度高的人既容易报告童年创伤、也容易报告自杀意念）。作者虽然在 Methods 里用了 MINI 5.0 结构化访谈（"research team conducted a structured interview with all subjects using the Mini-International Neuropsychiatric Interview (MINI 5.0)"），但 MINI 是在 4 个月后（October 2021 vs June 2021）做的，且只有"任何 mental disorders within 12 months"这一个维度——没有报告 MINI 中自杀意念模块与 BSSI 的一致性（agreement rate、kappa）。这两个评估之间的一致性对于判断自我报告 BSSI 的准确性至关重要。

### "联合效应 OR=5.39"的解释方向不明

Abstract 里写"The joint effects of CM and stressful life events were significantly associated with an increased risk of SI (OR=5.39, 95% CI: 4.15–6.98)"。但这个 OR 的参照组是什么？是"无 CM 且无 SLE"的学生吗？还是模型的 intercept？Methods 里说"联合效应"但没有给出具体的参照组设定、四个象限的人数和 OR、是否做了 multiplicative scale vs additive scale 的交互检验。如果这个 OR 是"有 CM 且有 SLE"vs"无 CM 且无 SLE"的 unadjusted comparison，那它没有控制任何协变量（性别、年龄、性格等），与前面多变量模型中 CM subtypes 的 OR 不在同一水平上。

### 压力性生活事件评估的时间窗与"过去 12 个月"的 BSSI 回忆时间窗不匹配

ASLEC（Adolescent Self-Rating Life Events Checklist）询问的是"过去 12 个月发生的压力性生活事件"，而 BSSI 的回忆时间窗作者没有说明。如果 BSSI 是"过去一周"，那"过去 12 个月的 SLE"与"过去一周的 SI"之间的时间差很大——中间的因果链可能被其他因素（如后来的支持、积极事件、情绪状态变化）稀释。反过来，如果 BSSI 是"过去一年"，两者时间窗才一致。作者未说明 BSSI 时间窗，这使得"CM + SLE 联合效应"的时间逻辑无法判断。

### 结论建议"SCREENING BOTH CM AND STRESSFUL LIFE EVENTS MAY BE EFFECTIVE"超出了研究设计的证据范围

作者在 Conclusion 里写"Screening for both CM and stressful life events may be an effective way of identifying individuals at high risk of SI"——这暗示了一个因果方向（CM + SLE → SI），并建议干预筛查。但横断面研究无法证明"筛查这些因素能降低 SI 风险"——筛查的有效性需要干预研究（如给有 CM + SLE 的学生做心理干预 vs 常规护理，然后比较 SI 发生率）来证明。作者没有做任何干预实验，却直接从关联跳到干预建议，这是典型的因果推断越界。

### 无法核实（需补充材料）

多变量逻辑回归模型的协变量选择理由和 Hosmer-Lemeshow 检验结果；MINI 5.0 与 BSSI 的一致性分析（kappa 值）；BSSI 和 ASLEC 的具体时间窗；"联合效应 OR=5.39"的参照组、四象限人数和 OR；样本的 response rate 和年级分布——这些决定 OR 值能否被解释为效应估计或干预建议依据的关键信息，正文均未提供，本批判无法核实。

DeepSeek
