# 基线远处转移对埃克替尼一线治疗的 EGFR 突变Ⅳ期非小细胞肺癌患者的预后价值（*Cancer Management and Research*，2021）
证据基础：全文（*Cancer Management and Research*，2021；DOI: 10.2147/CMAR.S298579，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 两个生存终点用了两个不同的时间零点

`Statistical Analysis` 一节写"PFS was defined as the interval between the initiation of the icotinib treatment and the time of PD, intolerable toxicity or death"，紧接着写"OS was defined as the interval from the date of diagnosis to the date of death from any cause"。PFS 从开始服药算起，OS 从确诊算起。两者相差的是"确诊到开始埃克替尼"这段时间，而全文没有报告这段间隔的中位数或分布。对 2011–2017 年单中心回顾性队列，这段间隔可能长达数周至数月，且与转移部位有关（脑转移患者可能先做放疗）。结果是：OS 的组间差异里混入了一段与暴露无关的生存时间，而 PFS 没有。读者无法判断 OS 的 HR 有多少来自治疗后的生存、多少来自治疗前的等待。

### 13 个转移部位各做一次检验，没有任何校正

Table 2 与 Table 3 分别对 PFS 与 OS 逐一列出 13 个转移部位（肝、肾上腺、脑膜、脑实质、心包、胸外淋巴结、对侧肺、胸膜、骨、其他器官，加上转移器官数）的单因素 HR。以 α=0.05 计，13 次检验中期望出现约 0.65 个假阳性；本文报告的显著项是肝（p=0.026）、胸外淋巴结（p=0.005）、肺（p=0.040）与边缘的脑（p=0.053）、骨（p=0.076）。摘要与结论主推的肝（多因素 p=0.008）、脑（p=0.043）、肺（p=0.034）三个 P 值，如果按 13 次检验做 Bonferroni 校正（阈值约 0.0038），没有一个能存活。作者没有声明任何多重比较策略，也没有把这三个 P 值标注为"未校正"。

### 多因素模型的入模规则从未写出

Table 2 与 Table 3 的"Multivariable Analysis"列有大量空白单元格：PFS 表里只有年龄、EGFR 突变类型与胸外淋巴结有第二个 HR，其余全部留空；OS 表里有年龄、ECOG、肝、脑实质、胸外淋巴结、肺、骨七个变量有第二个 HR。什么变量被放进模型、依据是什么（P<0.05？P<0.10？临床先验？），方法节一句未提。从表格反推，OS 模型纳入了单因素 P<0.10 的全部变量（含脑 p=0.053、骨 p=0.076），PFS 模型却只纳入了其中一部分。两套规则不一致，且都未声明。

### 脑转移的"显著"是校正之后才出现的

Table 3 显示脑实质转移的单因素 HR 为 1.453（0.996–2.120），p=0.053；多因素 HR 为 1.493（1.012–2.202），p=0.043。一个在单因素中未达显著、置信区间下限几乎贴住 1 的变量，进入模型后跨过了 0.05。这在统计上可以发生（抑制变量或负混杂），但作者没有解释是哪个协变量的加入改变了估计，也没有报告校正前后的变化。摘要却直接写"Patients with brain metastasis showed a marginally shorter OS... Multivariable Cox regression analysis showed the presence of... brain metastasis (HR: 1.493, 95% CI: 1.012–2.202, p=0.043) were independent predictors"。用"marginally"描述单因素、用"independent predictor"描述多因素，把一个边缘结果包装成了确定结论。

### 四个平台的 EGFR 检测被当成同一个变量

`EGFR Mutation Analysis` 一节写"EGFR mutation analysis was performed on 168 tumor tissue samples by using amplification refractory mutation system (ARMS...), 26 by using next-generation sequencing..., 12 by using direct sequencing and 10 by using denatured high-performance liquid chromatography"。四种方法的灵敏度差异很大（直接测序通常要求突变丰度约 20%，ARMS 可低至 1%），而这 216 例被合并成一个"EGFR 突变阳性"队列，突变类型又被简化为 19del、L858R 与 G719 三组（G719 仅 5 例）。检测方法既未作为协变量，也未做敏感性分析；PFS 分析中"EGFR mutation exon 19 vs others"的 HR 0.707（0.539–0.927），其"others"里混着用四种方法检出的 L858R 与 5 例 G719。

### 影像检查只做了一次基线，随访影像与疗效判定的独立性未交代

`Patients` 一节写"On initial diagnosis, all patients received extensive examinations including chest computed tomography (CT), abdominal ultra‐sonography, whole‐body bone scan and brain magnetic resonance imaging (MRI)"。这段话只覆盖基线：随访间隔、疗效评估的影像种类（是否每次都用同一套）、评估者是否独立于治疗决策，全文没有说明。PFS 定义涵盖"PD, intolerable toxicity or death"，其中 PD 由影像判定，而"intolerable toxicity"由临床判定；两种事件混在一个终点里，且没有分别报告各自的比例。对一项以 PFS 为次要终点的回顾性研究，这层信息缺失意味着 HR 0.707 的分子里混着不同性质的事件。

### 五例 G719 被放进三个生存比较，其中位 PFS 恰等于全队列中位数

`Survival analyses using the Kaplan–Meier method` 一段写"the significantly different PFS in patients harboring G719 point mutations in exon 18, L858R point mutations in exon 21 and 19del (10.3 months vs 9.5 months vs 11.2 months, p=0.03)"。G719 只有 5 例（4 例响应者、1 例非响应者），其"中位 PFS 10.3 个月"实际上由第 3 例患者的进展时间决定；而这个数值恰好与全队列中位 PFS（10.3 个月）相同。三组比较的全局 p=0.03，随后两两比较给出 p=0.23（G719 vs 19del）、p=0.99（G719 vs L858R）、p=0.009（19del vs L858R），三个两两 P 值没有做任何校正，且与全局 P 值的关系不直观。

### 无法核实（需补充材料）

确诊到开始埃克替尼的间隔及其分布；PFS 与 OS 的中位随访时间；多因素模型的完整入模规则与逐步记录；13 个部位检验是否做过任何校正；脑转移在单因素与多因素之间的估计变化由哪个协变量驱动；四种 EGFR 检测方法各自的突变检出率与一致性；G719 五例的单独生存数据；进展后治疗（T790M 检测率、是否使用奥希替尼）；失访人数——正文与可见表格均未提供，本批判无法核实。

DeepSeek
