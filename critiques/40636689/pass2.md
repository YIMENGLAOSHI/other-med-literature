# 心脏运动对乳腺癌放疗中心脏与左心室心肌剂量的影响（*Frontiers in Oncology*，2025）
证据基础：全文（*Frontiers in Oncology*，2025；DOI: 10.3389/fonc.2025.1503131，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### "exclusively attributable to intrinsic cardiac motion"是一个无法成立的全称判断

Discussion 开头写"Our study was conducted after this correction, and all parameters—including the gating window settings for DIBH—remained identical to those established during the initial simulation. Thus, the cardiac and LAD positional and dosimetric variations observed when DIBH was employed were exclusively attributable to intrinsic cardiac motion."这句"exclusively"要成立，前提是把摆位、勾画、配准、剂量算法四类误差全部设为常量。可本文的位移恰恰是从"每份 CBCT 重新勾画的心脏轮廓"算出来的，勾画者同一人但状态不同日，CBCT 图像质量逐次不同，MIM 的刚性配准还允许"manual adjustments"。这些来源都属于测量侧，却被这句全称判断一并归零。只要其中任何一项非零，"心脏自身运动"这一归因就不完整，据此算出的外扩边界也就混入了操作者噪声。

### 效应量小到没有临床含义，却被写成剂量学结论

全文最强的相关是 Z 方向位移与心脏 D mean（r=0.67）、V5（r=0.65），而占多数的系数落在 0.13–0.33 区间：X 方向与 V15、V20 均为 r=0.14，心脏体积与 D mean 为 r=−0.17，心脏体积变化与 LAD D max 为 r=0.06。以 r=0.14 计，决定系数不足 2%，即心脏左右位移只能解释 V15 变异的极小部分。文章用"weak""moderate"这类模糊词把这些系数分级后，仍然在讨论中写"Our findings emphasized the importance of considering cardiac volume variations when designing and implementing radiation therapy plans"。以 r≈0.1–0.2 的证据强度，最多支持"值得用 4D 影像进一步观察"，不支持"计划设计必须考虑"这一规范性主张。

### 体积与 V 指标的相关里含有数学耦合

文章反复把"心脏体积"与 V5、V15、V20、V30 求相关（Figure 2A、2B）。V 指标是相对体积百分比时，其分母就是心脏体积本身；当体积增大，同样的绝对受照体积对应的百分比会下降，于是"体积越大 V5 越低（r=−0.35）"可能只是分数定义的算术后果，而非剂量沉积模式的改变。Figure 2 的图注只写"cardiac dose parameters (in centigray)"与"cardiac volumes (in cubic centimeters)"，没有说明 V 是相对百分比还是绝对立方厘米。若为前者，这组相关不能作为生物学解释；若为后者，则与文中"V 30 and D max exhibited volume-dependent variations"的表述需要对每个指标分别说明。作者没有做这一区分。

### 从相关系数直接跳到临床建议，中间缺一次再计划验证

结论段写"it is recommended to reasonably adjust the organ-at-risk external boundaries in the treatment plan to effectively control the doses received by the heart and the LAD, thereby ensuring patient safety."从"位移与剂量变化相关"到"按此外扩可有效控制剂量"，中间缺三步验证：一是把建议的 1.33/4.10/2.42 mm 与 3.13/1.79/5.43 mm 实际写入计划并重算，看心脏与 LAD 剂量是否下降；二是看外扩后 PTV 覆盖与肺受量是否仍达标（文中 OAR 约束只列了患侧肺 V20<30%、V30<20%、脊髓 Dmax<45 Gy、心脏 V30<10%，未提外扩对靶区的影响）；三是评估外扩带来的正常组织代价。三项全无，建议仍停留在假设层面。

### 单中心、单病种、单术式的人群，被写成普遍方案

10 例全部为改良根治术后左乳癌，年龄 28–66 岁、均值 45.9 岁，BMI 从 17.8 到 28.3（Table 1），T 分期自 pT1 至 pT3、N 分期自 N0 至 N3。作者自己在局限里承认"Based on the anatomical characteristics of mastectomy patients, whose thinner chest walls may amplify cardiac exposure"，也承认保乳人群需要"distinct margin adaptation strategies"，但摘要与结论仍以"patients with left-sided breast cancer"这一更大的人群标签收束。更关键的是缺乏 DIBH 质量的分层：深吸气幅度、心脏前移距离、膈肌位置逐例不同，而本文把 10 例合并求一个外扩值，等于假设心脏位移在人群中同分布。Table 1 也没有列出呼吸幅度、心脏基线剂量等真正决定外扩需求的因素。

### 因果语言超出了横断面相关的许可

讨论中反复出现"Cardiac motion-induced displacement introduces clinically significant discrepancies between planned and delivered radiation doses""inter-fraction displacement significantly impacts the received dose""the heart centroid motion influences the dose to both the heart and the LAD"。这些句式把相关读成了因果，且"significantly"在没有任何 P 值的文本里失去了统计学含义。真正被测量的只是同一时点上"位移量"与"剂量差"的同向变动；位移大时剂量差也大，完全可能是因为两者共同受第三个因素（例如心脏整体前后位置、体型、呼吸幅度）驱动。要主张因果，需要固定其他几何因素后的偏相关，或以位移为自变量、剂量差为因变量的回归并报告系数与区间，本文都没有。

### 用替代终点替代硬终点，再以硬终点的语言收束

全文的结局变量是 DVH 参数：V5、V15、V20、V30、D mean、D max。这些是剂量学替代指标，本身不等于心脏事件。讨论却引入硬终点证据为自己加码："Every 1 Gy increase in the average exposure dose is correlated with a 7.4% rise in the probability of coronary artery disease"，随后写"These findings provide clinical value by quantifying the relationship between the cardiac displacement magnitude and the dosimetric discrepancies and mitigating the long-term risks of radiation-induced coronary injury"。这句把"量化了位移与剂量差的关系"直接接到"降低远期冠脉损伤风险"，中间缺两座桥：一是剂量差本身有多大（全文未报绝对值），二是剂量差到事件风险的能量化换算（本文无随访、无事件）。作者在局限里承认"reliance on planned system doses without long-term cardiac damage assessment"，可说清楚了却没在结论里兑现，读者读到的仍是"改善心脏保护"的承诺。

### 无法核实（需补充材料）

是否设有非 DIBH 或自由呼吸的对照以界定 DIBH 本身的贡献；勾画与配准误差对位移量的贡献（重复勾画一致性）；相关系数在按患者聚合后的方向与量级；外扩建议写入计划后的剂量学验证；分次内 4D 影像证据；呼吸幅度与心脏前移距离的逐例分布；LAD 与心脏绝对剂量基线——这些决定"归因"与"建议"能否成立的信息，正文均未提供，本批判无法核实。

DeepSeek
