# 未选择中国肺癌患者致癌驱动基因胚系突变图谱（*Frontiers in Oncology*，2021）
证据基础：全文（*Frontiers in Oncology*，2021；DOI: 10.3389/fonc.2021.647598，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### "首次"这一定语被本文自己引用的文献否掉

`## Discussion` 开头写"To the best of our knowledge, this is the first study to systemically explore oncogenic germline mutations in sporadic lung cancers"，`## Conclusion` 又写"this is the first study to systemically characterize the germline mutation in oncogenic driver genes"。同一段随后引用第 15 号文献——Lu 等在 12,833 例中国肺癌患者中分析 EGFR 与 ERBB2 胚系突变，并给出 0.11% 与 0.01% 的患病率；第 10 号文献（Tian 等）标题即为"Spectrum of Pathogenic Germline Mutations in Chinese Lung Cancer Patients through Next-Generation Sequencing"。EGFR 本身就是本文八基因之一，因此"系统刻画驱动基因胚系突变"这一表述在事实层面已被先行研究覆盖。本文真正新增的是 MET、RET、ALK、ROS1、BRAF 五个基因与"未选择"这一取样方式，这是有价值的增量，但用"首次"框住整篇文章，会让读者以为该领域此前空白，从而高估其证据地位。

### 这个 0.03% 不是肺癌人群的胚系突变率

摘要写"Seven different LP/P variants in EGFR, MET, or RET were identified in 0.03% of lung cancer patients (n = 14)"。分母 36,813 是一组在 2016 年 1 月至 2020 年 2 月间为"治疗选择与基因检测"送检的商业检测样本，Table 1 显示 64.6% 为 IIIB–IV 期、67.8% 为腺癌，同时又有 25.2% 的小细胞肺癌——后者通常不做八基因驱动 panel，这个构成比本身就提示送检菜单与转诊习惯在塑造队列。这类便利样本无法代表中国肺癌总体，更无法代表"未选择"。此外，panel 只覆盖八个基因，任何"胚系致病突变率"都只是下限；而 VUS 的 0.3% 完全由两个人为阈值（复发 ≥3 例、人群频率 ≤0.01%）决定，换一个阈值这个数就会变。把它写成患病率，等于把检测策略的参数当成了生物学常数。

### VUS 的"致病性"是用纳入标准自证的

`## Germline Mutations Also Occurred Somatically` 一节写"seven VUS were also found somatically mutated in patients, including MET exon17 p.R1148Q and exon21 p.R1336Q, ROS1 exon36 p. R1948C, BRAF exon13 p.M564V, ALK exon23 p.L1198I, ERBB2 exon21 p.E874K, and EGFR exon22 p.V897A, suggesting their pathogenicity in tumorigenesis."支撑这句话的全部证据是：一个在胚系中至少出现 3 次（这是纳入标准）的变异，又在体细胞列表中出现了 1 到 4 次。这是循环论证——变异之所以被选进来，正因为它在同一队列里反复出现；那么它在该队列的体细胞测序中再次出现，只是同一频率事实的第二次呈现，与致病性无关。Table 3 中 ROS1 p.R1948C 胚系 8 例、体细胞 2 例，BRAF p.M564V 胚系 9 例、体细胞 1 例，恰恰说明体细胞出现次数远少于胚系，方向上并不支持"该变异驱动肿瘤"。真正能支持致病性的证据——功能实验、家系共分离、东亚人群病例对照频率、gnomAD 约束指标——一项都没有。

### 胚系与体细胞共存被读成"肿瘤由 EGFR 驱动"

摘要与 Discussion 反复强调"Of the 10 patients with EGFR LP/P germline mutation, 70% also acquired somatic EGFR driver mutation exon21 p.L858R or exon19 deletion at baseline"，并据此写"The observation suggests that the tumorigenesis in patients with germline oncogenic mutation is more likely to be driven by EGFR mutation"。这句话把先后关系说反了：胚系变异是全身每个细胞都携带的第一次打击，体细胞 EGFR 突变是随后在肿瘤中出现的第二次打击，两者的共存正是二次打击模型的教科书式表现，其含义应当是"胚系变异提供了易感背景"，而不是"肿瘤由体细胞突变驱动"。更要紧的是，本文没有任何肿瘤纯度、等位频率分层或克隆结构数据，无法排除体细胞列表被胚系读段污染——尤其当一个患者的胚系变异与体细胞变异落在同一基因时，10% 的等位频率门槛不足以区分二者。

### 三个 RET 携带者撑不起"独特机制"

Discussion 写"RET germline mutation carriers displayed distinct baseline somatic profiles of rare EGFR mutation or KRAS exon2 p.G12C, which might indicate distinctive mechanisms underlying tumorigenesis in RET–mutant patients"。Table 2 显示这"组"人共三名：P11 携带 EGFR exon20 p.V774M 与 exon21 p.L858M，P12 携带 KRAS exon2 p.G12C，P13 无驱动突变。三个人三种情况，其中一人还是驱动阴性，谈不上"独特的基线谱"。以个位数观察提出机制假说本身可以接受，但这里用的是"distinctive mechanisms"这样的确定性措辞，且没有与 EGFR 携带者做任何统计对比，读者会把假说误读为发现。

### 两个阴性结果被同时当作"样本量不足"和"支持证据"

`## The Association of Mutation Status With Clinical Characteristics` 报告 LP/P 携带者年龄 56.5 与 55.5 对 64.0，P=0.11 与 0.19；随后写"most likely attributable to the small number of germline mutation carriers"。Discussion 又写"although the numeric value of median onset age of germline oncogenic mutation-carriers was younger than that of non-carriers (55.5 years vs. 64 years), we did not observe a significant association (p = 0.19), most likely due to the small number of germline oncogenic mutation carriers"，紧接着却写"which might in part suggest the role of these germline oncogenic mutations in tumorigenesis"。同一个 P=0.19，前一句用来解释为什么没看到差异，后一句用来支持"这些突变参与肿瘤发生"。统计学上，把握度不足的阴性结果既不能证明无差异，也不能证明有趋势，只能报告效应量与置信区间；本文两者都没有，却把阴性结果当作双向可用的论据。

### 全文没有吸烟变量，而这正是最主要的混杂

`## Introduction` 明确把"tobacco exposure and air pollution"列为肺癌的主要病因，并把本文的立足点设为"inherited factors are also involved"。此后全文再未出现任何吸烟相关变量：Table 1 只有年龄、性别、组织学、分期；Table 2 只有性别、年龄、组织学、分期、变异与体细胞改变。对于胚系易感性研究，吸烟是必须调整或至少分层报告的环境暴露，否则携带者与非携带者之间的任何年龄差异都无法归因于遗传。同样缺失的还有家族史——正文写"Patients were unselected for age or personal and family history of cancers"，但并未说明家族史是否被采集过，若根本没有采集，"未选择"这一说法就把"未测量"包装成了"无差异"。

### 临床获益的段落是文献综述，不是本文结果

Discussion 用一整段引述 Lu 等报告的 afatinib 治疗胚系 p.L844V 患者、无进展生存 13 个月，以及 Tibaldi 等报告的胚系 p.T790M 患者对 gefitinib 部分缓解、无进展生存 45 个月，随后写"The predictive and prognostic values of the oncogenic germline mutations identified in our study merit systemic investigation in the future"。本文没有任何随访、治疗记录或结局数据，`## Study Design and Patients' Information` 甚至明确写"Results obtained in this study were considered research and were not returned to study participants or their clinicians for decision making"。既然结果未进入临床决策，就不可能观察干预与结局。摘要结论"might also provide potential clinical implications for lung cancer management"因此没有本文数据支撑，只能算推测。

### 8.1% 性别缺失与 13.1% 分期缺失被当作分组变量

Table 1 中性别"Unknown"为 2,993（8.1%）、分期"Unknown"为 4,835（13.1%），携带者中分别为 8（6.1%）与 7（5.3%）。这两列缺失没有做任何处理，也没有敏感性分析，而是直接作为分类水平进入 Fisher 检验。后果在分期上尤其明显：Table 1 给出的 P=0.029 是全文唯一显著的表型差异，但 I–IIIA 比例为 22.3% 对 25.2%、IIIB–IV 为 64.6% 对 69.5%，差异幅度很小，真正拉开距离的是"Unknown"（13.1% 对 5.3%）。换言之，这个显著性主要由缺失率造成，而不是由分期分布造成。正文却把它写成"no significant difference compared with the whole cohort except for the clinical stage"，把一个数据完整性差异解读成了临床特征差异。

### 无法核实（需补充材料）

送检原因（初诊、复发、耐药后）与是否重复送检同一患者，决定 36,813 是否为独立个体；是否纳入多原发或重复样本；携带者的随访时间与治疗线数，决定"临床意义"能否被任何结局验证；家族史与吸烟史的采集情况；八基因 panel 的具体覆盖范围与激酶结构域定义，决定 VUS 的纳入边界；是否存在与商业检测机构的委托关系。以上均未在正文披露，无法核实。

DeepSeek
