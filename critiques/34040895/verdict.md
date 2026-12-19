# PLOD1 表达水平与胶质瘤预后的公共数据库分析（*PeerJ*，2021）
证据基础：全文（*PeerJ*，2021；DOI: 10.7717/peerj.11422，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **三个 GEO 验证集的登录号在全文被留空，数据来源不可核验（第三遍发现，最要害）**：`## Data collection and download` 写"selected , and as validation sets"，随后只给"153 glioma samples and 23 normal samples"、"80 glioma samples and 4 normal samples"、"117 glioma samples and 13 normal samples"三组数字；Figure 2 图注同样写"(B) dataset. (C) dataset. (D) dataset."。没有 GSE 编号，读者无法确认平台、级别构成、是否含生存数据、正常对照的组织来源，任何所谓"多队列验证"都无法复核。
2. **以中位数切分表达量再据此构建 Cox 模型与列线图，切点、训练集与校准集全部内循环（第一遍发现，同样要害）**：Methods 明写"According to the median expression level of PLOD1, high and low group were divided"，CGGA 与 TCGA 各自按本队列中位数切分，因此两队列"高表达组"不代表同一表达水平；列线图在同一 CGGA 队列拟合又画校准曲线（图注自称"the CGGA training cohort"），未划分验证集，未报告 C-index，ROC 用 1、3、5 年而列线图用 1、2、3 年，两套时间轴不衔接。
3. **ECM 机制与"独立预后"都未与肿瘤级别/纯度这一混杂区分开，且结论使用了因果语言（第二遍发现）**：共表达的十个基因全部是胶原与间质成分（COL1A1、COL1A2、COL3A1、COL4A1、COL4A2、COL6A2、FN1、HSPG2、CD44、SPP1），PLOD1 本身即胶原赖氨酸羟化酶，二者共表达接近同义反复；作者未做纯度校正、未按级别分层做富集，却在 `## Conclusions` 写"high expression of PLOD1 leads to poor prognosis"。

**可信度评级与判断**

评级：**低**。判断：**不建议引用**，如需提及只能作为"PLOD1 在胶质瘤中表达升高并与分级相关"的数据库层面线索，不得引用其预后模型与治疗主张。

如需引用，只能这样写：有公共数据库再分析报告，PLOD1 在胶质瘤中的表达高于对照脑组织，且表达量随 WHO 级别升高，高表达与较短总生存相关（该文以中位数分组、在 CGGA 与 TCGA 两个公开队列中重复，但未给出 GEO 验证集编号、未报告 AUC 置信区间、未做纯度校正）。

理由：本文的分析链条在技术上是可执行的，工具选择（limma、clusterProfiler 体系之外的 Metascape、GSEA、survivalROC、rms）也都是该领域的常规组合，Table 1 把 CGGA 636 例与 TCGA 592 例的级别、年龄、性别、IDH、1p19q、MGMT、放化疗分布逐项列出，Figure 5 给出五个临床变量的表达分布并标注了 n，这些为后续研究提供了可参考的描述性信息。但它从"描述"走到"预测"的每一步都缺一道关卡：切点由数据决定、模型无外部验证、AUC 无置信区间、通路分析无混杂校正、结论使用因果动词。更实际的问题是数据链断裂——GEO 编号缺失使三个"验证"队列成为不可核对的数字，Table 1 的 IDH 计数（336/300）与 Figure 5E 的图注（347/289）互相矛盾，MGMT 的"No"百分比（43.4%）与 289/636 不符。在这样的文本上引用"PLOD1 是独立预后因子"，等于把一个内部不自洽的模型当作已确立的标志物。

之所以不评"中"，是因为评级要看的不是工作量而是可核验性：一篇公共数据库再分析的全部价值在于他人能拿到同样的数据重跑，而本文连数据集名字都没有留下，这一点无法用写作瑕疵来解释。也不能因为"结论方向可能正确"就放宽标准——PLOD1 属于胶原修饰酶家族，其与间质成分共表达的方向有生物学合理性，但合理性不等于可引用性；同样，TCGA 与 CGGA 两个大样本的方向一致确实降低了偶然性的可能，可这两个队列被反复用于表达差异、KM、ROC 与共表达验证，所谓"多队列一致"实际上是同一批数据的多次呈现，独立重复的价值被高估了。在这两点上，读者容易因为数据量大、图多而给出偏高的评价，本文的实际情况是：数据量不小，设计却不支持任何预测性主张。

**无法核实清单**

- 三个 GEO 数据集的 GSE 登录号及其平台、级别构成、生存数据是否存在。
- CGGA 从 1,018 例到 636 例、TCGA 从原始下载到 592 例的逐步剔除数量与缺失变量分布。
- 20 例非胶质瘤脑组织的来源（尸检、癫痫手术、瘤周组织）与取材部位。
- PLOD1 表达值的归一化方式与单位，Y 轴是否为 log2 转换后的 TPM 或 FPKM。
- 中位数切点在 CGGA 与 TCGA 中的具体数值，以及 42 岁年龄切点的来源。
- Cox 模型中 PLOD1 的自变量形式（连续、标准化或二分类），以及 1.283 对应的单位变化。
- 比例风险假定检验、共线性诊断与缺失值处理方式。
- 时间依赖 ROC 的删失处理与 AUC 的置信区间。
- 校准曲线的重抽样方法与列线图的 C-index。
- 共表达分析中 Pearson 与 Spearman 的选择依据、具体相关系数与 P 值。
- GSEA 的 FDR 值与富集基因列表。
- `## Data Availability` 所称"raw data are available in the Supplementary Files"是否确有对应文件。
- 本文是否获得任何资助；正文没有 Funding 一节。

**最关键的三条修改建议**

1. 补齐三个 GEO 数据集的 GSE 编号（方法、结果、Figure 2 图注、Figure 8 说明四处同步），并补一张样本流程图，标出 CGGA 1,018→636 与 TCGA 原始→592 每一步的剔除数与原因；同时把 Table 1 与 Figure 5E 的 IDH 计数统一，重算 MGMT 两行的百分比。
2. 放弃中位数二分，改用连续变量 Cox（报告每 1 个 SD 或每 1 个 log2 单位的 HR 与 95% CI），或预先声明切点并在外部队列固定使用；为 AUC 补 95% CI 并与"级别+IDH+1p19q"基线模型做 ROC 对比；把列线图拆成训练与验证（例如 CGGA 拟合、TCGA 校准），报告 C-index，并统一预测时点。
3. 在富集与共表达分析前加入肿瘤纯度估计（ESTIMATE 或同类工具）作为协变量，或按 WHO 级别分层重做 GSEA；把 `## Conclusions` 中"leads to"改为"is associated with"，把摘要中"novel biomarker for the treatment"改为"candidate prognostic marker requiring external validation"；补入 Funding 与文内引用编号。

**归属说明**

**归属仅到院系/医院级**。本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

DeepSeek
