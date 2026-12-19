# 人瘙痒受体 MRGPRX1 的配体识别与 G 蛋白偶联（*Nature Communications*，2023）
证据基础：全文（*Nature Communications*，2023；DOI: 10.1038/s41467-023-40705-z）

## 结论汇总

**三条核心问题**

1. **三个结构里清晰度最高的那一个（2.7 Å Gq 复合物）是重复验证（第二遍发现，最要害）**：正文自陈"our BAM8-22-MRGPRX1-Gq complex structure did not show significant difference compared with recently published BAM8-22-MRGPRX1-Gq structure (PDB ID: 8DWC)"，所引即 [22] Liu 等 2023 年 Nature Chemical Biology 的 MRGPRX1 结构。摘要仍以"we report cryo-EM structures of the MRGPRX1-Gi1 and MRGPRX1-Gq trimers"笼统陈述三者，未标明其中两个 Gi1 复合物才是新增。真正的增量是 Gi1 复合物、CNF-Tx2 的结合模式与配套突变／偏向性数据。这一区分不是学术礼貌问题：后续文献在引用"MRGPRX1–Gq 结构"时若同时引 8DWC 与本文，读者会误认为存在两次独立验证；而对同一复合物的两次独立重构恰恰是评价构象可靠性的重要依据，本文既未把自己定位为验证性工作，也未与 8DWC 做逐界面的定量比较（仅有"no significant difference"一句）。

2. **配体口袋的结构解释建立在未量化的密度上，且 2×2 设计缺一格（第一遍发现，最要害）**：全局分辨率仅以 gold-standard FSC 0.143 报告为 2.7／2.8／3.0 Å，ResMap 图虽已生成，正文却没有任何局部数值；配体以"built ab initio in Coot"方式在浅口袋中从零建模，CNF-Tx2 的序列登记"could not be unambiguously assigned"，最终靠 200 ns 三次重复的 MD 与事后突变选择模式 1。同时缺少 CNF-Tx2–Gq 这一格，使"配体特异性"与"G 蛋白特异性"对构象的影响无法分离。

3. **"激活机制"以两个激活态受体之间的比较为依据，缺少非激活态（第二遍发现，重要）**：Fig. 4a 的参照是 CB1–Gi1（PDB 6N4B），同样是激活态；据此得出"the G6.48XP6.50F6.51G6.52X(2)F/W6.55 motif is essential for the inward tilting of the upper end of TM6 to induce receptor activation"。支撑证据是四组点突变致活性下降（G229R、P231E／P231D、F232A、G233R）与家族保守性——功能缺失与"TM6 内倾驱动激活"相容，但 TM6 内倾本身从未被直接观测。更严格的写法是把结构比较的结论限定为"MRGPRX1 的 TM6 上端相对 CB1 更靠内"，把机制判断留在假说层面，并说明该基序的保守性提示的是一种家族共性而非本受体特有的激活开关。

**可信度评级与判断**

评级：**高**。判断：**可引用**——可引用其 Gi1 复合物的整体构象、BAM8-22 的两层结合模式与 R20–E157／D177 盐桥、Y99／L160／L240 构成的疏水口袋、TM3–TM4 的"RF/RY"识别特征、以及 Gi1／Gq 界面差异的定性描述；不可引用"内源性配体 CNF-Tx2"这一表述，也不宜引用未经数值化的偏向性结论。

理由：作为结构工作，本文的完成度在同类中属于上乘。三个复合物的 EMDB 与 PDB 编号成对存档（EMD-36232／8JGF、EMD-36229／8JGB、EMD-36233／8JGG），定量图的 Source Data 逐图列出，读者可以完整复核密度与模型；方法与结果的组织清楚，样品制备（BRIL 融合、scFv16、mini-Gαs／Gq 嵌合）、数据处理（RELION 4.0、颗粒数逐级交代）与建模流程（SWISS-MODEL、Coot、Phenix real-space）都写得足以复现。功能验证不是点缀：二十余个受体突变体与十余个肽突变体逐一测定，报告了 n = 3、单因素方差分析加 Tukey 校正，并对每个图注给出具体 P 值，这在同类文献中并不常见。作者对不确定性的处理也有可取之处——明确写出 CNF-Tx2 密度"could not be unambiguously assigned"、ECL2 的 M161–W172 未建模、E12 与 K19 侧链无法确定归属，并给出模型选择的依据。扣分主要来自三点：把重复验证的 Gq 结构与新结构并列陈述；用激活态对激活态的比较讲述激活机制；以及没有任何局部分辨率和模型验证数值进入正文。另需说明一处本批判未能消除的不确定：CNF-Tx2 的序列登记在本文中始终带有条件（"more favored"），因此凡是引用该肽具体接触残基的后续研究，都应把它当作"当前最可能"而非"已确定"。同样地，本文对 Gi1 界面的描述（TM2、TM3、TM4、TM5、TM6 与 ICL2 共十八个残基）与对 Gq 界面的描述在细致程度上并不对称，引用时不宜把两者当作同等确定。归属为院系／教研室级，本批判只针对文本，不构成对任何个人学术水平的评价；文中所讨论的方法学问题，均指向报告层面的可改进之处。

**无法核实清单**

- 三个复合物在配体结合口袋、ECL2、ICL3 与 α5 螺旋处的局部分辨率：正文无，无法核实；
- map-model FSC、Ramachandran、rotamer、clashscore、EMRinger：正文未转述，无法核实；
- BAM8-22–Gq 被舍弃的两个 3D 类的性质：无法核实；
- CNF-Tx2 模式 1 与模式 2 的密度拟合相关系数与 MD 的定量稳定性指标：无法核实；
- 各突变体的表面表达（区别于总表达）：无法核实；
- CQ 与 CNF-Tx2 的偏向因子及置信区间：无法核实；
- 五组肽配体的来源、纯度与浓度校验：无法核实；
- BAM8-22-R20A 的溶解度数值与替换为 R20K 的影响：无法核实；
- PAMP-12–MRGPRX2 的 6.9 Å 与本文 12.8–17.9 Å 是否同一测量口径：无法核实；
- 是否存在整体动物或原代神经元验证、是否存在预印本或勘误：无法核实；
- MRGPRX1 与 MRGPRX2／X4 结构比较所用的 RMSD 与界面残基数：正文只给区间，无法核实；
- Fig. 1c 中 KCA–CB1 复合物的受体身份与其 15.2 Å 的测量口径：无法核实。

**最关键的三条修改建议**

1. 在正文补入局部分辨率与模型验证：给出三个复合物在配体口袋、ECL2、ICL3、α5 螺旋处的 ResMap 局部数值，以及 map-model FSC、Ramachandran、rotamer、clashscore；把 CNF-Tx2 两种模式的密度拟合相关系数与 MD 稳定性指标列表呈现。这一步直接决定"R17–E157／D177"这类接触是结构观测还是模型推断。
2. 明确区分新旧结构并重写摘要：在摘要与引言中写明 MRGPRX1–Gq 复合物已由 8DWC 报道、本文的增量是 Gi1 复合物、CNF-Tx2 结合模式与配对突变数据；同时补做或明确说明 CNF-Tx2–Gq 数据的缺失，使"配体 vs G 蛋白"的效应可分离。
3. 修正三处表述：把讨论首句的"the endogenous ligands BAM8-22 and CNF-Tx2"改为"the endogenous peptide BAM8-22 and the venom-derived peptide CNF-Tx2"；把"essential for the inward tilting ... to induce receptor activation"改为"该基序为激活所必需，其构象后果与 TM6 内倾一致"；把数据可得性中的"available from the corresponding authors upon request"改为指向已存档的 EMDB／PDB 编号与 Source Data。

DeepSeek
