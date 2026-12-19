# 基线远处转移对埃克替尼一线治疗的 EGFR 突变Ⅳ期非小细胞肺癌患者的预后价值（*Cancer Management and Research*，2021）
证据基础：全文（*Cancer Management and Research*，2021；DOI: 10.2147/CMAR.S298579，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### "远处转移与 PFS 无关"这句总结与自己的表相反

`The Predictive Value of Baseline Distant Metastasis on PFS` 一节末尾写"Collectively, distant metastases were not associated with PFS"，摘要也写"The presence of distant metastases was not associated with progression-free survival"。但 Table 2 里胸外淋巴结转移的单因素 HR 为 1.388（1.014–1.899），p=0.040——胸外淋巴结转移正是远处转移的一种，而且它在单因素层面显著。作者的处理是让它在多因素中降到 p=0.084，然后以"多因素不显著"覆盖"单因素显著"这一事实。更合理的写法是："在未校正分析中胸外淋巴结转移与更短 PFS 相关，校正后不再显著"，而不是一句"远处转移与 PFS 无关"。

同一节还写"Moreover, 19 patients (8.8%) had liver metastasis"，Table 2 中肝转移的 PFS 单因素 HR 1.476（0.920–2.370），p=0.107。把肝、脑、肺三个部位在 PFS 上都不显著，与"远处转移不影响 PFS"是两个不同的命题；后者需要把 13 个部位合成一个"有无远处转移"的变量再检验，本文没有做这一步。

### 肝转移只有 19 例，却是全文最强的结论

肝转移占 8.8%（19/216），OS 单因素 HR 1.867（1.077–3.238），多因素 HR 2.265（1.239–4.139）。以 19 例暴露、按 OS 事件率 61.1% 估算约 12 例事件计，这个 HR 的置信区间跨了 3.3 倍。作者在讨论中把它与既往研究并列，写"which was in an agreement with prior studies"，但既往研究的肝转移比例、EGFR 突变谱与治疗线数都不同。更关键的是，肝转移患者往往同时有更多转移器官（Table 1 显示"Multi-organ 76 (50.7%)"在 responders 与"44 (66.7%)"在 non-responders），而"转移器官数"作为变量在 OS 模型中 HR 1.323（0.933–1.875）、p=0.116，并不显著。也就是说，肝转移的效应可能部分是"多器官受累"的代理，而后者单独并不显著——这层关系文中没有拆解。

### 对侧肺转移被判为"有利"，生物学解释缺位

肺转移的 OS 多因素 HR 0.669（0.460–0.971），p=0.034，摘要写"the presence of lung metastasis predicted favorable OS"。讨论给的解释是"Compared to liver and brain metastasis, patients with lung metastasis had a significantly longer OS"，即相对比较，而不是肺转移本身有保护作用。真正需要讨论的是分期口径：按第七版 AJCC，对侧肺结节属于 M1a，而肝、脑、骨属于 M1b；把 M1a 与 M1b 合并成"Ⅳ期"再比较，等于用不同预后层级的病人互相当对照。肺转移组里 M1a 比例高，OS 更好是分层的结果，不是"肺转移有利"。这一点在 `Patients` 一节的分期说明里完全没有处理。

### 六年入组窗口内进展后治疗在变，OS 无法归因于一线用药

队列纳入时间为 2011 年 7 月至 2017 年 10 月。这六年里，中国 EGFR 突变肺癌的进展后治疗格局发生了实质变化（T790M 检测与三代 TKI 的可及性）。作者在局限中写"the status of EGFR T790M mutation at progression on first-line icotinib and the type of subsequent treatment... were unknown"，并在多因素分析中把它们排除。这意味着 OS 的组间差异可能来自进展后治疗的差异，而不是基线转移部位本身的生物学。PFS 不受此影响（它在一线治疗失败时即终止），这恰好解释了为什么肝、脑、肺在 PFS 上都不显著、在 OS 上却显著——作者没有意识到这个不对称本身就是一条线索。

### 单中心、单药、单一支付体系下的外推边界

216 例全部来自"the fourth hospital of Hebei Medical University"，全部为一线埃克替尼 125 mg 每日三次，全部为Ⅳ期、ECOG 0–2、有可测量病灶。这个队列排除了 ECOG 3–4、脑转移需紧急放疗、以及无法耐受口服靶向的患者，而这些恰是真实世界Ⅳ期人群的主体。摘要的结论"might serve as an important reference for clinicians for disease management"没有给出任何限定：它没有说明"在 ECOG 0–2、接受一线埃克替尼、且未校正进展后治疗的条件下"。

### 没有同期分母，216 例是全部还是筛选后的结果无法判断

文章只说"Our retrospective, observational study included 216 metastatic NSCLC patients treated with oral icotinib"，没有给出 2011 年 7 月至 2017 年 10 月期间该院接受一线埃克替尼的 EGFR 突变Ⅳ期患者总数，也没有给出被五条纳入标准与四条排除标准逐级剔除的人数。若同期实际治疗了 400 例，216 例就代表一次实质筛选；若接近全部，则代表性较好。这个分母决定了"单中心 216 例"这一标签的含义，而全文没有一处提供。

与之相连的是六条纳入标准里"having at least 1 measurable lesion according to RECIST version 1.1"这一条：它排除了仅有骨转移、仅有胸膜病变或仅有脑膜转移的患者，而这些恰是"远处转移部位与预后"这一主题最需要纳入的人群。骨转移 97 例、胸膜转移 71 例、脑膜转移 4 例，说明部分这类患者仍在队列中——大概是因为他们同时有可测量病灶。这使"某部位转移"这一暴露在有无可测量病灶的患者之间分布不均。

### 无法核实（需补充材料）

肝转移 19 例中实际的 OS 事件数；肝转移与转移器官数的共线性检验；对侧肺转移患者中 M1a 与 M1b 的构成；六年内各年度的入组例数与进展后治疗可及性；T790M 检测率；后续治疗线数与药物；ECOG 3–4 与脑转移需紧急干预者的排除人数；各转移部位组合的完整生存表——正文均未提供，本批判无法核实。

DeepSeek
