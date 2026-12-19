# HALP 评分与 III 期肺鳞癌根治性放疗患者预后的相关性（*Journal of Thoracic Disease*，2024）
证据基础：全文（*Journal of Thoracic Disease*，2024；DOI: 10.21037/jtd-24-1513，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### "most important factor"与自己的表格相反

摘要写"the multivariate analysis showed that a low HALP score was the most important factor in OS (HR =1.538, 95% CI: 1.137–2.079; P=0.005)"。可 Table 3 里同一模型的 PNI 是 HR=2.010（1.479–2.732，P<0.001），TNM IIIC 是 HR=1.921（1.292–2.875，P=0.001），两者的点估计与显著性都强于 HALP。若以 HR 大小排序，HALP 在四个变量中排第三；若以 P 值排序，同样排第三。摘要的"most important"没有任何口径可以支持，属于形容词越过结果。这一句是全文被引用概率最高的句子，也是与自身表格冲突最直接的一处。

### 结论里的因果方向被写反

正文写"In addition, the independent risk factors for OS were low PNI score (HR =2.010…), advanced TNM stage (HR =1.921…), and no concurrent chemotherapy (HR =0.705, 95% CI: 0.511–0.973; P=0.03)"。Table 3 的参照组是"No concurrent chemotherapy"，"Yes"的 HR 为 0.705，即接受同步化疗者死亡风险更低、同步化疗是保护因素。正文把它写成"no concurrent chemotherapy"是危险因素并把 0.705 挂在它名下，方向恰好相反。对一项以"哪些因素独立影响生存"为核心结论的研究，把保护因素写成危险因素，等同于把结论倒置。

### 界值来自数据本身，预后价值被乐观偏倚抬高

作为预后标志物研究，本文的界值不是预设的临床阈值，而是由 X-tile 在本队列内搜索得到（`Optimal truncation value for continuous variables` 报告 HALP 24.3、PNI 45.2、SII 865.4）。这带来两层问题。其一是循环性：界值由结局（OS、PFS）决定，再用同一结局评价该界值的判别力，等于用答案定义问题。其二是可迁移性：作者在讨论中列举胰腺癌 44.56、前列腺癌 22.2、胃肠间质瘤 31.5、食管鳞癌 31.8 等不同界值，自己却给出 24.3（另一处 23.2），这说明 HALP 的"阈值"高度依赖人群与癌种，本文的 24.3 不能被其他中心直接使用。作者在局限中承认"there is no uniform standard at this stage"，但摘要与结论仍以确定的界值陈述结论。

### 单中心 206 例、93.7% 男性，外推范围极窄

Table 1 显示 193 例男性、13 例女性，年龄段 28 至 83 岁，全部为 III 期鳞癌且均接受根治性放疗。这一构成与我国男性吸烟人群的肺癌流行病学一致，但也意味着女性、非吸烟者、腺癌、可手术者全部缺席。作者在局限中只写"single center and the sample size was relatively small, which might have led to selection bias"，没有讨论性别构成对外推的限制，也没有讨论 2011 至 2020 年间放疗技术（三维适形到调强）、支持治疗与分期版本的变迁——十年跨度内治疗背景已经改变，把 2011 年与 2020 年的患者合并做 Cox 模型，时间本身就是一个未纳入的混杂因素。

### 预后标志物的增量价值从未被评估

全文没有报告任何判别或校准指标：没有 C 指数、没有时间依赖 ROC、没有 NRI/IDI，也没有把 HALP 加到含 TNM、PNI、同步化疗的基线模型后比较判别力的变化。于是"HALP 是有价值的预后指标"这一结论，实际只等于"在 Cox 模型里 P<0.05"。对临床决策而言，真正的问题是"知道 HALP 之后，我的判断比只知道分期与治疗更好吗"，本文没有回答。摘要中的"valuable prognostic factor"与结论中的"simple, feasible, and effective prognostic indicator"都属于未测量的判断，其中"effective"尤其没有依据——一个从未与现有模型比较过的指标，无法称有效。

### 治疗异质性与"根治性放疗"的定义模糊

入选标准写"clinical stage III…inoperable or refused surgery"，排除标准写"failure to complete chest radiotherapy [dose of target (DT) <54 Gy]"，处方剂量为"54–70 Gy, at 1.8–2.2 Gy/dose and a median dose of 60 Gy"。这意味着入组人群里同时存在 54 Gy 与 70 Gy、同步化疗与序贯化疗、以及 6 个周期与 1 个周期的差别。作者在局限中只提到"more patients received sequential radiation compared to the high-HALP group"，把同步/序贯当作偏倚来源一笔带过，却没有在模型中把它作为分层因素，也没有报告不同剂量层的生存。对一个以"HALP 独立于治疗"为卖点的分析，治疗变量的粗糙化会直接把疗效差异吸收进标志物效应。

### 把"首次"当作新颖性证据

Highlight box 的"What is known and what is new?"写"its use in lung cancer is less common, especially in lung squamous cell carcinoma (LUSC), and has not been reported"，Discussion 首段写"This study was the first of its kind to examine HALP scores in patients with stage III LUSC treated with radical radiotherapy"，结论段又重复一次"This study was the first to investigate the utility of HALP score in predicting the prognosis of patients with stage III LUSC"。三处"首次"都没有配套的检索策略、检索时间或数据库范围，也没有说明"未见报道"是基于系统检索还是作者印象。更实际的问题是，"III 期＋鳞癌＋根治性放疗"这一限定本身就把人群切得很窄：SII 在局部晚期不可手术 NSCLC 同步放化疗中的预后研究就列在本文参考文献中（第 12 条），说明同一人群、同类指标的先行工作已经存在。以一个更窄的限定换取"首次"，并不增加结论的可信度。

### 无法核实（需补充材料）

HALP 相对既有模型（TNM＋同步化疗＋PNI）的增量判别力；C 指数、时间依赖 AUC、NRI/IDI；不同处方剂量与化疗模式的分层结果；2011–2020 年放疗技术与分期版本的变迁；性别与吸烟状态对效应的影响；失访 2 例的删失时点；HALP 在放疗过程中的动态变化——正文均未提供，本批判无法核实。

DeepSeek
