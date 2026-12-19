# 左房 BOX 消融治疗持续性心房颤动的安全性与有效性：一项 Meta 分析（*Reviews in Cardiovascular Medicine*，2024）
证据基础：全文（*Reviews in Cardiovascular Medicine*，2024；DOI: 10.31083/j.rcm2509316，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 亚组的分组单位是「研究」而不是「患者」，却被当成患者层面的结论

`3.4.1` 一节交代得很清楚：「Since individual LAD data were not disclosed in the studies, these analyses used the average LAD of the populations included in each study.」也就是说，作者手里没有一位患者的左房内径，只有六项研究各自的均值。他们把均值不超过 44 mm 的研究归为一组，把大于 44 mm 的归为另一组，然后报告「for patients with a left atrial diameter 44 mm, the combination ... markedly reduced the recurrence rate」。

这是典型的生态学谬误。以表 1 的数字估算：Lee 等（2019）的总均值 44.8 mm、标准差 6.0 mm，若近似正态，约 45% 的受试者左房内径低于 44 mm；Kistler 等（2023）总均值 45 mm、标准差 5 mm，约 42% 低于 44 mm。这些患者中的大多数被排除在「≤44 mm 亚组」之外，而该亚组里又混入了均值 42.0 与 42.2 mm 的两项研究中超过一半的高于 44 mm 的患者。作者报告的 RR 0.67（0.49–0.92）与 RR 0.53（0.37–0.77），描述的是一个「研究均值落在某个区间」的分组，不是一个「患者左房内径落在某个区间」的分组。两者在临床上的含义完全不同：前者不能用来回答「这位左房 41 mm 的患者是否应该加做 BOX」。

表 1 还提供了两处直接的内部反证。Yamaji 等（2020）的 CPVI + BOX 臂左房内径为 42 ± 5 mm、CPVI 臂为 45 ± 5 mm，而该研究的合计值为 45 mm，按规则被划入「>44 mm」亚组——也就是说，这一研究的干预臂实际处于作者认为「有效」的区间，却被归入了「无效」的亚组。Kistler 等（2023）方向相反：BOX 臂 46 mm、CPVI 臂 44 mm，合计 45 mm。两项研究的两臂分别跨在 44 mm 两侧，把它们整体塞进某一侧，等于把组内差异当成了噪声。

### 44 mm 这个阈值是在看到结果之后定下来的

`3.4.1` 的叙述顺序值得逐句读：先做留一法敏感性分析，发现「the data from Kistler et al. significantly impacted the outcomes」；随后「Based on the surgical experience at our research center, the lowest recurrence rate of arrhythmia during follow-up was observed with CPVI combined with BOX ablation when the left atrial diameter was less than 44 mm」；再「It is hypothesized that the left atrial diameter is a critical factor ... with a proposed threshold value of 44 mm」；最后据此做亚组分析。

这段自述说明三件事：阈值不是预先设定的，而是来自作者所在中心的手术经验；提出阈值的动机是解释 Kistler 这一项离群研究；亚组分析在阈值确定之后才进行。在这样的顺序下，44 mm 这个切点同时承载了「事后发现」与「事后检验」两重身份，其 P 值与 RR 不能按常规显著性水平解读。一个诚实的做法是明确写出「本亚组为事后探索，切点由数据提示」，并把结论限定为假设生成；本文的摘要与结论则把它当作已有结论使用。

### 亚组之间从未做过交互检验

摘要与正文都报告了两个亚组的 RR（≤44 mm 组 0.67，AF 亚组 0.53；>44 mm 组 AF 的 RR 为 1.15），却没有任何一处给出亚组间差异的检验（test for subgroup differences，即交互作用的 Q 或 P）。`3.4.2` 的一句「After conducting subgroup analyses, the consistency across all groups was observed to be 0%」说的是组内 I² 为 0%，不是组间差异显著。这两件事不能互相替代：两组各自的置信区间都不跨 1，并不等于两组的效应量彼此不同；要主张「左房大小修饰了 BOX 的疗效」，必须报告交互检验的 P 值与组间差异的统计量。缺少这一步，所谓「亚组效应」只是一次分层展示。

### 三处正文与表格的数字对不上

`3.5` 写「After excluding this study, the revised average increase in operation time was 21.00 minutes (MD = 15.64, 95% CI = 6.99–24.29, I2 = 0%)」。同一句话里，文字说延长 21.00 分钟，括号里的合并均数差是 15.64 分钟，相差 5.36 分钟。摘要采用的是 15.64，因此 21.00 这个数字在全文没有第二次出现，无法判断它来自哪一次计算。

`3.4.4` 写「The integration of CPVI and left atrial BOX ablation extended the ablation time by an average of 14.86 minutes (MD = 14.86, ...)」，剔除 Kistler 后改为 19.77 分钟。剔除一项研究后效应量反而变大，这在方向上是可能的（Kistler 的差值为 34 ± 21 对 28 ± 12，仅 6 分钟），但作者没有说明剔除的理由是否仅限于高功率短时程策略，也没有报告剔除前后的研究数与患者数。

第三处在纳入标准与纳入研究之间：`2.1` 写「Eligible participants were those with persistent atrial fibrillation ... undergoing radiofrequency ablation for the first time」，而 `3.3` 写「the study by Aryana et al. combined cryoballoon and RF ablation」。冷冻球囊不属于射频消融，这一项研究按作者自己写下的纳入标准本应被排除，或者纳入标准应当改为「导管消融」。这不是文字问题：Aryana 的研究在表 2 中的消融时间（51 ± 15 对 29 ± 14 分钟）与手术时间（168 ± 34 对 127 ± 40 分钟）与其他研究差异明显，也正是它在手术时间分析中被剔除的原因。

### 随机化的均衡性有三个可疑之处

第一，六项研究的样本量分配并不都是 1:1。Yamaji 等（2020）为 24 例对 54 例，Lee 等（2019）为 102 例对 105 例，Kistler 等（2023）为 170 例对 168 例。24 对 54 这样的比例在一项 RCT 中并不常见，作者没有说明该研究的随机方法、区组大小或分配比例，也没有在质量评估中对此作任何评论。

第二，Yamaji 研究的两臂基线差异明显：BMI 25.9 ± 4.0 对 22.7 ± 3.2，左房内径 42 ± 5 对 45 ± 5。这两项都不是随机化后应当出现的差异，而作者在 `3.3` 里只描述了合计特征，没有讨论任何一项研究的基线可比性。

第三，`3.2` 的偏倚评估只有一句「We conducted quality assessment by taking the following aspects into account」，随后列出 Cochrane 工具的七个域，结果全部放在 Fig. 2，正文没有报告任何一项判断（有几项研究是低风险、几项是高风险、哪些域存在普遍问题）。读者只能看图，无法核对文字。

### 随访与结局定义在六项研究之间是否一致，没有任何交代

主要结局被定义为「the recurrence rate of any atrial arrhythmias (AAs) within one-year post-treatment」，但全文没有说明：复发的判定标准（发作持续时间阈值）、空白期（blanking period）的长度、随访使用的监测手段（门诊心电图、24 小时 Holter、7 天 Holter 还是植入式记录仪）、随访期内抗心律失常药物的使用与停用规则、是否允许重复消融并如何计入结局。这些细节直接决定「复发率」这个数字在不同研究之间是否可比，也是这类 Meta 分析异质性的主要来源。

`3.4.2` 把 AF 复发与房速/房扑复发分开报告，RR 分别为 0.77（0.52–1.14，I² = 64%）与 1.12（0.75–1.68，I² = 41%）。后者的点估计大于 1，说明 BOX 可能把复发从房颤「转移」为有组织的房速/房扑——这在后壁隔离的文献里是一个已知现象，而本文只在讨论里以「no significant difference」一句带过，没有把两个终点放在一起解释。

### 无法核实（需补充材料）

患者层面的左房内径分布；44 mm 阈值的预先设定依据；亚组间交互检验的统计量；复发的判定标准、空白期与监测方式；抗心律失常药物使用规则；重复消融的处理；六项研究的随机化方法与分配比例；Yamaji 研究 24:54 分配的原因；各研究两臂的基线可比性；Fig. 2 中七个偏倚域的具体判断；发表偏倚的评估方法（六项研究不足以绘制漏斗图，正文却称「低」）；剔除 Kistler 与 Aryana 的预设规则。以上均无法从正文核实。

DeepSeek
