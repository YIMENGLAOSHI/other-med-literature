# 右心室流出道形态学表型与心血管结局及早死相关（*Scientific reports*，2024）
证据基础：全文（*Scientific reports*，2024；DOI: 10.1038/s41598-024-77023-3，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 一句"无选择偏倚"处理掉了全篇最要害的问题

方法写"The criteria of patients referred for autopsy was unknown or disputed cause of death, with no selection bias"。这句话没有给出任何依据。法医尸检的送检路径本身高度选择：死因不明、死因有争议、涉诉或涉保的案件才会进入解剖室；因明确疾病在医院死亡者不会来，因明确外伤死亡且无争议者也可能不来。于是这个 2370 例的样本既不是一般人群，也不是"全部猝死"，而是一个以中青年男性（74.2%）、平均死亡年龄 46.4 岁为主的争议死亡集合。用这样一批人估计 pSBV 与"心血管病风险"的关系，方向可以是对的，幅度一定不可外推。作者用一句断言代替了对送检路径的描述，使读者无法自行判断偏倚方向。

### "早死"的结局落在死者之内，竞争风险无法处理

tS ≥ 3.0 mm 与"premature death"的关联，是在"disease-dominant death group (n = 1,746)"与 SCD 组（n = 946）内部比较死亡年龄得出的：前者 45.4±14.1 岁对 48.6±14.3 岁，回归给出"4.6y younger"。问题在于，这个样本里的每一个人都已经死了，比较的是"死得早"而不是"发病早"。一个室间隔更厚的人死亡更早，可能因为他更早发病，也可能因为同样的病在他身上进展更快，还可能因为他恰好合并了别的致死因素；在没有生存时间起点（发病日期）与竞争风险（死于其他原因）的情况下，死亡年龄的差异无法被解释为"风险"。作者的措辞"premature death regardless of diseases"把这三条路径合并成了一条。

### 调整心重等于调整了中介

所有多变量模型都把 heart weight 作为协变量。心重是心血管病的结果：高血压、瓣膜病、心肌病都会使心重增加，而 RVOT 周长本身也与心脏整体大小同步变化。把一个位于"暴露→结局"路径中段（甚至下游）的变量放进模型，得到的是被阻断间接路径后的直接效应，其数值不再对应"pSBV 增大带来的总风险"。Table 2 里单变量 1.890 到多变量 1.217 的塌缩，很可能大部分来自这一步调整而非混杂控制。作者把 1.217 解释为"independent risk factor"，但这里的"独立"只意味着"与心重无关的那部分关联"，与临床意义上的独立危险因素不是一回事。

### 横断面尸检无法区分因与果

pSBV 与 CVD 是在同一颗心脏上同时测量的。冠状动脉粥样硬化导致的心肌重构、心室扩大、肺动脉高压（虽已排除）都会改变 RVOT 周长；反过来，先天偏大的 RVOT 是否导致 CVD，需要纵向证据。本文的时序信息只有"死亡年龄"，没有任何一个人在生前被测量过 RVOT。因此"Larger pSBV implies RVOT enlargement, which could lead to impaired systolic function, right ventricular hemodynamic changes, and progression to CVDs and death"这条机制链完全是推测，而且方向可能相反：CVD 使 RVOT 变大。作者在讨论里也写了"may be evidence of CVDs affecting myocardial structure of RVOT"（指纤维化），说明他清楚反向路径存在，却没有在 pSBV 的解释里保留同样的谨慎。

### 用一套系数去诊断另一个结局

"Then we explored the value of the established nomogram in diagnosing CAS based on the same coefficients, the AUCs of nomogram for CAS were 0.727 (95%CI, 0.699–0.755), 0.768 (0.727–0.809) and 0.733 (0.695–0.771)"。这个模型是为 CVD 训练的，系数来自 CVD 结局，却直接拿来算 CAS 的 AUC，并在校准不良时写"The calibration was acceptable after adjusting the intercept of LR model in the training set"。换一个结局、重新校准截距、再报告区分度，这不是外部验证，而是把同一个模型换了个标签。CAS 是 CVD 的子集（1088/1446），两者高度重叠，0.733 的 AUC 也很可能只是"CVD 模型在识别 CVD 子集"的同义反复。

### AUC 0.73 与"筛查工具"之间的距离

作者在讨论里写"the elected LR model together with nomogram still has a considerable potential in the field of CVD screening owing to the noninvasiveness and easiness to measure"。判定阈值 0.568 下的准确率是 0.681、0.715、0.711，校准斜率在验证集与测试集分别是 1.23 与 1.24——斜率大于 1 意味着预测概率分布过窄（对高风险者低估、对低风险者高估），而文中称"satisfactory calibration capacity"。以一个在尸检系列中训练、以死亡者为样本、AUC 约 0.73、校准斜率 1.24 的模型去谈人群筛查，跨度太大。作者在下一句补了"large-scale real-world translational studies are warranted"，但这句限定与前面的"considerable potential"在同一段里相互抵消。

### 从尸检到活体的替代测量没有验证

pSBV 的临床替代是超声测 RVOT 直径（"by cardiac ultrasound end-diastolic RVOT diameter was measured at the plane below pulmonary valves from parasternal short axis section"），tS 则被明确承认为无法在活体测量（"we’ve not yet found a suitable imaging modality to detect tS in a living person because the size is so small"）。这意味着本文两个核心暴露里，一个只有理论上的替代，另一个根本没有替代。作者在局限性中也承认"the measurement cutoffs used in this study have not been validated in living persons"——承认是好的，但摘要与结论仍然写"these findings could be of great clinical significance in helping to risk stratify patients"，而 risk stratification 的前提恰恰是活体可测且切点可用。

### 与既有文献的关系：一致之处被放大，不一致之处被略过

讨论把 pSBV 的结果与 ARVC 的 RVOT 扩张标准、Brugada 与 ARVC 患者的 RVOT 容积增大联系起来，读起来像是"我们的尸检数据支持了影像学发现"。但这些研究的人群是确诊或疑诊 ARVC/Brs 的患者，本文的 2370 例里 ARVC 只是"cardiomyopathies"下的一个子类（CM 合计 219 例）。把一个人群构成完全不同的尸检系列与专科队列的影像学结论并置为"consistent with"，需要至少一句关于人群可比性的说明，文中没有。相反，本文与既有文献不一致的地方——例如 pSPV 与 SCD 无关、pMV 仅在一期研究中与 SCD 相关而在二期消失（"no significant association was found between other characteristics, e.g., perimeter of supra-valve (pSPV) ... and SCD risk"）——被放在补充材料里，讨论没有处理。

### 作者自陈的局限

局限性段落写得相当完整，共五条：单中心、男性为主、临床记录不全（无法排除糖尿病与高脂血症）、只分析了 CAS 与 CM、切点未在活体验证且 tS 无影像替代、形态指标有限。未自陈的有三条：所谓"验证"队列包含发现队列；调整心重属于调整中介；以死亡年龄作结局无法处理竞争风险。

### 无法核实（需补充材料）

送检路径与拒检比例；pSBV 测量的观察者一致性；CAS 与 CM 病例中急性与陈旧病变的构成；活体超声与尸检测量的一致性数据（Supplemental Fig. 3 只有方法示意）；模型系数与截距。以上决定本文的效应量能否被采信，正文均未提供，本批判无法核实。

DeepSeek
