# 单髁膝关节置换术后新发深静脉血栓的流行病学与预后因素：回顾性研究（*BMC Musculoskeletal Disorders*，2024）
证据基础：全文（*BMC Musculoskeletal Disorders*，2024；DOI: 10.1186/s12891-024-07327-y，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 351 是患者数还是膝数，决定了 9.9% 这个分母

`## Results` 写"a total of 351 patients underwent homogenized perioperative management following UKA"，同段写"222 and 129 patients underwent bilateral and unilateral UKA"。若 222 人做的是双侧、129 人做的是单侧，那么手术膝数为 222×2 加 129 等于 573 膝，而全体只有 351 人。摘要与标题用的是"351 UKAs"，即把单位写成"膝"。这两种计数方式不能混用：DVT 是肢体层面的结局（本文 35 例中 32 例为小腿肌间静脉血栓，2 例胫腓静脉、1 例胫后静脉，都是单侧肢体事件），分母应当是接受手术的肢体数而不是人数。若以 573 膝为分母，发生率约为 6.1%；若以 351 人为分母，一名双侧手术患者只要任一侧发生血栓就被计为一次事件，发生率会被抬高。全文没有一处说明这 35 例事件是"侧"还是"人"，也没有说明双侧患者的两条腿是否分别随访。

### "随访 12.9 个月"与"DVT 在术后第 2–3 天诊断"是两件事

摘要写"After 12.9 ± 11.2 months follow-up, 35 DVTs were confirmed which indicating an incidence of 9.9%"，而 `## Patient` 的纳入标准第（iv）条写"patients routinely underwent VTE assessment and lower extremity venous ultrasonography on the second or third day after surgery"。诊断依据就是术后第 2–3 天的那次超声，全文没有说明此后是否还有计划性的超声复查、出现症状者如何转诊、随访期内新发的血栓如何确认。因此"9.9%"实际上是"术后第 2–3 天常规超声的检出率"，而不是随访期内的累积发生率。用随访时长来修饰这个数字，会让读者以为它是一个长期累积率。另有一处巧合值得核对：随访时长为 12.9 ± 11.2 个月，而平均住院日为 12.9 ± 4.6 天，两个 12.9 同时出现，至少有一个是复制错误。

### 纳入标准第三条写的是排除条件

`## Patient` 的纳入标准共四条：（i）行初次单侧或双侧 UKA；（ii）术前下肢静脉超声无陈旧血栓；（iii）"Patients with coagulation system dysfunction (hereditary coagulation disorders, secondary coagulation disorders, increased anticoagulant substances in the circulating blood, or hyperfibrinolysis)"；（iv）术后第 2–3 天常规行 VTE 评估与下肢静脉超声。第（iii）条在字面上是把"存在凝血系统功能障碍者"作为纳入条件，而紧接着的排除标准却在排除有血管病史、恶性肿瘤、近期其他手术者。从研究逻辑看，第（iii）条几乎肯定是排除标准而被误置于纳入栏。这一处错误影响的不只是文字：凝血功能障碍者的 DVT 风险高出一个量级，若他们真的被纳入，9.9% 的发生率与 D-二聚体切点都会被这部分人主导；若他们被排除，则应写在排除栏，并与"凝血指标（PT、INR）作为预测因子"的分析保持一致。

### 用 ROC 找切点，再把切点放回同一批数据做回归

`## Statistical analysis` 写"Receiver operating characteristic (ROC) analysis was performed to detect the optimum cut-off value for continuous variables"，`## Results` 随后写"According to the P value, disease duration > 8.5 years, operation time > 169 min, intraoperative blood loss > 102 ml, BMI > 26.7 kg/m2 ... were finally analyzed in the univariate analysis and multivariate logistic regression model"。切点是在同一批 351 例上用结局数据扫描出来的最优值，随后这些二分类变量又进入同一批数据的 logistic 回归，得到的 OR 与 P 值都带有选择偏倚，且无法校正。正确做法是预设临床切点（例如 BMI 28、D-二聚体 0.5 mg/L），或保留连续变量并在报告中说明每单位变化的 OR。此外，这一段对入选规则的表述自相矛盾：前一句写"variables with statistical significance when the AUC of ROC analysis was greater than 0.5"，后一句写"According to the P value"。AUC 大于 0.5 是无效应的零假设边界，不是显著性标准；而年龄的 AUC 为 0.437（小于 0.5），却仍以"Age > 51.5 year"的形式进入 Table 2。

### BMI 的切点在三个位置写成两个数

摘要与结果段写"BMI > 26.8 kg/m2 (P = 0.001)"，ROC 表把最优切点列为 26.7，结果段另一处又写"BMI > 26.7 kg/m2"，讨论中的六分组则用 24–27.9、28–31.9、≥32 的中国标准。同一个人群、同一个变量，出现了 26.7 与 26.8 两个切点，以及一套完全不重合的六分组。26.7 与 26.8 之间只差 0.1，恰恰落在"超重"与"正常"的边界附近，任何患者在这两个值之间的归类都会改变。更麻烦的是，讨论中给出的六分组发生率（超重 9/128 即 7.0%、肥胖 15/120 即 12.5%、病态肥胖 9/48 即 18.8%）不是结果段报告的模型结果，而是首次出现在讨论里；按报告规范，这类结果应放在结果部分并给出检验。

### 每变量只有 4.4 个事件，模型没有做任何内部验证

Table 2 显示 DVT 组 35 例、非 DVT 组 316 例。进入多因素模型的候选变量有八个（职业、病程、手术时间、术中出血、BMI、D-二聚体、PT、INR），每个变量对应 4.4 个事件，低于预测模型通行的每变量 10 个事件下限。最终保留三个变量（出血 > 102 ml、BMI > 26.8、D-二聚体 > 0.29），OR 分别为 3.707、4.664、2.882，置信区间上限达到 13.209（BMI），说明估计很不稳定。全文没有做 bootstrap 或交叉验证，没有报告最终模型的 C 统计量，也没有校准曲线；唯一的拟合优度指标是 Hosmer–Lemeshow 检验（第一步 0.206、最后一步 0.177），而 H-L 检验在 35 个事件、三个二分类变量时几乎没有检验力。

### 双侧与单侧手术没有被纳入模型，却在讨论中成为主要论点

`## Data collection` 列出了手术相关变量：手术时间、切口长度、术中出血、止血带时间、氨甲环酸剂量等，其中没有"单侧/双侧"这一项；Table 2 的变量清单里也没有。但 `## Discussion` 写"bilateral surgery would also increase the risk of VTEs by 4-folds. Therefore ... simultaneous bilateral arthroplasty should be replaced by staged steps if possible"。全文 63.3% 为双侧手术，而双侧手术几乎必然伴随更长的手术时间（平均 131 ± 42.9 分钟，对一台 UKA 而言异常长）与更多的出血，因此"手术时间 > 169 分钟"与"出血 > 102 ml"两个危险因素很可能只是"做了双侧"的替代变量。不把双侧作为协变量放进模型，却在下结论时把双侧当作可干预的危险因素，这是本文最实质的混杂问题。

### 血栓预防方案写得含糊，且与结局的时间窗重叠

`## Postoperative protocol for DVT` 写"2500AXa of low-molecular-weight heparin will be given subcutaneously 12 h after UKA, meanwhile 5000AXa or 10000Axa of low-molecular-weight heparin was applied to patients routinely ... since the day after surgery"，出院后"continue take oral rivaroxaban of 10 mg/day"。三类信息缺失：抗凝总疗程（出院后服多久）、LMWH 与利伐沙班是否重叠、以及患者依从性如何确认。而 DVT 的诊断时点正是术后第 2–3 天，恰好落在 LMWH 使用期间，因此本文报告的 9.9% 是"在抗凝过程中仍发生的血栓"，这一点的临床含义与"未抗凝人群的发生率"完全不同。Discussion 用"we have routinely injected LMWH"来解释为何发生率不高，但没有提供任何按抗凝方案分层的比较。

### 无法核实（需补充材料）

351 是患者数还是膝数；双侧患者两腿是否分别判定结局；Fig. 1 的筛选流程各节点人数（正文与图注均未给出）；随访期内是否安排复查超声、症状驱动的就诊如何确认；抗凝总疗程与依从性；止血带时间、氨甲环酸剂量、切口长度等已采集变量的具体数值；术中出血量的测量方法（吸引瓶计量还是纱布估算）；手术是否由同一组医师完成；35 例 DVT 中是否有症状、是否接受治疗、是否有近端血栓或肺栓塞。以上均未提供，本批判无法核实。

DeepSeek
