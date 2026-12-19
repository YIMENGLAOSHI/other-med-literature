# m6A 依赖的 IGF2BP3/MCM5/Notch 轴调控部分上皮-间质转化并促进肺腺癌转移（*Advanced Science*，2023）
证据基础：全文（*Advanced Science*，2023；DOI: 10.1002/advs.202206744，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **数据可得性声明与本文实际产生的数据完全错位（第三遍发现，最要害）**：声明写「The raw data and processed data of single-cell RNA-sequencing data and single-cell VDJ-sequencing data were deposited … GSE167036」「spatial transcriptomic data generated in this study … GSE190811」，而本文既没有做单细胞测序也没有做空间转录组（Figure 1E 的 scRNA-seq 来自公共数据）；本文真正产生的 METTL3 敲低 RNA-seq（GSE211425）反倒不在声明里。同一节还并列着「Source data are provided」与「not publicly available due to privacy or ethical restrictions」两条互相排斥的表述。

2. **免疫组化切点用 log-rank 扫描优化得出，与统计节声明的"按中位数分组"冲突（第一遍发现，最要害）**：方法写「Cutoff values … were chosen based on … the log-rank test with respect to overall survival. The optimal cutoff was identified as: the SI score ≥4」；统计节写「divided into two groups according to median value」。用生存结果选切点会系统性放大生存差异，而本文的三个队列又共同服务于同一个切点。

3. **临床相关性那一组百分比的分母对不上（第一遍与第三遍共同发现，重要）**：「In a cohort of 50 LUAD clinical samples, 81.8% and 96% … as compared to only 11.1% and 37.5%」，四个百分比反推的分母约为 11、25、9、8，合计超过 50；中间染色组的存在与处理未交代，且在如此小的期望频数下 Figure 7E 用 χ² 而非 Fisher 精确检验。这是"三者在临床标本中紧密相关"这一结论的唯一直接证据。

**可信度评级与判断**

评级：**高**。判断：**有条件可引用**。如需引用，只能这样写：该研究提出并多层面验证了 IGF2BP3 通过识别 MCM5 mRNA 3′UTR 的 m6A 位点（A2301/A2309）维持其稳定性、抬高 MCM5 蛋白，后者与 SIRT1 竞争结合 NICD1 的 TAD 结构域、维持 NICD1 乙酰化与稳定性，从而在肺腺癌中过激活 Notch1 并诱导部分上皮-间质转化；MCM5 或 IGF2BP3 缺失、m6A 位点突变均可削弱这些表型与转移。引用时不宜采用"促进转移"这一未经自发转移模型验证的概括，也不宜引用其预后切点与 99 例队列的生存数字。

**归属仅到院系/医院级**：本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**理由**：这篇文章的证据密度与自洽程度在同类 m6A 研究中属于上乘。它没有停在"reader 高表达、预后差"这一层，而是把链条一路推到"哪个转录本、哪个位点、哪个蛋白结构域、哪个酶"：用 METTL3 敲低 RNA-seq 与两套 MeRIP-seq 取交集得到 1137 个 m6A 修饰转录本，再与 IGF2BP3-RIP-seq 和 shIGF2BP3 RNA-seq 取交集得到 356 个 reader 靶标，再与已发表的 NICD1 互作蛋白质谱取交集锁定 MCM5——这个"四重交集"的筛选逻辑清晰且可复现；随后用 SELECT-qPCR 把位点定到 A2301/A2309，用位点突变、3′UTR 荧光素酶报告与 dCas13b-ALKBH5 定点去甲基化三套正交手段验证同一结论，再用 m6A 位点突变体做在体回补，最后用 SIRT1 的激动剂、抑制剂与截短体把"竞争性去乙酰化"这一步补圆。这条链上每一环都至少有两个独立手段互证，是本文最值得肯定的地方。拉低评级的不是实验设计，而是报告层面的几处硬伤：数据可得性声明指错了数据集、切点选择与统计声明冲突、临床相关性的分母不清。这些不改动主线结论，但会让试图复现或引用其临床数字的读者落空。

另需指出，全文没有测 IGF2BP3 与 MCM5 在转移灶与原发灶之间的配对比较（除 Figure 7 的临床标本之外），也没有测 m6A 修饰水平本身（MeRIP-qPCR 只做在细胞系上）；"m6A 依赖"这一前提在人体标本层面因此缺少直接支持，读者只能接受细胞系中的结论可以外推到患者。此外，临床队列与细胞实验之间缺少一层桥接（同一患者来源的类器官或 PDX），而作者的结论恰恰要从 A549、PC9 推到"metastatic LUAD"这一整体。

**无法核实清单**

- GSE167036 与 GSE190811 与本研究的实际关系；
- GSE211425 的样本信息与分析代码；
- 24 个 m6A 调控因子各自的 P 值与效应量；
- 两个数据集中"转移"的定义；
- 50 例队列中强/中/弱染色的实际例数与中间组的处理；
- Figure 7E 的完整四格表与所用检验；
- 99 例队列生存曲线所用的切点规则；
- 各公共队列的随访与删失处理；
- 人源生存分析的风险比与多变量模型（Table S4 不可见）；
- GSEA 的 FDR q 值；
- 多组比较的拆分方式与校正；
- 小鼠局部浸润率的检验方法；
- 增殖曲线与 transwell 是否加丝裂霉素 C；
- 纯化的 MCM5/SIRT1/NICD1 三元竞争实验；
- NICD1 乙酰化位点的质谱鉴定；
- IGF2BP3 上调的机制；
- 各来源样本的伦理备案与知情同意；
- dCas13b-ALKBH5 靶向 MCM5 的 gRNA 序列；
- 参考文献 12 已撤稿一事是否在正文注明。

**最关键的三条修改建议**

1. 更正数据可得性声明：删去 GSE167036 与 GSE190811（本文未产生这两类数据），把 GSE211425 写入声明并说明其样本与分组；删去"not publicly available due to privacy or ethical restrictions"这一与"Source data are provided"冲突的句子，改为"临床样本的去标识数据受伦理限制，可按合理要求向通讯作者申请"。
2. 锁定切点并重报生存分析：在方法中明确"中位数"或"预设 SI 阈值"为唯一规则，若坚持用最优切点，则必须在训练队列中确定、在独立验证队列中锁定后使用，并报告切点扫描的 P 值分布以显示选择带来的乐观偏倚；同时给出 99 例与公共队列的风险比、95% CI 与多变量模型（含分期、年龄、吸烟）。
3. 补两张关键表与一组对照：给出 Figure 7E 的完整列联表（强/中/弱染色各多少例、各有多少例高 MCM5 与高 NICD1）并改用 Fisher 精确检验；补增殖曲线与加丝裂霉素 C 的短时迁移实验，把"促进迁移与侵袭"与"促进增殖"分开；补纯化蛋白的三元竞争实验，把"竞争性抑制 SIRT1"从共沉淀层面提升到分子层面。

DeepSeek
