# 人类骨骼肌衰老图谱（*Nature aging*，2024）
证据基础：全文（*Nature aging*，2024；DOI: 10.1038/s43587-024-00613-3，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **统计单元是 10x 文库而不是供体，显著性被结构性放大（第一遍发现，最要害）**：`## Statistics and reproducibility` 一节自陈 "We acknowledge that this can artificially increase the significance for some of the results"，其模型把 "the 10x library as an individual replicate"，而全文的核心判定标准是 "LTSR > 0.9"。17 位供体被拆成三十余个文库单元后，年龄效应的标准差被压缩，LTSR 被抬高。原始比例图（Extended Data Figs. 1d–f、2a–c）只能供读者目测，不能替代以供体为单位的检验。作者把这个缺陷写在方法里，值得肯定，但写在方法里不等于解决了它。

2. **设计是 8 对 9 的两块抽样，模型却按连续年龄拟合，且图注 n 与正文不符（第一遍与第三遍共同发现，最要害）**：供体为 "8 young (approximately 20–40 years old) and 9 aged (approximately 60–75 years old)"，中间 20 年无样本，而模型写 "Age denotes age in years, scaled and centered"；Fig. 2d 的 n 变成 "young (five donors) versus aged (seven donors)"；讨论又说 "we included a few specimens from middle-aged donors (approximately 50–60 years old)"。四处口径不闭合，读者无法确定哪一批供体进入了哪一个模型。

3. **因果语言超出横断面证据，且关键图剔除了与结局相关的供体（第二遍发现，重要）**：摘要写 MuSC 亚群 "causing different aging phenotypes"，而支撑数据是两组不同年龄供体的转录组快照，全文唯一的干预实验只针对 NMJ accessory 基因与 AChR 聚集。"donors 502B, 582C and 583B were excluded from analysis in Fig. 4c due to the fact that more than 75% of myonuclei in those donors could not be confidently assigned to a particular subtype"——以"分型失败"为由剔除 17 位供体中的 3 位，而分型失败率本身可能与年龄和组织质量相关，这使 Fig. 4 的"快肌丢失被代偿"缺少无偏的分母。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**。如需引用，只能这样写：**"该图谱提供了 17 位供体肋间肌的 90,902 个细胞与 92,259 个细胞核转录组，报告老年供体中 MuSC 的核糖体生成基因下降、CCL2 升高，肌纤维层面 IIX 型减少而 IIX 型肌核在慢肌与 IIA 肌纤维内出现，并描述了随年龄增加的 NMJ 附属核群；但该研究为横断面设计、以 10x 文库为统计单元、供体来自机械通气的器官捐献者、年龄呈 20–40 对 60–75 的两块分布，故其关联结论可引，因果表述与'衰老轨迹'类推断不可引。"**

理由：这是本批中数据基础与开放程度最好的一篇。数据与代码双公开（ArrayExpress `E-MTAB-13874`、GitHub `Teichlab/SKM_ageing_atlas`、可视化站点），补充表覆盖供体元数据到 marker 基因与 IHC 计数，任何人可以复查"某个基因在某个亚群里随年龄怎么变"。方法披露的诚实度也高于同类文章：主动写出"未预先估算样本量"、"未设盲"、"以文库为重复会人为提高显著性"、器官供体通气是混杂、CCL2 的人鼠差异可能来自合并症。形态学验证（RNAscope 联合 MYH7 免疫荧光、MYH8+ 肌细胞、中央核比例）把"转录组猜想"往组织学上推了一步，这是很多单细胞文章缺的一环。扣分集中在三处：统计单元错误使所有 LTSR 的绝对值不可采信，只能看方向；年龄的两块分布让"随年龄变化"的斜率失去意义，只能做"青年 vs 老年"的对比；摘要与讨论的因果措辞超出设计。此外，用细胞做 t 检验（Fig. 2m 图注 "P value: unpaired two-tailed t-test"）、验证队列 n = 2 至 4、跨人群（英国供体图谱 vs 中国手术患者验证）拼接，都限制了结论的强度。还有两处写作层面的失信需要点出：`## Methods` 下的验证小节标题误写为 `## Immunfluorescence`；核数据的过滤参数写成 "max 400,00 counts"，既非 40,000 也非 400,000，读者无法判断上游阈值。综合判断：资源价值高，机制与因果推论需降级。

**归属仅到院系/医院级**。本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**无法核实清单**

- 17 位供体逐一对应的年龄、性别、BMI、通气时长、DBD/DCD 类型（正文指向 Supplementary Table 1）；
- Fig. 2d 的 5 与 7 位供体与摘要 8 与 9 位之间的差额去向；
- 讨论所称"middle-aged donors (approximately 50–60 years old)"是否存在于 17 位之内；
- Fig. 4c 剔除三位供体后的实际样本量与效应量；
- 肌核分型阈值 0.5 的敏感性分析；
- Fig. 2m 的 t 检验以细胞还是以供体为单位；
- ilastik 分类器的训练集、准确率与标注者是否盲法；
- 核数据过滤阈值 "400,00 counts" 的确切数值；
- Jaccard 人鼠比较是否做过细胞数或效能匹配；
- 小鼠实验的伦理批号与 ARRIVE 清单；
- I-FAM、II-OTU、II-TNF 等缩写的全称；
- 细胞通讯分析为何只纳入 CCL2、CCL3、CCL4、CXCL8 四条配体；
- Supplementary Tables 1–8 的实际内容（清单只列到表 9–11）；
- 供体是否全部处于脑死亡后机械通气状态，通气时长与 DBD/DCD 类型在两组内的分布；
- 图谱组织（英国供体）与肌纤维分型验证（中国手术患者）两队列的年龄与合并症可比性。

**最关键的三条修改建议**

1. 把统计单元换回供体：以供体为随机截距、以文库为观测层的层次模型重算年龄效应，或先按供体求比例再做青年 vs 老年的供体级检验，并同时报告两套结果；摘要与图注统一写成"每组供体数"，删除任何以细胞数为 n 的 t 检验。仅此一项就会改变 LTSR 的绝对水平。
2. 把"连续年龄"改回"两组对比"：既然供体年龄呈 20–40 与 60–75 两块分布，正文应通篇使用"青年 vs 老年"的对比语言，删除"随年龄单调变化""aging trajectory"一类表述；若坚持连续模型，须补充 40–60 岁样本或明确声明该区间无观测、斜率仅为插值。
3. 补齐 Fig. 4 的分母与验证：把剔除的三位供体单列，给出"纳入/排除"两套肌纤维与肌核比例；为分型阈值做 0.3/0.5/0.8 的敏感性分析；把 RNAscope 的"代表性视野"升级为按供体计数的阳性纤维比例，并在讨论中把"IIX 肌核转移"的三种替代解释（胞质残留、切片阈值、部位抽样）逐一列出，而不只给最有利的一种。

DeepSeek
