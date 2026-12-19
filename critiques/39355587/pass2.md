# 左房 BOX 消融治疗持续性心房颤动的安全性与有效性：一项 Meta 分析（*Reviews in Cardiovascular Medicine*，2024）
证据基础：全文（*Reviews in Cardiovascular Medicine*，2024；DOI: 10.31083/j.rcm2509316，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 主要终点是阴性的，结论却建在亚组上

`3.4.1` 的第一句是「The combined approach of CPVI and left atrial BOX ablation did not result in a statistically significant reduction in the overall recurrence rate of atrial arrhythmias, with an RR of 0.86 and a 95% CI ranging from 0.73 to 1.02」。这是预设的主要终点，结果是阴性。而摘要的 Conclusions 与 `6. Conclusions` 都把重心放在亚组上：摘要写「In patients with smaller left atrial diameters, augmenting CPVI with left atrial BOX ablation significantly lowers the recurrence rates」，结论段写「Nevertheless, for patients with a smaller left atrial diameter, this combined approach significantly enhanced the success of catheter ablation」。

问题不在于亚组分析本身，而在于当主要终点阴性时，亚组的地位应当降到假设生成。按循证医学的通行处理，一次未预先设定切点的亚组分析，其阳性结果不足以改变临床推荐；它最多提示「下一项 RCT 应当在左房较小的患者中验证」。本文的两段结论都没有这层限定，读者拿到的印象是「BOX 对左房小的患者有效」，而支撑它的是一次事后分层。

摘要的写法还制造了一个缺口：Results 里给出了主要终点的 RR 与置信区间，Conclusions 里只提亚组，没有复述「总体无效」。只读摘要结论的人不会知道主要终点是阴性的。

### 安全性结论建立在一个无法排除风险翻倍的区间上

`3.4.3` 报告五项研究的操作相关不良事件 RR 为 1.04（0.56–1.94），I² = 0%。从表 2 的逐项计数看，BOX 组为 6、2、1、3、6 例，合计 18 例；CPVI 组为 7、2、3、3、4 例，合计 19 例，两组的分母分别约 408 与 439 人，发生率都在 4.3% 上下。这个数字本身没有算术问题，但置信区间的上限 1.94 意味着数据无法排除「加做 BOX 使不良事件风险接近翻倍」这一可能。

更关键的是这个复合终点的构成。全文没有任何一处列出不良事件的类型：没有房食管瘘、肺静脉狭窄、心包填塞、卒中、膈神经麻痹、血管并发症的分别计数，也没有严重程度分级。`4. Discussion` 只写了一句「None of the six RCT studies included in this article had an atrial esophageal fistula」。对一个以「在后壁加做线性消融」为干预的研究，房食管瘘恰恰是最需要被单独监视的并发症，而它在 RCT 里的发生率极低（远低于千分之一），六项 RCT 合计不足千例的样本在数学上不可能捕捉到它。用「零例」来支持安全性，是用样本量不足当作证据。

于是「without elevating surgical risk levels」（摘要）与「did not elevate the risk of procedure-related complications, thereby affirming the safety and efficacy of left atrial BOX ablation」（讨论首段）这两句话所依据的，是一个 37 例事件的复合终点、一个上限接近 2 的置信区间，以及一个对罕见灾难性并发症完全无力的样本量。affirming 这个动词在这里没有对应的证据强度。

### 两个方向的临床建议都没有数据支撑

`4. Discussion` 写「based on our analysis, we can hypothesize that CPVI combined with BOX ablation may be effective in patients with paroxysmal atrial fibrillation. Thus, early detection and intervention could potentially reduce postoperative AF recurrence. Hence, patients with AF are advised to undergo early radiofrequency ablation to prevent left atrial enlargement and ensure a better prognosis and lower recurrence.」

这里有三层外推，一层比一层远。第一层，阵发性房颤：本文的纳入标准是持续性房颤（`2.1`「Eligible participants were those with persistent atrial fibrillation」），六项研究里没有一项针对阵发性房颤，因此「对阵发性房颤可能有效」不是从本数据分析出来的，而是作者的推测。第二层，「早期发现与干预可减少复发」：本文没有比较早期消融与延迟消融，也没有按病程分层（表 1 中病程一栏多为 NA，只有 Yamaji 与 Pak 标了 24 个月，Lee 标了 44.0 与 33.1）。第三层，「建议房颤患者尽早接受射频消融」：这是一条面向所有房颤患者的临床建议，而本研究的受试者是持续性房颤、首次消融、接受环肺静脉隔离的患者，从这群人到「所有房颤患者」之间隔着人群、病程与术式三重差异。

把这三层连起来读，讨论的最后给了读者一个远比数据所能支撑的推荐。这类外推在这类论文里常见，但在一个主要终点阴性的 Meta 分析里尤其需要克制。

### 剔除离群研究后再合并，等于在结果层面做了一次选择

消融时间与手术时间都做了「先合并、发现异质性高、剔除一项、再合并」的两步处理。消融时间：全体 MD 14.86（7.85–21.87，I² = 86%），剔除 Kistler 后 19.77（15.84–23.70，I² = 0%）。手术时间：全体 MD 20.68（8.12–33.24，I² = 65%），剔除 Aryana 后 15.64（6.99–24.29，I² = 0%）。

两次剔除的理由都是「该项研究与其他研究不同」：Kistler 用高功率短时程与消融指数引导，Aryana 用冷冻球囊加射频。这两个理由在临床上是合理的，在方法学上却意味着合并的对象被重新定义了——剔除之后估计的不再是「BOX 加做后的平均延时」，而是「在使用常规功率、纯射频导管的研究中，BOX 加做后的平均延时」。作者在正文中没有把这一限定写进结论，摘要直接用 19.77 与 15.64 作为「BOX 使手术时间延长」的证据，读者不会知道这两个数字已经把两项最不一样的研究排除在外。

还有一处方向上的小问题：消融时间剔除 Kistler 后从 14.86 变成 19.77，手术时间剔除 Aryana 后从 20.68 变成 15.64，一个变大一个变小，而两项研究都是「与其他研究不同」的。这说明「异质性来源」的判定并不统一，作者也没有说明为什么一个用「技术不同」、一个用「技术不同」却导致相反方向的修正。

### 异质性的其他来源没有被追问，而它们恰好是临床最关心的

AF 复发的合并 RR 为 0.77（0.52–1.14，I² = 64%），作者写「a sensitivity analysis was conducted, yet no sources of heterogeneity were identified」。在六项研究、五个数据点的规模下，「找不到来源」更可能反映的是分析手段不足，而不是真的没有来源。本文没有做任何 Meta 回归（例如以左房内径、病程、男性比例、发表年份为协变量），也没有按消融指数、导管类型、是否实现后壁双向阻滞做分层。而 `5. Limitations` 自己列出的几条恰恰都是潜在的效应修饰因子：附加线性消融的种类（二尖瓣峡部线、三尖瓣峡部线、前壁线）、导管代次、是否追求后壁双向阻滞、随访时长。

其中「是否实现后壁双向阻滞」是最要紧的一条：BOX 消融的疗效几乎完全取决于后壁是否被真正隔离，而六项研究中没有任何一项报告术后验证结果。作者在局限段写「avoiding a bidirectional block on the posterior wall line due to concerns over the risk of atrial–esophageal fistula may have influenced outcomes」，这实际上是承认了一个关键的效应修饰因子未被测量。在一个干预的「剂量」（是否真正隔离）都未知的情况下合并效应量，得到的是一个混合了「有效隔离」与「未隔离」的平均值。

### 检索与选择偏倚的处理不足以支撑「发表偏倚低」

`3.2` 的末尾写「The risk of publication bias was deemed to be low.」这句话没有任何依据。六项研究远低于绘制漏斗图所需的十项下限，Egger 检验在五项数据点下也没有检验效能；文中既没有漏斗图，也没有任何定量或定性的发表偏倚评估。把「低」写成结论，会让读者误以为这一偏倚已被排除。

检索层面还有三处。第一，检索库包括 CNKI，但纳入的六项研究全部是英文发表（Kim、Lee、Yamaji、Pak、Aryana、Kistler），正文没有说明中文数据库检出了多少条、为何全部排除，这本身就是一个可能的选择偏倚来源。第二，没有检索临床试验注册平台（ClinicalTrials.gov、WHO ICTRP）与会议摘要，未发表研究因此被系统性遗漏。第三，`2.2` 写检索截止到 2023 年 1 月，而纳入研究中有一项标注为 2023 年，二者的时间关系没有交代——若为在线优先发表，应注明上线日期；若为印刷年份，则检索截止日期与纳入年份之间存在矛盾。

### 这篇证据实际能支撑的三句话

收拢之后，本文能支撑的是：第一，在六项 RCT（967 例）中，环肺静脉隔离加做左房 BOX 消融与单纯环肺静脉隔离相比，一年内任何房性心律失常复发的合并 RR 为 0.86（95% CI 0.73–1.02），差异未达统计学显著；第二，以研究层面的平均左房内径分组后，均值不超过 44 mm 的三项研究合并 RR 为 0.67（0.49–0.92），均值大于 44 mm 的三项研究中 AF 复发的 RR 为 1.15（0.87–1.51），但两组之间没有做交互检验，且该切点是事后确定的；第三，加做 BOX 使消融时间与手术时间延长，操作相关不良事件的合并 RR 为 1.04（0.56–1.94），事件总数仅 37 例。不能支撑的是：BOX 对「左房内径 ≤44 mm 的患者」有效、BOX 已证明安全、BOX 对阵发性房颤可能有效、房颤患者应尽早接受消融。

### 无法核实（需补充材料）

患者层面的左房内径分布与亚组交互检验；44 mm 阈值的事前设定；复发定义、空白期与监测方式；抗心律失常药物与重复消融的处理；后壁是否实现双向阻滞；不良事件的类型与严重程度分级；六项研究的随机化与分配隐藏细节；Yamaji 研究 24:54 分配的原因；中文数据库的检出与排除数量；是否检索注册平台；发表偏倚的评估方法；剔除离群研究是否预先规定。以上决定合并效应量能否被解释，正文均未提供。

DeepSeek
