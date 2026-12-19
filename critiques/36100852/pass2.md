# 焦虑与抑郁症状对老年美国人跌倒相关结局的预测：一项纵向研究（*BMC Geriatrics*，2022）
证据基础：全文（*BMC Geriatrics*，2022;22:749；DOI: 10.1186/s12877-022-03406-8）

## 第二遍：证据强度、偏倚与结论边界

### 预测因子与结局共享"担忧"这一构念

GAD-2 的第二题是 "been unable to stop or control worrying?"，而结局的第一问是 "In the last month, did you worry about falling down?"。两者都由同一位访员、在同一次访谈中、就同一个"过去一个月"的时间窗、以自报方式获得。这意味着"焦虑预测跌倒担忧"在很大程度上可能是同一心理状态的两次表述：一个容易对各类事情担忧的人，在两个相邻的问题上都会答"是"。作者用调整 T1 结局来缓解这一点，但 T1 结局与 T1 焦虑是同期测量，调整只能处理"基线水平差异"，处理不了"同一时点的共同方法变异"。要排除构念重叠，通常需要一个阴性对照结局（例如同样自报的"担心经济状况"或"担心被诈骗"），若焦虑对这些结局的关联强度与对跌倒担忧相当，则所谓"特异关联"就不成立。全文没有这类对照。

### 把"调整后不显著"解释成"焦虑削弱了抑郁的作用"

Results 与 Discussion 都强调：抑郁症状在加入焦虑后失去显著性，并写 "suggesting anxiety symptoms may weaken the effects of depressive symptoms on activity restrictions"，随后呼吁 "Further investigations are needed to clarify the role of anxiety symptoms on the pathway from depressive symptoms to activity restrictions"。这是把统计调整当作机制推断。两个高度相关的暴露同时入模时，系数变化主要反映共线与测量误差的重新分配，而不是一个变量"削弱"了另一个；要谈通路，需要中介分析（并检验间接效应），要谈效应修饰，需要交互项——文中两者都没有。按 Table 1 各组 "Yes" 例数相加，焦虑症状共 641 例、抑郁症状共 796 例，而正文写 "Three hundred one participants experienced both anxiety and depressive sympotms"（原文拼写），即约 47% 的焦虑者同时有抑郁症状；在这种重叠下，两个系数的此消彼长几乎是必然的。

### 效应量贴近无效线，且没有做多重性控制

完全调整模型（Model 3）给出的三个关键估计是：焦虑对"恐惧但无限制" RRR 1.33（95% CI 1.02–1.72）、焦虑对"活动限制" RRR 1.41（1.04–1.90）、抑郁对"活动限制" RRR 1.18（0.89–1.57）。前两个区间的下限都只比 1 高一点点。研究做了三套模型（焦虑单入、抑郁单入、两者同入）× 两个结局水平 × 三个调整层级，共十余次检验，没有做任何多重比较校正，也没有计算 E-value 或做未测量混杂的敏感性分析。在这种精度下，"独立风险因素"这一定性判断对模型设定非常敏感：把年龄从连续变量改为分类、把平衡问题从二分类改为三分类，或者把"跌倒史"从协变量中移出（它可能是中介），1.33 与 1.41 都可能跨过 1。

### "预测"一词与实际提供的证据不匹配

标题与摘要使用 "predicting"、"predictor"、"independent risk factor"，但全文没有报告任何预测性能指标：没有 C 统计量、没有校准曲线、没有决策曲线，也没有把模型用在任何留出样本上。一个只能给出 RRR 的流行病学关联模型，与一个能用于筛查的预测模型是两件事。作者在结论中直接转向行动建议——"we should pay special attention to older individuals with anxiety symptoms"、"anxiety symptoms should be screened for early detection"——但要在社区落地筛查，需要的是阳性预测值、需要筛查的人数（NNS）以及在本地人群中可复现的阈值；这些都没有。把关联研究的 RRR 读成筛查依据，是本文结论部分最常见的误用入口。

### 结局不是跌倒，而是对跌倒的担忧

标题写 "fall-related outcomes"，读者容易理解为跌倒、受伤或骨折。实际测量的两个结局是"过去一个月是否担心跌倒"与"这种担心是否限制了活动"，属于心理与行为层面；真正的跌倒只作为协变量 "fall history" 进入模型（Table 1 中跌倒史在恐惧组的比例为 45.2%、限制组 55.6%）。把"活动限制"称为跌倒相关硬终点并不成立，它既可能由跌倒恐惧引起，也可能是跌倒的结果，还可能是功能下降的共用表现。全文没有分析随访期内实际发生的跌倒，因此"预防跌倒"这一公共健康落点缺少直接支撑。

### 反向因果与双向关系被提及但未处理

Background 明确写了抑郁症状与跌倒恐惧之间存在 "bidirectional, mutually reinforcing relationship"。但模型只估计 T1 症状到 T2 结局的方向，没有交叉滞后模型、没有把 T2 症状纳入、也没有用工具变量或结构方程区分方向。考虑到 T1 焦虑与 T1 跌倒恐惧是同期测量的，而 T2 结局与 T2 的焦虑并未同时建模，"焦虑是原因"这一解读至少与"焦虑是既有恐惧的表现"同样符合数据。作者在 Discussion 中把焦虑写成 "can be the driving factor for fear of falling"，这一因果措辞超出了单向模型的识别能力。

### 与既往研究的比较有两处自我加冕

Discussion 写 "we can say that the results of our study can be better interpreted and generalizable because of the large sample size and a more balanced female proportion (58.1%)"，比较对象是一项 N=25 的试点研究。样本量大确实是优点，但"更具外推性"需要加权与代表性分析支撑，而本文恰恰没有加权；女性比例更均衡也不能替代对性别交互的检验。另一处是 "Payette's study was a small, pilot study (N = 25) with a high proportion of women (88%)"，这一句本身准确，但它把读者注意力引向对方样本的缺陷，而没有交代自己在测量与设计上的对等弱点。

### 无法核实（需补充材料）

焦虑与抑郁的实测相关系数；交互项检验结果；中介分析（若做过）；随访期内实际跌倒的发生率；未测量混杂的敏感性分析；不同切点下的结果；加权分析结果——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
