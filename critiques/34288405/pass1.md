# FUBP1 通过 DVL1 介导的 Wnt/β-catenin 激活促进结直肠癌干性与转移（*Molecular Oncology*，2021）
证据基础：全文（*Molecular Oncology*，2021；DOI: 10.1002/1878-0261.13064，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 高表达的判定阈值在同一篇文章里出现三个版本

`## 2.5. Immunohistochemistry staining` 一节末尾写 "Samples with SI ≥ 6 were determined as high expression, and those with SI < 6 were determined as low expression"，用的是染色指数（SI），阈值 6。但 `## Fig. 1.` 的图注写 "High FUBP1 expression was considered H‑Score ≥ 5"，既换了名称（SI 变成 H‑Score），也换了阈值（6 变成 5）。到了 `## 3.7. FUBP1 is ubiquitinated by Smurf2 in CRC regardless of KRAS genotype` 一节，又回到 "The proportion of high FUBP1 expression (H‑Score ≥ 6)"。同一批组织、同一个抗体，用 ≥5 还是 ≥6 划分高低表达，会直接改变生存曲线的分组人数与风险比。方法节与两处结果节之间的不一致，使读者无法判断 Figure 1F 的生存分析与 Figure 7D 的三组生存分析是否基于同一套判读标准。

### 样本量与队列来源在三处互不一致

`## 2.1. Human samples` 交代的是三个来源：中山大学肿瘤防治中心收集的 54 例、商业组织芯片 HCol‑Ade180Sur‑08‑M‑088（89 例）与 HCol‑A150CS‑02‑M‑013（75 例）。`## 3.1.` 一节却说 "we retrospectively studied 143 CRC patients' medical records"，并称 89 对癌与癌旁用于比较；`## 3.7.` 又只用 54 例中的 14 例 KRAS 突变与 40 例野生型；Figure 7D 的生存分析总计 52 例（30 + 10 + 12），比 54 例少 2 例且未说明去向。89、143、54、75、52 这五个数字之间没有换算关系，也没有流程图。读者无法判断哪一组病人贡献了哪一张图，更无法判断是否存在重叠计数。

### 蛋白筛选的对照设计把细胞系差异当成了干性差异

`## 3.1.` 的筛选流程是：比较 CD133⁺ALDH1⁺ 的 LoVo 细胞与 SW48 细胞，用 iTRAQ 质谱找差异蛋白，再与三个数据库取交集得到 16 个候选，最后挑出 FUBP1。问题在于 LoVo 与 SW48 是两株来源不同的细胞系（前者来自转移灶，后者来自原发灶），两者之间既有干性差异，也有遗传背景、 KRAS 状态与培养历史的差异。以"分选后的 LoVo 双阳性细胞"对"未分选的 SW48"做比较，差异蛋白里必然混入大量细胞系特异蛋白。要证明 FUBP1 与干性相关，最低要求是在同一株细胞系内比较 CD133⁺ALDH1⁺ 与双阴性群体，或在多株细胞系中重复。本文直到 Figure 3G 才补做"LoVo 双阳性细胞 FUBP1 高于 LoVo 总体"，方向对，但它出现在筛选之后，不能替代筛选阶段的对照。

### 生存分析的关键协变量与事件数都没有报告

`## 2.15. Statistical analysis` 写 "Survival data were evaluated using univariate and multivariate Cox regression analyses"，但结果只给 HR 与 95% CI，没有列出多因素模型纳入了哪些协变量（分期、淋巴结状态、切缘、辅助化疗、MSI 状态），也没有给事件数与随访时间。`## 3.1.` 报告 "The OS of the FUBP1 high expression group was even 30.25 months shorter than that of the low expression group (HR, 1.96; 95% CI, 1.291 to 2.974)"。30.25 个月的总生存差距在结直肠癌中极大，几乎必然含有分期混杂；若未校正分期，这个数字不能被读作 FUBP1 的独立预后价值。

### 置信区间与 P 值互相矛盾

`## 3.7.` 一节写 "The survival outcomes of patients with high FUBP1 expression in both KRAS wild‑type (HR, 2.369; 95%CI, 0.923 to 6.080; P = 0.013)"。95% 置信区间 0.923 至 6.080 跨过了 1，对应的双侧检验 p 值不可能小于 0.05，而文中写 0.013。同一段的 KRAS 突变组 "HR, 5.201; 95% CI, 1.612 to 16.78; P < 0.001" 则自洽。前一组数据要么置信区间算错，要么 p 值抄错，两者必居其一。这一处直接关系到"KRAS 野生型中高 FUBP1 也提示预后不良"这一结论能否成立——若 CI 为准，则该亚组（n = 10）的差异并不显著。

### 统计方法与资料类型不匹配

`## 2.15.` 只列了 t 检验与单因素方差分析，`## Fig. 4.` 与 `## Fig. 5.` 图注又多处写 "Pearson's correlation analysis"。但被相关的是免疫组化染色指数（0、1、2、3、4、6、8、9、12、16 这样的有序离散值），不是连续正态变量，用 Pearson 系数与 R² 会高估关联强度，Spearman 或 Kendall 更合适。同理，`## 2.6. Immunofluorescence staining` 写 "MOD values for different groups of tissues were compared using the Student's t‑test"，而图像定量通常需要非参数方法或混合模型处理视野内的聚集。同样的统计问题还有一处：`## 2.15.` 说 "For multiple groups, significant differences were determined using one‑way ANOVA"，但 Figure 3B、3C 的流式比例、Figure 5E 与 5F 的多个下游基因 mRNA，都是以"每个基因单独做一次 t 检验"呈现，图注写 "P values were determined by two‑tailed Student's t‑test"。十余个基因各做一次检验而不校正，假阳性概率成倍上升；而作者恰恰用这批基因中"只有 DVL1 显著"这一结果来支撑 DVL1 的特异性，校正之后这一结论是否仍成立，读者无法判断。

### 皮下瘤的剂量梯度与统计单位含混

`## 2.14.` 写每株细胞系每组 "n = 6"，接种细胞数依次为 1×10⁶、1×10⁵、1×10⁴、1×10³（分选后的双阳性细胞再降到 1×10²），共四个数量级。按此设计，每个数量级应各有 6 只鼠，四组即 24 只，而图注只写 "n = 6, per group"，未说明 6 指每个数量级还是每组总数。限稀成瘤的统计单位是"每个接种剂量的成瘤比例"，作者却用 t 检验比较瘤体积（Figure 4B、4D、4F），而致瘤频率的检验应使用 ELDA 或 Fisher 精确检验。文中虽在 `## 2.15.` 提到用 ELDA 计算致瘤细胞频率，但结果只以 Table S3–S6 呈现，正文没有给出频率值与置信区间。

### 无法核实（需补充材料）

89、143、54、75、52 五组数字的对应关系与重叠情况；高表达判定的最终阈值（SI ≥6、H‑Score ≥5 或 ≥6）；多因素 Cox 模型的协变量、事件数与随访时间；KRAS 亚组生存分析的 CI 与 p 值哪一个正确；CD133⁺ALDH1⁺ 与双阴性细胞在同一细胞系内的蛋白组比较；动物实验的随机化方法与测量盲法；各比较的效应量——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
