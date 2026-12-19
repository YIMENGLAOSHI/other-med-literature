# PCGA：表型—细胞—基因关联分析综合网络服务器（*Nucleic Acids Research*，2022）
证据基础：全文（*Nucleic Acids Research*，2022；DOI: 10.1093/nar/gkac425，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 用"与已知生物学一致"作为验证标准，方法不可被证伪

全文的评估方式只有一句反复出现的话："Most of the associations are consistent with known biology"。从 Figure 4 的分类富集，到哮喘的 T 细胞、PTPN22 的免疫组织，每一处验证都是先取一个教科书写明的结论，再看工具是否给出同一答案。这种验证只能证明工具在已知案例上不出错，不能证明它在未知案例上正确；而工具的价值恰恰在未知案例。当结果与另一方法冲突时（FUMA 把气管内皮细胞排为 CAD 最显著细胞类型），正文用"Based on prior knowledge, endothelial cells of the heart may be more relevant to CAD"来裁决——裁决依据仍是先验知识，不是数据。由此得出的"suggesting that the PCGA framework is robust and reasonable"缺少一个可失败的检验：没有置换表型的零分布，没有对随机基因集运行同一流程，也没有在仿真数据上按已知驱动组织回收率评价。一个只在与常识一致的例子上被检查的方法，无论跑多少 GWAS，证据等级都停留在演示。

### 排除疾病样本，恰好排除了最该解释的细胞

样本过滤写明"from abnormal samples (cancer or other diseases) were removed"。这条规则在数据清洗上合理，在推断上却构成结构性盲区：参考图谱只含健康组织，而 DESE 问的是"GWAS 关联基因在哪些正常样本的细胞中高选择性表达"，答案必然落在正常组织已有的细胞类型上。凡是只在疾病状态出现或大量扩增的细胞状态——耗竭 T 细胞、疾病相关成纤维细胞、反应性星形胶质细胞——在参考图谱里根本没有对应条目，方法从一开始就不可能把它们选出来。这解释了 Table 2 的结果形态：动脉粥样硬化得到"成纤维细胞"，重性抑郁得到星形胶质细胞、小胶质细胞与少突胶质细胞，都是正常组织里就能找到的类别。对"哪些细胞参与了疾病"这一问题，本文能回答的是"哪些正常细胞类型表达了易感基因"，两者不是同一个命题。

### 丢弃效应方向之后，"驱动组织"只剩表达选择性

文章自陈假设："phenotype-associated genes (regardless of their directions) tend to be high-selectively expressed in driver tissues/cell types"，并在讨论中补一句"Although PCGA does not consider the direction of the associated genes, our analysis results show that it can accurately estimate the associated genes and tissue/cell types"。方向被丢弃，等于把"疾病中表达上调"与"疾病中表达下调"视为同一类证据：一个因功能缺失而致病的基因，与一个因过表达而致病的基因，在此得到相同的权重与相同的组织归属。对多数复杂疾病，这是不能忽略的简化——它使"驱动组织"实际含义退化为"易感基因恰好在此处选择性表达的组织"。文中对这一退化的后果没有任何量化，只用"结果准确"一句带过，而"准确"的判据仍是上文那套循环验证。

### 展示集是三个疾病、一个基因、一个哮喘，不是评测集

流程对 1,871 个 GWAS 全部运行过，但结果只呈现了 Figure 4 的一张总览热图、一个哮喘案例、一个 PTPN22 基因检索，以及 CAD、MDD、RA 三个疾病的对比。有多少表型返回了空的显著组织，有多少表型的首位组织明显不合理，正文一字未提。这类选择性呈现是工具类论文的常见偏倚：失败案例不会被写进结果节，而读者从"1,871 个 GWAS 的关联全景"这一措辞得到的印象是全部成功。同时，19 个表型类别是"manually classified"的，类别归属直接决定超几何检验落在哪个格子，一次手工归类错误就会把一个 P 值从显著移到不显著，而归类规则只在 Supplementary Table S2 里。

### "首次"与"综合"两个词各自的距离

讨论写"As far as we know, the association landscape is a resource for presenting phenome-associated cell types for the first time"，摘要与标题则用"comprehensive"。前者是优先权主张，文本内没有任何检索或对比来支撑，属于无法核实的一类；后者是完备性主张，而 INTRODUCTION 列举的 deTS、LDSC-SEG、RolyPoly 三个同类方法在全文从未被运行比较，唯一对照是 FUMA。仅与一个竞品比较，且该比较的相关性在 MDD 上只有 0.21，不足以支撑"comprehensive"。

### 结论边界

本文能支撑的是：一套把 GWAS 汇总统计与 bulk/scRNA-seq 参考图谱连接起来的可用服务，以及一个可检索的预计算资源，用于生成"某表型的易感基因可能在哪类细胞中高选择性表达"的假设。本文不能支撑的是：因果组织的认定、因果基因的认定、效应方向、疾病状态特异细胞类型的归属，以及任何以"准确率"表述的性能结论。引用时应把结论限定为假设生成工具，并注明其参考图谱仅含健康样本。

### 无法核实（需补充材料）

1,871 个 GWAS 的逐表型成功与失败分布；手工归类的 19 个表型类别与 12 类组织的对应表；置换检验或随机基因集对照的任何结果；对 deTS、LDSC-SEG、RolyPoly 的横向比较；"首次"主张所依据的检索范围；疾病样本被排除后对结果的具体影响评估。正文均未提供，本批判无法核实。

DeepSeek
