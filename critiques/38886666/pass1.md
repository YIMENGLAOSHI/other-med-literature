# 单髁膝关节置换治疗合并前交叉韧带功能障碍的内侧间室膝关节炎的疗效（*BMC Surgery*，2024）
证据基础：全文（*BMC Surgery*，2024；DOI: 10.1186/s12893-024-02482-4，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 暴露组的定义把"滑膜损伤"与"韧带断裂"合并

`## ACL functional assessment` 写"The ACL is then categorized as functioning and dysfunctioning (including: synovial damage, longitudinal fracture, fragility or fragmentation)"，`## General information of patients` 写"27 cases in the N-ACLF group had combined synovial damage, 19 cases had combined longitudinal splits, and 6 cases had partial or near-complete ACL tears"。52 例中有 27 例（51.9%）仅为滑膜损伤，19 例为纵行劈裂，只有 6 例是部分或近完全断裂。滑膜损伤与纵行劈裂在解剖上仍保留韧带的连续性，其生物力学功能与"ACL 缺失"相差很远；把它们合并为一个"ACL 功能不良"组，等于把一半以上的"轻症"与少数"重症"放进同一个暴露类别。本文的结论是"UKA 可用于 ACL 功能障碍者"，而数据显示的其实是"UKA 用于以滑膜损伤为主的轻度 ACL 异常者效果良好"。这一区别直接决定结论能否外推到真正的 ACL 缺失患者。

### 分组靠术中手感，没有任何可靠性评估

方法写"the surgeon assesses the function of the ACL by visual inspection and by pulling on the ACL with a tendon hook"，又说"the degree of ACL injury was evaluated using the anterior drawer test under preoperative anesthesia and the use of tendon probing hooks to pull the ACL during surgery"。前者是术者主观分级，后者是麻醉下的前抽屉试验，但正文没有报告前抽屉试验的位移数值、分级标准（如 IKDC 的 A/B/C/D），也没有报告两名评估者之间的一致性。全文没有一处列出术前的 KT-1000、应力位 X 线或 MRI 分级结果，而这些是术前就能获得的客观信息。一个由术者单方面判定的二分暴露，在没有盲法与一致性数据的情况下，分类误差会同时稀释真实效应并把一部分 ACL 完好者误分入暴露组。

### 只有 t 检验，分类变量与纵向数据都被当作两组均数

`## Statistical analysis` 全文为"Two-group comparisons were performed using the independent samples t-test. P < 0.05 was considered statistically significant."Table 1 的性别（18/42 对 15/45）是分类变量，不能用 t 检验比较；Table 3 的 KOOS 在术前、6 个月、1 年、2 年四个时点各测一次，同一患者重复测量，正文却对每个时点分别做独立样本 t 检验，既忽略了患者内的相关性，也没有做重复测量方差分析或混合效应模型。五个 KOOS 维度乘四个时点乘两组，至少 40 次比较，没有任何多重比较校正。以这种方式处理纵向数据，I 类错误会显著膨胀，而组内前后比较（如"#P < 0.05 vs. preoperative"）用配对与不配对检验混在一起，也未说明各自用了哪一种。

### Table 1 的两个 P 值与按表中数字算出的结果不符

按 Table 1 的均值与标准差计算：年龄 62.0 ± 5.4 对 64.1 ± 4.8，合并标准误约 0.94，t 约 2.23，双侧 P 应接近 0.027，表中却写 0.054；病程 8.4 ± 2.1 对 9.1 ± 1.8，合并标准误约 0.36，t 约 1.95，双侧 P 应接近 0.053，表中却写 0.197。值得注意的是，年龄行写的 0.054 恰好等于按病程数据算出的 P 值，提示两行的 P 值被错位抄写。BMI 行（26.8 ± 4.1 对 27.3 ± 3.7，P = 0.478）与手算相符，说明表中的数字并非全部错误。年龄是本研究唯一接近显著的基线变量，它的 P 值究竟是 0.027 还是 0.054，会改变"两组基线可比"这一前提的判断。

### 组间比较缺失，却下了"两组无差异"的结论

Table 3 只给出各时点组内前后比较的 P 值（标注为 #P < 0.05 vs. preoperative），没有任何一列是 ACLF 组与 N-ACLF 组之间的比较；而正文写"There was no statistical difference between the ACLF and N-ACLF groups(Table 3)"。要做这个判断，必须在每个时点做组间检验并报告差值或效应量。同理，Table 2 的术后胫骨后倾角（5.1 ± 2.4 对 5.4 ± 2.6）也没有给组间 P 值，正文却写"no statistical difference between the two groups in the preoperative and postoperative posterior tibial slope"。摘要把这一点概括为"There were no statistical differences in preoperative and postoperative posterior tibial tilt angle, knee mobility, KOOS, and prognosis between the two groups (P > 0.05)"，而表中根本没有支撑这句话的检验。

### 表 2 的脚注与正文互相否定

Table 2 中 N-ACLF 组术前胫骨后倾角为 7.2 ± 2.9，右上角标有"*"，表注为"*P < 0.05 vs. ACLF group"，同一行的 P 值列写 0.021。也就是说，作者自己标注了术前两组胫骨后倾角存在显著差异（7.2 对 5.3）。但正文写"Within-group comparisons showed that the posterior tibial slope was significantly reduced in the N-ACLF group ... There was no statistical difference between the two groups in the preoperative and postoperative posterior tibial slope"。同一份数据，表里说术前有差异，正文说术前术后都无差异。这一点并非无关紧要：两组基线胫骨后倾角相差 1.9°，而这正是本文讨论的核心变量，术后两组都落在 5.1° 与 5.4°，基线差异被手术"抹平"，这一变化本身可能才是疗效的来源。

### 两年内零翻修的结果没有把握度可言

`## Prognosis` 写"During the two-year follow-up, none of the ACLF and N-ACLF groups required revision, and no complications such as prosthesis loosening, malposition, dislocation, or infection, fat embolism, or deep vein thrombosis were observed."52 例 ACL 功能不良者、随访 2 年、零翻修，这一结果在统计上几乎不携带信息：以 UKA 术后 2 年翻修率 1%–2% 计算，52 例的期望翻修数约为 0.5–1 例，即使真实风险升高 3 倍，也需要数百例才能检出。作者用"no revision"支持"预后良好"，实际上是把"没有足够时间与样本去观察失败"写成"没有失败"。摘要中"prognosis"被列为组间比较的结局之一（P > 0.05），而零事件的结局无法做组间检验，这一表述在统计上不成立。

### 手术技术一节完全缺失

全文没有"Surgical technique"小节。读者无法知道：使用何种假体型号与衬垫厚度、骨水泥还是非骨水泥固定、胫骨后倾角的目标值（讨论中说"should be < 7°"，但术中如何实现未写）、是否使用导航或机器人（结论称"non-robotic"）、截骨量与间隙平衡方法、是否保留 ACL 残端、清理骨赘的具体范围、止血带使用与氨甲环酸。对于一篇以"特定技术使 ACL 功能不良者也能获得良好结果"为卖点的论文，技术细节的缺失使他人无法复制这一术式，也无法判断结果来自假体设计、手术技巧还是患者选择。

### 无法核实（需补充材料）

两组术前的机械轴与内翻角度、屈曲挛缩度数；ACL 状态的术前 MRI 与应力位 X 线结果；麻醉下前抽屉试验的位移数值与分级；评估者人数与一致性；手术医师例数与学习曲线阶段；假体型号与衬垫厚度；胫骨后倾角的测量方法与测量者（是否双人、是否计算 ICC）；随访完成率与失访原因；KOOS 的采集方式（门诊、电话还是问卷）与是否盲法；翻修与并发症的判定依据（影像学标准）。以上均未提供，本批判无法核实。

DeepSeek
