# 多病共存模式与躯体衰弱、认知损害发生顺序的关联：前瞻性队列研究（*Age and Ageing*，2025）
证据基础：全文（*Age and Ageing*，2025；DOI: 10.1093/ageing/afaf101）

## 第一遍：研究方法与统计

### 没有权重，"全国代表性"只剩框架

Table 1 的脚注写得明白："Because analytic weights were unavailable for the combined samples in our study, our statistical analyses proceeded without incorporating sample weights." 也就是说，把 2011 年（8,245 人）与 2015 年（4,182 人）两个队列合并之后，NHATS 的复杂抽样权重无法使用，全部分析按简单随机样本处理。SHR 作为内部比较尚可接受，但文中给出的 13.7%、13.0%、2.8% 这些发生率，以及"nationally representative"的自我定位，就不再成立：合并队列的抽样设计、应答率（70.9% 与 76.8%）与人口构成都与单一轮次不同。权重不可得是合并造成的，属自设的设计代价，应在方法里明确写出"本研究的估计不外推到全国"。

### LCA 只在多病共存者里做，参照组却在外面

LCA 的样本是 5,545 名基线多病共存者，四个类别分别 2,510、1,013、1,131、891 人；随后以 1,977 名非多病共存者为参照（Ref）做竞争风险模型。这在操作上可行，但参照组是"0 或 1 种慢病"的混合人群，基线风险远低于任何多病类别，于是所有 SHR 都相对一个异质的低风险组计算。更有信息量的比较是"类别之间"（如精神/多系统 vs 心血管代谢），文中只零散给出，没有系统性呈现，也没有对类别间差异做检验。

### 用最大后验概率硬分类，误差没有传下去

Methods 写 "participants were assigned to a certain class in which they had the highest estimated posterior probability membership"。这是 modal assignment：每个人被硬分到一类，分类的不确定性（后验概率可能只有 0.5–0.6）被丢弃，后续 Fine-Gray 模型把类别当作已知的固定暴露。正确做法是三步法（如 BCH 或 ML 修正），把分类误差纳入方差估计；至少也应报告平均后验概率与 entropy。本文两者都没有，因此 SHR 的置信区间很可能偏窄。

### "同一年内发生"被当成"同时发生"

结局定义是 frailty-first、CI-first 与 frailty-CI co-occurrence；co-occurrence 的操作定义是两者在同一随访年内被检出（208 人，2.8%）。NHATS 是年度访谈，两次访谈间隔一年，因此"同一年"只是区间删失下的一个并列，不等于同时发病。一个人在两次访谈之间先衰弱后认知下降，与真正同时发生，会被归入同一类。把 2.8% 这个由访谈频率决定的数字当作"共现"的流行病学估计，需要至少一句关于时间分辨率的说明。

### 三个结局互为竞争，SHR 不是风险比

Table 2 的脚注写得很清楚：frailty-first 的竞争事件是 CI-first、co-occurrence 与死亡；CI-first 的竞争事件是 frailty-first、co-occurrence 与死亡；co-occurrence 的竞争事件是另两者与死亡。Fine-Gray 模型的估计量是子分布风险（subdistribution hazard），对应的是累积发生函数，而不是原因别风险；把它读成"发生某结局的风险是参照组的 3.74 倍"在方向上是可接受的近似，但不能作因果解释，也不能与 Cox 模型的 HR 直接比较。文中通篇用 "risk" 一词，没有区分 SHR 与 HR。

### 失访 28.3% 当作删失

随访结束时 2,130 人（28.3%）在出现任何结局前退出，349 人（4.6%）死亡。Methods 写 "Loss of follow-up was treated as censoring"。竞争风险框架下，删失假定与竞争事件独立；但失访者更可能是衰弱或认知下降的人（作者自己在局限性中说"resulting in a younger and relatively healthier sample"），这一假定很可能不成立。敏感性分析"排除失访者"（Table S8）并不能修正信息性删失，反而把最可能有结局的人删掉，属于另一种选择偏倚。更合适的是逆概率加权（IPW）或对失访原因建模。

### 阈值来自样本自身的 20 百分位

衰弱表型的握力与步速用"≤20th percentile of the population distribution stratified by gender and BMI groups"与"by gender and height"定义。若这两个百分位是在本研究样本内计算的，则阈值随样本而变，与 Fried 原版的绝对值切点（如握力按性别 BMI 分层的最低 20%）不可直接比较；若用的是 NHATS 全体，文中没有说明。这一细节决定了本文的衰弱患病率能否与其他队列对照。

### 两个入组年份合并，时间零点不同

2011 队列随访约 4 年（至 2015），2015 队列随访 4 年（至 2019）。合并后"基线"对应的日历年份不同，而 2011–2019 年间美国老年医疗（包括衰弱与认知筛查的普及）发生了变化。文中既没有按队列分层，也没有把日历年份作为协变量，时间零点的异质性因此未被处理。

### 无法核实

各 LCA 模型（1–6 类）的 BIC、aBIC、cAIC 与 LMRA 具体数值（只在 Fig. S1 呈现）；entropy 与平均后验概率；PHQ-2、GAD-2 的阳性切点；握力与步速百分位的计算样本；死亡与失访的具体处理（是否有 IPW）；类别间比较的检验；Table S1–S9 的完整内容。以上均无法从本文本核实。

DeepSeek
