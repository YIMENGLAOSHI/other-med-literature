# 全表观基因组分析识别出痴呆风险的 DNA 甲基化特征（*Alzheimer's & dementia*，2020）
证据基础：全文（*Alzheimer's & dementia*，2020；DOI: 10.1002/dad2.12078，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **AD 遗传风险评分的 68 个位点里 67 个落在构成评分的 26 个 SNP 附近，测到的是 mQTL 而不是"痴呆风险的甲基化签名"（第一遍发现，最要害）**：结果段写"Sixty‐one of the 68 meta‐DMPs were located within 18 of the 26 genome-wide association study (GWAS) loci used to produce the GRS, with six of the remaining seven being located within 30 kb of one"；meQTL 分析在 49 个可测位点里"48 were associated in cis but not trans"；四个 CpG 位点自带 SNP 的位点中三个显示"potential SNP effect"，且与 GRS 内最近 SNP 的 D' 为 1、1 与 0.64。GRS 是 26 个位点剂量的加权和，把它当暴露回归甲基化，最简约的解释就是"这些 SNP 是 mQTL"。扣掉这一层之后只剩 cg14354618 一个 trans 信号，而它落在一个与帕金森病相关的区域，与 AD 的联系是背景推测。

2. **CAIDE1 的 227 个位点在调整 BMI 后只剩 11 个，这条"痴呆风险签名"的主体是体重指数签名（第一遍发现）**：`Sensitivity analyses` 写"Co‐varying for BMI resulted in only 11 of the original 227 meta‐DMPs remaining significant"，而调整收缩压、总胆固醇、教育年限后分别还剩 94、190、221 个。Table 3 的前列位点（cg06690548/SLC7A11、cg11024682/SREBF1、cg00574958 与 cg05325763/CPT1A、cg06500161 与 cg16740586/ABCG1、cg19693031/TXNIP）是既往 BMI 与血脂 EWAS 的常客。作者在讨论里承认了这一点（"Our analyses revealed BMI to be the primary driver"），但摘要与结论仍以"two dementia risk scores were associated with differential methylation"开头。

3. **全篇没有一例痴呆结局，暴露是四套风险评分，而其中最接近"痴呆"的家族史是阴性（第二遍发现）**：设计明确写"in AD‐free participants"，家族史的最小 meta P 是 1.15×10⁻⁶、DMR 校正 P 为 0.439，Li 与 Reitz 两个晚发评分同样阴性。讨论把三个阴性一律归为功效不足，但家族史是全队列可得的二分类变量，样本量最大，用它来解释阴性最不成立。四个阳性/阴性的组合被写成"有的表型有信号、有的没有"，而真正的共同点是：有信号的暴露（GRS、CAIDE1/2）都与遗传变异或 BMI 高度耦合，与痴呆本身最接近的家族史反而没有信号。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**。如需引用，只能这样写："在 Generation Scotland 两批全血 EPIC 甲基化样本（质控后 5087 与 4450 人，均为无痴呆参与者）中，AD 遗传风险评分（26 个位点）与 68 个甲基化位点相关，其中 67 个位于构成评分的 GWAS 位点 30 kb 以内，meQTL 分析支持这些关联可由 cis 遗传变异解释；CAIDE1 评分与 227 个位点相关，但调整 BMI 后仅 11 个仍显著；家族史与两个晚发风险评分未见关联。该研究提供的是'风险评分（主要是其遗传与 BMI 成分）与血液甲基化的关联图谱'，不构成痴呆本身的甲基化特征或预测能力的证据。"

理由：先把做对的部分说清楚。样本规模在这个领域确实是第一梯队：两批独立甲基化数据、质控后 5087 与 4450 人、772,453 个位点、六组表型的发现—复现—meta 全流程。多重校正分层明确（EWAS 3.6×10⁻⁸、meQTL 5×10⁻⁸/49、GWAS catalog 0.05/3980、EWAS catalog 0.05/151、GO 22750、KEGG 337），每一层都写了分母，这在同类论文里不常见。DMR 分析（dmrff，2 至 30 个位点、方向一致、间距 ≤500 bp）补足了单个 CpG 检验的不足，18 个 GRS 相关 DMR 与 57 个 CAIDE1 相关 DMR 都给了区间与最显著区域的位置。

最值得肯定的是三处自我限制。第一，调整 BMI 的敏感性分析直接给出了 11/227 这个不利的数字，并且写进了讨论的第一层结论。第二，对酒精这一支做了双重排除（自报饮酒与多表观遗传酒精评分分别入模，效应估计相关 r = 0.948 与 0.993，剩余 166 与 191 个位点）。第三，BIN1 那一段明确写"none of the identified sites directly replicated those identified by previous studies"，并把 31 bp 的邻近关系与一个非编码 RNA 的假设交给未来研究，用词是"This hypothesis should be assessed by future studies"。这种克制在遗传流行病学的血液 EWAS 里并不常见。

压住评级的是三处解释的越界。第一处是把 mQTL 效应当作"痴呆遗传风险的甲基化特征"，这一步在因果图上是反的。第二处是把 BMI 驱动的结果称为"痴呆风险评分签名"，虽然正文承认，摘要没有同步。第三处是把三个阴性归为功效问题，而家族史阴性的样本量恰恰最大。这三处都不需要重做实验即可修补——把标题与摘要的落点从"dementia risk"移到"risk scores and their genetic/BMI components"，删掉或改写 cg14354618 的 AD 位点推测，对家族史的阴性给出一个非功效的解释——但修补之后，本文的定位会从"痴呆的甲基化机制"变成"已知代谢与遗传信号的又一次大规模重现"。

还有两点需要给使用者标出。其一，发现集与复现集的模型不同构：发现集把细胞比例与批次作为"pre-corrected"从结局扣掉，复现集把它们放进协变量，且发现集没有列出细胞类型。在这样一个 97% 复现率的样本里，两套模型测的是否同一个量，文中没有比较。其二，两处关键论证依赖"unpublished data, Clarke et al."（最显著 CpG 也是酒精 EWAS 最显著 CpG；5599 个酒精位点中 49 个与 CAIDE1 重叠，P < 2×10⁻¹⁶），读者无法核对。

**无法核实清单**

- 发现集的亲缘校正方法与有效样本量；
- 两批样本各自的细胞类型集合与参考面板；
- 777,193、773,860 与 772,453 三个位点数的交集规则；
- 六组表型之间是否有族错误率控制；
- Table S3 的人口学特征（正文完全没有）；
- CAIDE1 的分布是否落在 39–64 岁的适用窗口内；
- BMI 调整后仍显著的 11 个位点清单；
- Li 与 Reitz 评分的实际样本量；
- 家族史阳性的比例与家族史与 GRS 的一致性；
- cg14354618 的 trans 信号是否在独立样本中复现；
- 任何预测性能指标（AUC、校准）；
- "unpublished data, Clarke et al." 的方法与位点名单；
- 数据可得性、资助与致谢信息（本文文本中缺失）；
- 是否存在预印本、勘误或版本更新。

**最关键的三条修改建议**

1. 把 GRS 那一节重新定位：既然 67/68 个位点在 GRS 位点的 30 kb 内、48/49 个可测位点为 cis meQTL，就应当把该结果表述为"构成 AD GRS 的位点上存在 cis 甲基化 QTL，其加权和与甲基化相关"，并在摘要中删去"AD genetic risk ... associated with differential methylation"这一强表述；cg14354618 的帕金森病区域推测应作为假设单列，不与 68 个位点混在一起讲。

2. 让摘要与正文的归因一致：在摘要 `Results` 中直接写出"co‐varying for BMI left 11 of 227 CAIDE1‐associated sites significant"，把"两个痴呆风险评分与甲基化相关"改为"CAIDE1 评分（主要是其 BMI 成分）与甲基化相关"；同时给家族史的阴性结果一个非功效的解释（例如家族史与 GRS 的一致性低、家族史测量的可靠性），而不是统一归为样本量。

3. 补齐可复现性三件套：加一张参与者流程图（24,000 → 5190/4583 → 5087/4450 → 各评分分析集）与一张人口学表；在方法中写清发现集与复现集的预处理为何不同构、两批的位点交集如何取；补上数据可得性声明与资助声明，并把"unpublished data, Clarke et al."的酒精 EWAS 至少以补充表形式给出位点名单与模型。

DeepSeek
