# TRIOL 通过双向调控小胶质细胞与神经元介导的血肿清除减轻脑出血损伤（*Redox Biology*，2025）
证据基础：全文（*Redox Biology*，2025；DOI: 10.1016/j.redox.2024.103487，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 同一个胶原酶模型，两处剂量相差十倍

"Animals and ICH model" 一段写 "collagenase (0.05U/5min for each mouse) was injected into the right corpus striatum"，结果部分 "TRIOL ameliorates ICH injuries and improves recovery of neurological function caused by collagenase injection" 一段却写 "collagenase (0.5U) was injected into the striatum of mice to induce ICH"。0.05 U 与 0.5 U 相差十倍，而胶原酶剂量直接决定血肿大小、损伤范围与行为缺损程度，也决定 Figure 2 至 Figure 9 的全部基线。读者无法判断实际用的是哪一个；若各批实验剂量不同，图间比较即失去共同基线。这是全文最需要作者逐条核对的一处数字。

### 血肿体积公式不成立

"All the accumulated hemorrhagic volume on 1 day and 7 days post-ICH" 一段给出 "hematoma volume (mm3) = area of every section (mm2) × 6 (section number) × 1 (thickness of section; mm)"。体积应为各层面积之和乘以层厚，公式里把"每层面积"直接乘层数与厚度，只有在"每层面积相同"的假设下才近似成立，而血肿在冠状面上显然逐层变化。同一段还写 "both ipsilateral hemispheres were removed"——"both" 与 "ipsilateral" 自相矛盾，实际取的是同侧半球还是双侧，无法确定。分光光度法那条路径同样只写 "Equivalent hemorrhage volume (μL) of the supernatant was calculated from a standard curve obtained with known amounts of blood"，未交代标准曲线的浓度点数与线性范围。

### 样本量从 3 到 15 不等，没有任何依据

各组动物数极不均衡：Figure 1 为 Sham 7、ICH+HP‑β‑CD 6、ICH+TRIOL 5；Figure 2 为 12、15、13；Figure 2 的 MRI 与 HE 分别只有 "n = 3" 与 "n = 4"；Figure 3 血肿体积第 1 天 "each group n = 4"、第 7 天 "each group n = 6"；Figure 4 为 n = 4；Figure 5 的 Western 与免疫荧光为 "n = 3, respectively"；Figure 9 的 Nissl 为 n = 4、FJC 为 n = 3。全文没有样本量估算，也没有说明为何同一批实验在不同读出上取不同数量。以 n = 3 的 Western 做剂量组间比较，且同一膜上跑 4 个浓度，统计效能极低；以 n = 4 的动物做 MRI 体积定量，测量误差本身就可能覆盖组间差异。

### 统计方法与图注互相矛盾

文末 "Statistical analysis" 写 "Statistical analysis was performed by One‑way ANOVA and Two‑way ANOVA to analyze multiple groups with Dunnett's post hoc test, using GraphPad Prism 6 software"，而 Figure 1、Figure 3、Figure 4、Figure 5、Figure 6、Figure 7、Figure 8、Figure 9 的图注一律写 "one‑way ANOVA followed by Tukeys post-test"。Dunnett 用于多个处理组与单一对照的比较，Tukey 用于所有两两比较，两者对应的比较家族不同，p 值也不同。全文数十个终点、每个终点 3–4 组、组间两两比较，未提任何多重比较校正或错误发现率控制；所有图只给星号档位，不给效应量与置信区间。对以"减少血肿体积""降低 MDA"这类连续变量为核心结论的研究，缺少效应量意味着读者无法判断差异的量级。

### 体内只有一个剂量，且无法区分预防与治疗

"Animals and ICH model" 一段写 "TRIOL at dosages of 60 mg/kg dissolved in 20 % 2‑Hydroxypropyl‑β‑cyclodextrin (HP‑β‑CD) was administered intravenous (i.v.) at 1 h and once a day for 7 days after ICH induction"。体内全程只有 60 mg/kg 一个剂量，没有低剂量或高剂量组；体外则用 10、20、40 μM 三档。于是"剂量依赖"只存在于细胞层面，体内无法判断 60 mg/kg 是否接近最优、是否存在治疗窗。给药始于造模后 1 h 并连续 7 天，"改善急性期损伤"与"促进恢复"两种效应混在同一方案里，无法拆分。全文也未测血浆或脑组织的 TRIOL 浓度，无法确认药物是否到达血肿周围组织。

### 随机化只有一句，盲法只有一处

"Animals and ICH model" 一段写 "Before the experiment, mice were randomly assigned to three groups"，没有说明随机方法、分层因素（体重、基线行为）与分配隐藏。"All the accumulated hemorrhagic volume" 一段提到 "A blind user measured the contours and hematoma in each section"，这是全文唯一明确的盲法环节；Clark 评分、beam‑walking、rope grip、Nissl 与 FJC 计数、免疫荧光强度定量是否盲法，均未交代。行为学评分是主观量表，缺乏盲法时，评分者对"是否给药"的预期足以改变 1–2 分的差别。

### 体外浓度与体内暴露之间没有任何桥接

细胞实验用 10、20、40 μM 三个浓度预处理 1 h，体内用 60 mg/kg 静脉注射；两者之间缺少任何换算依据：既无血浆药物浓度，也无脑组织匀浆浓度，更无蛋白结合率。小胶质细胞与神经元都是原代或 BV2 细胞，培养基中的 40 μM 与脑内细胞外液的实际浓度不可比。若体内峰浓度远低于 40 μM，则"体外有效浓度"不能用于解释体内效应；若远高于，则体外实验低估了可能出现的毒性。作者在结果中把体外与体内结果直接并列陈述（如 CD36 在 BV2 与血肿周围小胶质细胞上的上调），但这一并列在暴露层面并未被证实。

### 行为学评分的时间点与判读标准未在正文交代

Figure 1 的 Clark 评分与 beam‑walking 在造模后 24 h 完成，Figure 2 在 1、3、7 天重复；图注只写 "The Clark score (A) and the beam‑walking (B) was used to evaluate neurological function"，没有给出量表分档、单次测试时长、重复次数与取均值方式。Clark 评分含多项躯体与行为条目，评分者对给药组的预期会直接影响总分；本文未说明评分者是否盲法。Figure 2C 的 rope grip 同样如此。行为数据是"神经功能改善"这一定性结论的唯一来源，其操作定义缺失使该结论无法复现。

### 无法核实（需补充材料）

胶原酶的实际剂量（0.05 U 还是 0.5 U）；各图动物数与实验批次的对应关系；随机化方法与分配隐藏；行为与病理判读的盲法；TRIOL 的血浆/脑浓度与半衰期；血肿体积标准曲线参数；MRI 与组织学体积测量的重复性；各比较的效应量与 95% 置信区间；是否存在未发表的第二剂量组——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
