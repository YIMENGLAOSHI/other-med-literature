# 炎症细胞经 MMP9 加速颈动脉钙化：单细胞分析证据（*Frontiers in Cardiovascular Medicine*，2021）
证据基础：全文（*Frontiers in Cardiovascular Medicine*，2021；DOI: 10.3389/fcvm.2021.766613，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **讨论把一项从未做过的实验写成了自己的结果（第二遍发现，最要害）**：讨论原句"In our derived results, inhibition of MMP9 inhibited the conversion of VSMCs into macrophage-like cells, delayed bone and cartilage differentiation and affected the formation of atherosclerotic calcified core plaques"。全文没有 MMP9 抑制剂、没有 MMP9 敲低、没有 rescue，实验只有 RELA 敲除后测四个基因的表达。这一句恰好覆盖了机制链中唯一未做实验的一环（MMP9→表型转变）。与之配套的是结论段"The role of MMP9 in promoting atherosclerotic plaque calcification was validated based on the MESA database"——MESA 是血清指标的横断面关联，不能"验证"促进钙化的作用。

2. **证据链的每一环都在不同系统里，且没有钙化终点（第二遍发现，最要害）**：单细胞来自 3 名患者的颈动脉斑块（6 个样本，横断面）；上游转录因子由 TRRUST 数据库查得而非由数据推断；体外为 hESC 来源 VSMC 加 TNFα，测的是 RELA、MMP9、BMP2、LGALS3 四个转录本，没有钙沉积定量（无茜素红、无钙含量、无 ALP 活性）；人群为 999 人的血清 MMP9 与冠状动脉 Agatston 评分。四个系统互不相同，没有任何一个同时测量"MMP9 变化"与"钙化变化"。标题中的"Accelerated"需要速率，而全文没有时间维度。

3. **数字层面有三类可核对的硬伤（第一遍与第三遍共同发现，重要）**：20 个簇中簇 14、18、19 从未被命名，已命名簇的细胞数相加为 43,861，而质控后保留 45,010，1,149 个细胞无声退出；VSMC 验证实验称"8 data"，编号列出 8 个但 GSM3175352 重复、GSM3175353 缺席，去重后 7 个，四组平摊每组不足 2 个重复，Figure 4 却给出 `**`/`***`；Table 1 中"97 (0.97%)"（实为 9.7%）与"only 0.72%"（实为 7.2%）两处百分数与自己的分母差一个数量级，BMI 与 CRP 分组各比 999 少 1 人。

**可信度评级与判断**

评级：**低**。判断：**不建议引用其因果与"加速"结论**。如需引用，只能这样写："该研究基于 3 例颈动脉内膜切除标本的公共单细胞数据（GSE159677），报告钙化核心中一个同时表达平滑肌与巨噬细胞标记的细胞簇比例升高并高表达 MMP9、SPP1、LGALS3；在 hESC 来源 VSMC 中敲除 RELA 可减弱 TNFα 诱导的 MMP9、BMP2、LGALS3 上升。该结果为假设性关联，未做 MMP9 功能干预，未测钙沉积，人群部分为血清 MMP9 与冠状动脉钙化的横断面关联。"

理由：可取之处是具体而非空泛的。公共数据的使用是透明的（给了 GSE159677 与 8 个 GSM 编号），软件版本逐一列出，簇 7 的三基因共表达（MMP9、SPP1、LGALS3）与 PPI 网络描述提供了可检验的候选；RELA 敲除实验虽然重复数不足，但方向与预期一致，且用的是独立的公共数据集而非自有样本，至少排除了"同一批数据自我验证"的问题；作者在局限性中明确写了"an animal model … has not been used"与"a causal relationship could not be demonstrated"。此外，把颈动脉斑块的细胞图谱与人群血清指标并置，本身是一个有价值的研究思路，说明作者在寻找跨层次的证据，而不是停留在单一数据源。但这些不足以把评级提到中：标题与结论使用了实验设计无法支撑的因果与速率语言，讨论中出现了一句无对应实验的结果陈述，核心表型簇缺双细胞过滤这一必排的竞争解释，而决定 20 个簇的聚类分辨率参数从未披露。对一个以机制主张为核心的文章，这几项叠加使结论不可复现、也不可复核。

还要说明为什么不定为"中"。通常把此类研究评为中的理由，是数据可复用、结论已带限定语；本文的限定语只出现在局限性一段，而标题、摘要与结论三处都用了因果与速率表述，读者最先读到的部分恰恰是最越界的部分。加之讨论中出现了一句没有实验支撑的"our derived results"，这不是语气问题而是事实陈述问题：后续综述很可能把它当作一项已完成的干预实验来引用。把评级压到低，保护的是引用行为，不是对该团队能力的判断。若按下列三条修订——尤其是补做 MMP9 干预、并删去"accelerated""progression""validated"三个词——簇 7 与 RELA–MMP9 这条轴仍是有意义的候选假说。

**无法核实清单**

- 簇 14、18、19 的细胞数与剔除理由（1,149 个细胞的去向）；
- Seurat 的聚类分辨率参数与 FindClusters 的其余设置；
- 双细胞率评估（无 Scrublet/DoubletFinder 记录）；
- VSMC 验证实验每组的真实 n 与 DESeq2 检验类型；
- Figure 2E 的纵轴定义与是否做过比例差异的统计检验；
- Table 1 各变量所用检验与是否做过正态性检验；
- Table 1 的离散度是 SD 还是 SEM；
- MESA 中是否存在颈动脉影像或随访数据；
- 本研究使用人颈动脉组织的伦理批号与知情同意形式；
- 资助号 8201101103 的位数与其余基金号不一致，需核对；
- 簇 7 的 2,722 个细胞在 AC 与 PA 中各自的数量（Figure 2D 只给比例，未给数值）；
- Figure 5 四格与 Table 1 是否同一批 999 人，各格样本数未逐一标注。

**最关键的三条修改建议**

1. 删除或改写讨论中"In our derived results, inhibition of MMP9 inhibited…"一句：若要保留这条推断，必须补做 MMP9 抑制（药物或 shRNA）并观察 LGALS3、BMP2 与钙沉积；若不补，改为"文献报道 MMP9 抑制可减弱……，本研究未直接检验"，并在讨论中把该段与自有数据明确分开。
2. 补足单细胞部分的必需方法与统计：报告聚类分辨率、双细胞过滤结果、簇 14/18/19 的处理；对 AC 与 PA 的比例差异做配对检验并给出置信区间；在图注中写明每组 n、检验名称与误差定义。
3. 重做体外与人群两端的表述：体外补钙沉积定量（茜素红或钙含量）后再使用"calcification"；人群部分删去"progression"与"validated"，改为"横断面关联"，并把 OR 表达为每 SD 或每 100 单位；标题中的"Accelerated"改为"Associated with"。

DeepSeek
