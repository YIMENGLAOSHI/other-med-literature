# 结直肠癌 lncRNA 相关竞争性内源 RNA 网络的构建与综合预后分析（*Frontiers in Genetics*，2020）
证据基础：全文（*Frontiers in Genetics*，2020；DOI: 10.3389/fgene.2020.00583，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **所谓验证集是主队列的随机抽样子集，C-index 在子集中反而高于主队列（第一遍发现，最要害）**：`## Construction of Nomogram` 写"the whole enrolled cohort was considered as the primary cohort. Fifty percent, 70%, and 90% of patients from the primary cohort were randomly selected as validation sets"。三个子集彼此重叠并与训练数据完全重叠；主队列 C-index 0.838（0.785–0.891），三个"验证集"却为 0.822、0.845、0.842，两个更高，这不是验证能产生的模式。
2. **预后基因初筛在 161 个 lncRNA、97 个 miRNA、161 个 mRNA 上逐一取 P<0.05，报告的显著数与随机期望几乎持平（第一遍发现，同样要害）**：零假设下 161 次检验的期望假阳性约 8.05 个，本文报告 14 个 lncRNA、11 个 miRNA、7 个 mRNA；未见任何 FDR 控制或独立复核。X-tile 的最优切点与 Cox 又在同一批生存数据上完成，风险评分再按中位数二分后放回同一模型（lncRNA 风险 HR 4.900，miRNA 风险 HR 4.027），构成典型的双重使用结局。
3. **从数据库预测到"肿瘤发生通过 ceRNA 网络失调"的因果结论，全程无实验；"首次"三处表述被自引文献推翻（第二遍发现）**：`## Conclusion` 写"our research specifies that tumorigenesis occurs through the dysregulation of ceRNA network"，而 Discussion 自承"require further investigation and experimental confirmation"；文中还写"our study is the first that combines a ceRNA network with TCGA data"与"this is the first nomogram to combine clinicopathological data with lncRNA, miRNA, and mRNA signatures"，但其参考文献已包含 Li 等 2018 的结肠癌 ceRNA 网络论文与 Song 和 Fu 2019 的 ceRNA 网络列线图论文。

**可信度评级与判断**

评级：**低**。判断：**不建议引用**，其中列线图、C-index、三个风险评分与"首次"定位均不宜转引。

如需引用，只能这样写：一项基于 TCGA 结直肠癌转录组与 miRNA 数据的计算分析，用数据库预测构建了 lncRNA–miRNA–mRNA 网络，并报告若干 lncRNA、miRNA 与 mRNA 的表达与总生存相关（原文的验证集为主队列的随机抽样子集，未做多重检验校正，网络关系未经验证）。

理由：本文的可取之处在于流程完整：从 edgeR 差异表达、clusterProfiler 富集、ENCORI 与三个靶基因数据库的交集预测、Cytoscape 可视化，到 univariate Cox、stepwise 多因素、risk score、列线图、校准曲线与决策曲线，中间没有明显断步；Table 1 的十行变量计数逐项相加都等于 335，说明制表时是核对过的。问题在于这套流程的每一个"选择"步骤都在同一批 335 例上完成——切点由 X-tile 按生存最优选出，基因由 P<0.05 选出，系数由 stepwise 选出，分组由中位数决定，模型评价又回到同一批人身上，最后用随机子集充当验证。这样得到的 C-index 0.838 是表观值，几乎必然高估。加上 335 例的死亡数与随访时间从未报告，读者连过拟合的程度都无法估计。

之所以不评"中"，是因为这类"ceRNA 网络 + 列线图"论文的数量已经很多，其证据价值完全取决于两点：网络关系是否有实验或至少表达相关性支持，以及模型是否在独立数据中检验。本文第一点只有数据库预测，第二点用同一队列的随机子集冒充验证，两点都未做到。在这种情况下，讨论中关于 H19、MIR17HG、ST8SIA6-AS1 的大段文献综述无法为本文结果增加分量。还有一处值得单独点出的细节：富集分析的头号条目是"muscle contraction"与"salivary secretion"，这两个条目提示差异表达在很大程度上由癌与癌旁组织的固有成分差异驱动，而不是由肿瘤本身的调控网络驱动；如果连输入网络的差异基因都主要是组织构成差异的产物，那么在其上叠加 Cox 与列线图，只是把这些差异重新包装成生存关联。这一点比任何单个统计瑕疵都更伤根本。

**无法核实清单**

- 335 例的死亡例数、中位随访时间与删失比例。
- 三套风险评分公式中各 RNA 的系数值。
- stepwise 多因素的进入与剔除标准（P 值阈值还是 AIC）。
- X-tile 得到的具体切点数值，以及是否在同一数据上重复优化。
- 50%、70%、90% 子集抽样的随机种子与是否分层。
- 主队列 C-index 是否做过乐观度校正（bootstrap 或交叉验证）。
- 列线图的最终五个变量清单（正文两处不一致，Table 1 多因素列有空缺）。
- "eight of 13 evaluated clinical features"中另外 5 个变量是什么。
- Supplementary Table S1 至 S5 的实际内容（PMC 版本只有外链）。
- 网络中 lncRNA 与 mRNA 同为 161 个是否抄写错误。
- ceRNA 关系是否经过 lncRNA 与 mRNA 表达正相关、miRNA 与靶基因负相关的检验。
- 风险评分与肿瘤纯度、MSI/MMR 状态、BRAF/RAS 突变、左右半的关系。
- 各 RNA 在不同测序平台与注释版本下的定量一致性。
- 是否遵循 TRIPOD 报告规范（正文未提及）。
- 为何没有伦理声明一节。
- 正文所称"13 evaluated clinical features"中未被列入 Table 1 的变量清单。
- 列线图预测 1 年与 5 年生存时的校准曲线（正文只展示 3 年）。
- 决策曲线中"净收益"的具体数值与阈值概率范围。

**最关键的三条修改建议**

1. 重建验证方案：把 335 例按时间或随机做真正的训练/验证划分（模型只在训练集拟合，验证集不参与任何选择），或改用 bootstrap 乐观度校正并报告校正后的 C-index；删除"50%、70%、90% 随机子集"这一表述，因为它们不是验证集。
2. 把选择与评价分开：X-tile 切点、基因初筛与 stepwise 全部在训练集完成，且初筛改用 FDR 控制；为风险评分公式给出完整系数；报告死亡数与随访时间；把"tumor recurrence"与"neoplasm cancer"从基线预测变量中移除，或明确把时间零点设在复发之后。
3. 修正结论与定位：把"tumorigenesis occurs through the dysregulation of ceRNA network"改为"与……相关，需实验验证"；删除两处"first"表述或改为与 Li 等 2018、Song 和 Fu 2019 的具体差异；补入 MMR/MSI 与左右半的分层分析，并补写伦理声明（使用公开去标识化数据、无需伦理批准）与 TRIPOD 清单。

**归属说明**

**归属仅到院系/医院级**。本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

DeepSeek
