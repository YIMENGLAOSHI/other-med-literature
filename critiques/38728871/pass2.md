# HMGB2 通过碱基切除修复途径促进胶质瘤放疗抵抗并与不良预后相关（*Translational Oncology*，2024）
证据基础：全文（*Translational Oncology*，2024；DOI: 10.1016/j.tranon.2024.101977，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 标题里的"targeting base excision repair"没有任何功能性 BER 测定

全文关于 BER 的证据由三块组成：GSEA 显示 HMGB2 高表达组在 BER、NER、MMR、HR 四条通路同时富集（Fig. 6A 与 Supplement Fig. A.1A）；STRING/Cytoscape 的共表达网络把 APEX1 与 HMGB1 排在 HMGB2 旁边；在 HMGB2 过表达细胞中加 5 µM olaparib 后"the expression of HMGB2 decreased greatly"（Fig. 6 L-M）。这三块都不是 BER 功能的测量：没有彗星实验、没有 AP 位点定量、没有 PARP 活性或 BER 报告体系，也没有在照射后比较 BER 修复动力学。尤其第三块是反向推断——抑制 PARP 后 HMGB2 蛋白下降，只能说明 HMGB2 的丰度受 PARP 活性影响，不能说明 HMGB2 参与 BER。而 GSEA 同时富集四条 DDR 通路，恰恰说明这个信号不具通路特异性；作者自己在讨论中承认"HMGB2 may potentially play a role, possibly through HMGB1, in the BER pathway"，标题却已写成确定性的"by targeting base excision repair"。

### 抗辐射的机制归因缺正交验证

功能证据是：U251（HMGB2 高）敲低后集落减少、γ-H2AX 灶在 0.5 至 24 h 各时点均增多，U87（HMGB2 低）过表达后相反（Fig. 8）。这是标准的双向操作，方向一致，值得肯定。但缺三样：一是没有回补（rescue）实验，即敲低后重新表达 HMGB2 是否恢复抗辐射表型；二是只用了一条 siRNA 序列（CUGAACAUCGCCCAAAGAUTT），无法排除脱靶；三是两株细胞系的 p53 状态不同（讨论中明确"U251 and U87 cell lines is mutant and wild-type"），而 p53 本身调控 HMGB2 转录，因此"U251 敲低有效、U87 过表达有效"这一对结果同时混杂了细胞系背景差异。作者把这种差异反过来当作"reflects the role of P53 in inhibiting HMGB2"的证据，等于用混杂解释混杂。

### 临床预后证据只到"相关"，且校正变量不可见

52 例本院病例的生存分析给出 p=0.013（Fig. 3C），ROC 的 1 年 AUC 为 0.656、3 年为 0.773（Fig. 3F）。作者在 `## Results` 写"All the training, internal validation, and external validation datasets indicated that HMGB2 expression was an independent prognostic factor"，但 Multivariate Cox 的协变量从未列出。Table 1 显示这 52 例中放疗 46 例、化疗 46 例，IDH 状态 20 例 NA、MGMT 35 例 NA、1p19q 25 例 NA；年龄、WHO 分级、切除程度、IDH、MGMT 这些公认的预后因素在如此小的样本与如此多的缺失下，不可能同时进入模型。所谓"independent"因此只能理解为"在该模型给定的协变量下仍显著"，而模型给了什么，读者看不到。1 年 AUC 0.656 也直接反驳了摘要式的"predictive marker"表述：0.656 属于弱判别，接近随机。

### 影像学关联的证据等级低于其被赋予的用途

厚度与 ADC 两项关联分别建立在 52 例（且该行缺 5 例）与 11 例之上，P 值为 0.042 与 0.044，正好压在阈值边缘。影像学一共评了 11 个 VASARI 定性特征（`## Relationship between HMGB2 expression and pre-treatment MRI imaging parameters` 逐一列出），外加三个 ADC 指标，合计十余次比较，未做任何多重校正；按 Bonferroni 计，单次检验的门槛应约为 0.005，两个 0.04 级的结果都无法通过。作者却由此推进到临床用途："when the MR imaging metrics of tumor progression are not clear, the expression level of HMGB2 can be used as a reference to distinguish between disease recurrence and pseudo-progression"。这一句要求的是鉴别诊断效能（需要以病理或随访金标准计算敏感度、特异度），本文既无假性进展病例，也无诊断准确性分析，属用途越界。

### 由回顾性生物标志物直接推出治疗改动建议

讨论末段写"This suggests that in order to reduce the risk of progression in gliomas, we could appropriately expand the radiotherapy target area, increase the radiation dose and temozolomide administration time for patients with high HMGB2 expression."这一建议需要至少三项本文没有的证据：高 HMGB2 患者扩大照射野或提高剂量后生存是否改善（本文无干预、无随机、无剂量-效应）；扩大靶区带来的放射性坏死与认知损害代价；以及 TMZ 延长时间与 MGMT 状态的关系（本文 MGMT 有 35/52 缺失，无法分层）。现有数据只能支持"高 HMGB2 与更短 OS/PFS 相关，值得作为分层因素前瞻验证"，不能支持任何具体治疗强度的调整。

### 样本来源与随访的选择偏倚未被处理

52 例来自 2016 年 1 月至 2021 年 3 月在本院行手术及综合治疗的胶质瘤患者，未说明是否连续纳入、是否排除复发或活检病例、随访间隔与失访处理。`## Results` 用 PFS 论证"higher risk of relapse"，但 PFS 的定义（从手术还是从放疗起算、以影像学进展还是死亡为事件）在全文未见。以 IHC 半定量评分（强度×阳性百分比）分组，两位病理医师分别评分但未报告一致性 κ 值，而分组界值又未给出，于是"高/低表达"这一自变量本身的可重复性无法评估。对一篇以预后分层为卖点的研究，自变量与结局两端的定义都含糊，其效应量无法外推到其他中心。

### 无法核实（需补充材料）

是否存在回补实验与第二条 siRNA；两株细胞系的 HMGB2 基础表达与 p53 状态是否被作为协变量处理；Multivariate Cox 的完整协变量与事件数；PFS 的事件定义与随访方案；两位病理医师评分的一致性；11 个影像特征比较的多重校正；假性进展病例是否存在；治疗强度建议所依据的任何干预数据——正文均未提供，本批判无法核实。

DeepSeek
