# 中性粒细胞胞外诱捕网经线粒体 ROS 与钙信号障碍驱动脓毒症 CD4⁺ T 细胞功能失调（*Molecular Medicine*，2026）
证据基础：全文（*Molecular Medicine*，2026；DOI: 10.1186/s10020-026-01607-0，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **体内联合治疗的剂量与时点不对等，协同结论不成立（第一遍发现，最要害）**：`## CLP mouse model and treatment` 一处写「Twenty-four hours post-CLP, mice were administered ... DNase I (5 mg/kg), mitoTEMPO (2 mg/kg), or a combination」，下一处写「In the mitoTEMPO treatment group, mitoTEMPO (2 mg/kg) was administered intraperitoneally both preoperatively and 24 h post-CLP. In the combination treatment group, mitoTEMPO was administered following the same schedule, with an additional single intraperitoneal injection of deoxyribonuclease I (5 mg/kg) administered 24 h and 48 h after surgery」。四个问题叠加：mitoTEMPO 术前给药即预防而非治疗；联合组的 DNase I 在 24 h 与 48 h 各给一次（却写作 a single injection），总量是 DNase 单药组的两倍；两组比较的基础因此不对等；而全部体内实验每组仅 n = 4 或 n = 8。

2. **结果段自己提出了 IL-2 下降的替代解释，摘要与结论把它抹掉了（第二遍发现，最要害）**：`## NETs disrupt calcium-NFAT signaling...` 一节写「increased expression of TBX21/T-bet, IFNG, STAT3, RORC, and IL-17-related genes, suggesting that NET-exposed cells may already be undergoing Th1/Th17-like effector differentiation. Therefore, the observed reduction in IL-2 levels might partially reflect this differentiation process toward effector phenotypes, rather than solely indicating impaired T-cell activation」。这段自陈在摘要与结论中被替换成「suppressing calcineurin activity and NFAT nuclear translocation, thus impairing T cell activation and IL-2 production」，一个 thus 取消了两种机制的竞争关系。

3. **钙的三组数据彼此不自洽（第二遍发现，重要）**：胞质钙「elevating」、内质网释放「remained intact」、钙内流「markedly impaired」、calcineurin 活性「significantly suppressed」四项并存，作者未给出能同时容纳它们的模型；而 calcineurin 是钙依赖磷酸酶，胞质钙升高本应提高其活性，方向相反的现象只用一句「钙内流受损」解释，没有钙微域或钙调蛋白结合的实测。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**。如需引用，只能这样写：「一项单中心研究（50 例脓毒症患者与 31 名健康对照，另含 CLP 小鼠与 Jurkat 及原代 CD4⁺ T 细胞实验）报告，患者循环 MPO-DNA、NE-DNA 与 dsDNA 升高，MPO-DNA 与 SOFA 正相关（R² = 0.4874）；体外制备的 NETs（5 μg/mL，以 dsDNA 计）可降低 CD4⁺ T 细胞 IL-2 分泌、抑制钙内流并诱导凋亡，DNase I 预消化可部分逆转；CLP 小鼠中抑制 mtROS 与清除 NETs 的联合处理在 7 天生存与器官损伤指标上优于未处理组，但各组 n 仅 4–8，且联合组与单药组的给药剂量与时点不一致。」

理由：这项工作的工作量与完整性在同类基础研究中属中上。三条证据线（临床横断面、细胞、动物）都做了，且每一线内部都有互补的读数：人体部分测了三种 NETs 标志物而非单一指标；细胞部分在同一体系里同时测了 IL-2、calcineurin 活性、NFAT 核转位、胞质钙与钙流、线粒体钙、mtROS、ΔΨm、凋亡与电镜形态；动物部分测了生存、器官损伤标志物、脾指数、H&E 与 TUNEL；还做了 CD8⁺ T 细胞作为对照，发现其对 NETs 的钙流反应与 CD4⁺ 不同。试剂、批号、仪器型号、抗体稀释比、流式平台与软件都写得具体，比大量同类论文的可复现性高。数据落在 CNCB（PRJCA049036），人与动物的伦理批号齐全，资助与作者贡献清楚。局限段也主动承认了 Jurkat 的替代性、单中心样本量、NETs 成分未分离三项。

负向面的核心是「因果链的中段」与「体内证据的可靠性」。因果链上，人体只提供相关，体外提供直接作用但用的是转化细胞系与超生理浓度，体内提供结局改善但干预不特异（mitoTEMPO 全身给药）且剂量不对等；标题用 drive、结论用 establish，把这四段黏成了一条完成时态的因果链。体内证据上，n = 8 的生存曲线、术前给药的抗氧化剂、两倍剂量的 DNase，三者叠加使「联合优于单药」这一最实用的结论无法成立。

为什么评「中」而不是「低」：低评级的典型特征是数据自相矛盾到不可解释、或实验设计根本回答不了所问的问题。本文的数据本身能解释——NETs 在体外损伤 CD4⁺ T 细胞、DNase 可逆转、mtROS 参与，这几条在多个独立读数上互相印证；钙与线粒体的耦合方向虽有悖论，但测量本身是成立的。问题在于推论的外推距离与体内实验的严谨度，属于「结论打折后仍然可用」的类型。为什么不是「高」：核心治疗学主张（联合优于单药并改善生存）建立在一个剂量不对等、样本极小的比较上，而 IL-2 的替代机制被摘要隐去，钙悖论未获解释，这三处任何一处都足以让引用者在使用该文时必须加上限定。

**归属仅到院系/医院级**。本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**无法核实清单**

- Sepsis-3 的实际执行方式（文中一处写成「体温、心率、呼吸频率异常」，与全文使用的 SOFA 体系不相容）；
- 50 例患者的感染部位、病原体、SOFA 分布、血管活性药物与 28 天结局；
- 31 名健康对照的来源、年龄与性别匹配；
- Table S1、Table S2 与 Figure S1–S4 的内容（PMC 正文中不可得）；
- RNA-seq 的供者数与生物学重复数；
- limma 是否做 voom 转换、是否过滤低表达基因；
- 各组小鼠的 n、随机化方法与盲法；
- 围手术期镇痛与提前处死的中止标准；
- 生存曲线的检验方法与 P 值；
- DNase I 单药组的生存结果；
- 体内是否测过 T 细胞内的 mtROS，或做过 T 细胞特异性干预；
- NETs 制品中残余 PMA、LPS、组蛋白与 MPO 的定量；
- 人血浆 dsDNA 的单位，以及体外 5 μg/mL 与体内暴露的对应关系；
- mitoTEMPO 在 Jurkat 实验中的浓度；
- CD8⁺ 钙流实验的 n 与统计量；
- 组织学损伤的评分方法与评分者。

**最关键的三条修改建议**

1. 重做体内联合治疗实验，把三处不对等改掉：mitoTEMPO 统一从 CLP 后 24 小时开始给（若保留术前给药，须设「术前 mitoTEMPO 单次」对照臂）；联合组的 DNase I 剂量与给药次数与 DNase 单药组完全一致；四臂等剂量，n 按生存主要终点做功效计算（以 75% 对 40% 的 7 天死亡率为参数，每组约需 25 至 30 只），并报告 log-rank 的 χ² 与 P、风险比及 95% CI。若无法扩大样本，应把生存结论改写为「趋势性观察」。
2. 补做三项区分实验，处理机制上的三处空洞：其一，用 CD4⁺ T 细胞特异性手段（如 MitoQ 标记分选后的 T 细胞回输，或 T 细胞条件性敲除）确认 mtROS 的作用发生在 T 细胞内，而非全身效应；其二，用环孢素或 FK506 抑制 calcineurin 后观察 IL-2 是否进一步下降，以区分「钙-NFAT 抑制」与「Th1/Th17 分化」两种解释；其三，测静息胞质钙升高的来源（质膜钙泵活性、线粒体钙缓冲、Na⁺/Ca²⁺ 交换体），给出能同时解释「胞质钙升高 + 钙内流受损 + calcineurin 受抑」的模型。
3. 补齐报告与剂量桥：在正文给出 RNA-seq 的供者数与重复数、limma 的预处理细节；把 Table S1/S2 的关键内容（感染部位、病原体、SOFA、合并用药、28 天结局）搬进正文表格；给出血浆 dsDNA 的单位，并讨论 5 μg/mL 的体外浓度相当于体内何种负荷，必要时补做 1 μg/mL 与 0.5 μg/mL 的低剂量组；按 ARRIVE 补随机化方法、盲法、镇痛与中止标准、样本量依据；修正 Supplementary Inforamtion 的拼写并确保补充材料可获取。

DeepSeek
