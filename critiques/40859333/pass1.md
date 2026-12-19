# 甜菜碱代谢受损促进 Th17 分化介导甲基苯丙胺诱导的抑郁样行为（*Journal of Neuroinflammation*，2025）
证据基础：全文（*Journal of Neuroinflammation*，2025；DOI: 10.1186/s12974-025-03532-1）

## 第一遍：研究方法与统计

### 实验动物全部为雄性小鼠，性别偏差无法外推至临床

全文所有动物实验均使用 C57BL/6J 雄性小鼠（"10–12-week-old male C57BL/6J mice"）。METH-induced depression 的临床研究中，男女在 METH 使用模式、合并药物使用、精神共病率和炎症反应方面均存在显著差异——多项研究报告 METH 使用障碍在男性患病率上高于女性，但女性更容易在较小剂量下出现抑郁和焦虑症状。Th17 细胞的分化和功能同样存在性别二态性（女性 Th17 比例通常高于男性，与雌激素调节相关）。使用单一雄性小鼠模型得出的"Th17/IL-17A 介导 METH 抑郁"结论，在性别维度上完全无法外推至女性人群。文中没有做任何性别敏感性分析，也没有在 Discussion 里讨论性别偏差这一重要局限。

### METH 诱导模型的剂量和体温条件与临床使用模式的匹配性

METH 给药方案为"repeated intraperitoneal METH injections (3 × 3 mg/kg, 1 h apart) under high ambient temperatures (28°C)"。这个剂量（9 mg/kg total）是比较高的急性剂量，加上 28°C 高温，是经典的"binge METH neurotoxicity"诱导方案——确实能引发体温升高和 stereotypic behavior（Fig. 1B 显示 core body temperature 从 37°C 升至 ~39°C）。但"临床 binge use"并不一定意味着 9 mg/kg 的急性剂量，人类 METH 使用者的剂量通常在 0.05–0.5 mg/kg 之间（静脉注射），且体温升高更多是 METH 的继发效应而非 28°C 外环境强制。文中没有讨论这只模型中的 IL-17A 升高是否也发生在低剂量、非高温的 METH 暴露下——而后者更能代表多数临床使用场景。

### RNA-seq 的重复数未明确报告

方法学部分对 bulk RNA sequencing 的描述写"RNA was extracted and sequenced to identify differentially expressed genes"，但全文没有报告 RNA-seq 使用了多少个独立样本（每个条件 n 是多少？生物学重复还是技术重复？）。Fig. 2D 的 volcano plot 显示 404 个差异表达基因，但没有 n 值，没有给出 DESeq2 或 edgeR 的具体参数，也没有报告 sequencing depth 和 mapping rate。对于这篇论文的核心发现之一——"KEGG 富集显示 IL-17 signaling pathway 是 top changed pathway"——读者无法判断这个富集的统计显著性是否建立在足够的生物学重复之上。

### 甜菜碱代谢检测的方法学描述不充分

文中称"METH exposure disrupted betaine metabolism, as evidenced by reduced betaine levels in the spleen"并引用了 metabolomics 数据。但方法学部分只写"Splenic metabolomics analysis was performed using LC-MS"，没有报告：使用的是什么 LC-MS 平台？正离子模式还是负离子模式？甜菜碱的 identification 依据是标准品比对还是 exact mass + MS/MS fragmentation？betaine 的定量是相对于什么内标？代谢组学有多少个生物学重复？"reduced betaine levels"是相对定量下降了多少倍？这些关键细节的缺失使得甜菜碱代谢受损这一关键观察（也是全文标题的核心）无法独立验证。

### Th17 细胞分化的体外诱导实验缺少关键控制

文中做了"METH 处理的 CD4+ T cells 在 Th17 诱导条件下分化增加"的体外实验，但没有报告：Th17 诱导条件的具体组成（IL-6、TGF-β、IL-23 的浓度？是否用了 anti-IFN-γ 和 anti-IL-4 neutralizing antibody？）；METH 处理的剂量和时间（直接加在 Th17 诱导培养基里？还是预先处理 CD4+ T cells？）；是否做了 dose-response 和 time-course；以及最关键的——METH 对 CD4+ T cells 的直接影响是否独立于体内其他细胞（如 dendritic cells、macrophages）的细胞因子变化？如果 METH 同时影响 DCs 和 CD4+ T cells，那么体内观察到的 Th17 升高可能是 DCs 的 IL-6 分泌增加导致的，而非 CD4+ T cells 内在的代谢变化。

### 无法核实（需补充材料）

RNA-seq 和 metabolomics 的独立生物学重复数；DESeq2 的具体参数和差异基因的 adjusted p-value 分布；甜菜碱 LC-MS 的 identification 和 quantification 方法；Th17 体外诱导条件的具体组成；所有动物实验的 n 值和重复次数；Rag1-/-、CD4 depletion 抗体实验、adoptive transfer 实验的每组样本量；IL-17RA blocking antibody 实验的每组样本量和抗体剂量——这些决定核心发现能否被独立验证的关键信息，正文均未充分提供，本批判无法核实。

DeepSeek
