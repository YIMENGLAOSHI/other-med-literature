# HMGB2 通过碱基切除修复途径促进胶质瘤放疗抵抗并与不良预后相关（*Translational Oncology*，2024）
证据基础：全文（*Translational Oncology*，2024；DOI: 10.1016/j.tranon.2024.101977，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **标题的"targeting base excision repair"没有对应的 BER 功能实验（第二遍发现，最要害）**：BER 证据只有三条——GSEA 在 BER/NER/MMR/HR 四条通路同时富集、共表达网络把 APEX1 与 HMGB1 排在 HMGB2 邻近、5 µM olaparib 处理后"the expression of HMGB2 decreased greatly"（Fig. 6 L-M）。没有彗星实验、AP 位点定量、PARP 活性或 BER 报告体系；olaparib 那一步是"抑制 PARP 后 HMGB2 下降"，属反向推断，不能证明 HMGB2 参与 BER。作者自己在讨论中只敢写"possibly through HMGB1"，标题却写成确定机制。

2. **关键表格的算术自相矛盾，直接动摇两个主结论（第一遍发现，要害）**：Table 1 的两列按行列相加为 253 与 257，列名却写 325 与 301，差额 72 与 44 无 NA 行、无解释，而 p<0.001 的生存结论正建立在这两个数据集上。Table 2 全表按 26 对 26 合计，唯独给出 P=0.042 的增强边缘厚度一行合计为 23 与 24，缺 5 例；ADC 相关的实际样本量是 11 例（正文"Of these, 11 had diffusion weighted imaging"），摘要却与 52 例的组间比较并列呈现。

3. **从回顾性标志物直接给出治疗强度建议，越出数据边界（第二遍发现，重要）**："we could appropriately expand the radiotherapy target area, increase the radiation dose and temozolomide administration time for patients with high HMGB2 expression"——本文无干预、无剂量-效应、无随机，MGMT 缺失 35/52，无法分层；同一段的"distinguish between disease recurrence and pseudo-progression"也无假性进展病例与诊断准确性分析。本院 1 年 AUC 仅 0.656（Fig. 3F），与"predictive marker"的定位不符。

**可信度评级与判断**

评级：**低**。判断：**需修正后引用**，且只能引其细胞层面的双向表型观察。如需引用，只能这样写：该单中心研究在 U251 敲低与 U87 过表达两个方向观察到 HMGB2 表达与胶质瘤细胞集落形成、照射后 γ-H2AX 灶数量同向变化，提示 HMGB2 与放射敏感性相关；其 BER 通路归属、独立预后价值与影像学关联均因缺功能性验证、样本量过小与表格数据不一致而不足以据此引用。

理由：可采之处在于设计的双向性——同一标志物在两株细胞上分别做敲低与过表达，集落形成与 γ-H2AX 两个终点方向一致（Fig. 8A–J），比单方向操作更有说服力；临床侧把 CGGA 两个数据集、TCGA 泛癌、GEO 三个数据集与本院 52 例串起来，工作量与逻辑链条完整；抗体货号、siRNA 序列、qPCR 引物均已给出，方法可部分复制；作者也如实标注了 IDH、MGMT、1p19q 的大量缺失。但评为低而非中，原因有三：其一，论文标题与摘要把"BER"写成既定机制，而全文没有一项 BER 功能测定，这是核心主张与证据类型的错配；其二，Table 1 与 Table 2 的算术矛盾不是措辞问题，而是数据层面的不一致，读者无法判断哪个分母、哪一格的计数为真；其三，治疗建议与鉴别诊断用途均无数据支撑。三者叠加后，本文的结论只能作为假说保留。

还须说明一处结构性问题：本院 64 例被拆成 12 对 WB 与 52 例 IHC 两套互不衔接的分析，前者只证明"肿瘤高于癌旁"，后者只做生存与影像关联，两组的分级构成也不同（WB 组含 4 例 II 级，IHC 组 II 级仅 6 例而 IV 级 29 例）。因此"蛋白水平证据支持上述结论"这一摘要句，实际由两个不可互证的子集拼成；读者若要引用本院的蛋白证据，只能引"12 对组织中肿瘤高于癌旁、p<0.0001"这一条，不能延伸到预后或放疗抵抗。

**无法核实清单**

- CGGA 高/低表达的分组界值（中位数、最优截点或三分位）；
- Table 1 两列 253/257 与标题 325/301 之间 72/44 例的去向；
- Table 2 增强边缘厚度一行缺失 5 例的原因与补齐后的 P 值；
- ADC 分析的 11 例的 ROI 勾画规则与与 IHC 层面的匹配方式；
- Multivariate Cox 的协变量清单、事件数与比例风险假设检验；
- PFS 的事件定义（影像学进展或死亡）与随访间隔；
- 两位病理医师 IHC 评分的一致性（κ）；
- 集落实验的接种细胞数、铺板效率、独立重复次数与 SF2/SER 数值；
- 是否存在回补实验或第二条 siRNA；
- olaparib 实验的剂量-反应曲线与重复次数；
- 伦理批准号与回顾性资料的知情豁免形式；
- 补充图 A.1、B.1 与 Table A.1 的内容；
- 12 对 WB 组织与 52 例 IHC 病例的重叠情况与分级构成差异的影响；
- Table 2 中多个期望频数小于 5 的格子是否改用 Fisher 精确检验；
- 生存比较所用检验（log-rank 或 Wilcoxon）与比例风险假设是否检验；
- 集落形成实验中"two weeks"培养期间换液与克隆判读的盲法安排；
- 本院 52 例中接受放疗者 46 例的实际剂量与分割，是否与"放疗抵抗"的判断相匹配；
- 讨论中"first time"主张所依据的检索范围与时间。

**最关键的三条修改建议**

1. 补 BER 功能测定或改写标题：以碱性彗星实验、AP 位点荧光探针或 BER 报告质粒比较 HMGB2 敲低/过表达细胞在照射后的修复动力学；若不补，标题与摘要中的"by targeting base excision repair"必须改为"associated with DNA damage repair pathways"，并把 olaparib 实验明确标注为药理学的间接提示。
2. 逐表核对并补齐分母：重算 Table 1 两列的实际纳入例数与缺失例数，在表内增列"NA"并说明剔除规则；补齐 Table 2 厚度一行的 5 例并在表注中写出每个 P 值的检验方法与是否经多重校正；单独列出 ADC 分析的 n=11 与相关系数区间，不与 52 例的组间结果混排。
3. 收束临床推断：删去"expand the radiotherapy target area, increase the radiation dose and temozolomide administration time"与"distinguish… pseudo-progression"两处建议，改为"高 HMGB2 与更短 OS/PFS 相关，其作为分层因素的價值需前瞻队列验证"；同时在 Results 中如实报告 1 年 AUC 0.656 所代表的弱判别力，不再使用"predictive marker"的统称。

**归属说明**

**归属仅到院系/医院级**：本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

DeepSeek
