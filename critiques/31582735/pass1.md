# PEDF 在肝细胞癌发展中胞内与胞外的相反功能（*Cell Death & Disease*，2019）
证据基础：全文（*Cell Death & Disease*，2019；10:742；DOI: 10.1038/s41419-019-1976-4）

## 第一遍：研究方法与统计

### 无法特异性区分胞内 PEDF 与胞外 PEDF 的功能

作者的核心论断是"intracellular PEDF mediates pro-tumor activity while extracellular PEDF inhibits angiogenesis"，但方法学上无法做到真正的胞内/胞外分离。Methods 提到用了全长 PEDF 过表达、mPEDF（突变体？）过表达，但没有说明 mPEDF 的突变位点——如果是分泌信号肽缺失的 N 端突变，那它应该只存在于胞内、不会被分泌。但正文没有验证：全长 PEDF 过表达后细胞培养基中能检测到 PEDF（证明分泌），那胞内过表达 mPEDF 后，是否真的只在胞内积累、培养基中没有？没有用 ELISA 或 Western blot 做亚细胞分馏（细胞质 vs 细胞核 vs 培养基）来验证，读者无法确认胞内/胞外分离是否成功。

更关键的问题：PEDF 是经典的分泌蛋白（Serpin 超家族），它的胞内形式是新生多肽在内质网/高尔基体中的合成中间体，生理状态下不会大量积累在胞浆。让胞内 PEDF 大量积累（通过 mPEDF 突变体）是否本身就是一种非生理的人工操作？这种人为的胞内 PEDF 积累是否能代表肝癌细胞中真实存在的胞内 PEDF 功能？

### AMPK 泛素化降解的 E3 连接酶未鉴定

摘要写"intracellular PEDF led to the accumulation of FFA and eventually promoted HCC cell growth by inhibiting the activation of AMPK via ubiquitin–proteasome-mediated degradation"——但正文只展示了：（1）PEDF 过表达后 AMPK 激活（pAMPK/AMPK 降低）；（2）加了 MG132（蛋白酶体抑制剂）后 AMPK 恢复；（3）PEDF 过表达后 AMPK 的半衰期缩短（CHX chase）。作者没有做 Co-IP 验证 PEDF 与 AMPK 的直接结合，也没有鉴定负责 AMPK 泛素化的 E3 连接酶（已知能泛素化 AMPK 的 E3 有 MDM2、TRIM63、Nrdp1 等），更没有做体外泛素化实验。

"ubiquitin–proteasome-mediated degradation"这个归因缺少核心环节的直接证据。

### 动物实验只用了一种细胞系的 xenograft，且只测了终末期肿瘤生长

Methods 写"full-length PEDF exhibited equalizing effects on tumor growth activation and tumor angiogenesis inhibition in the late stage of HCC progression"——这里"equalizing effects"的意思是胞内促肿瘤和胞外抑血管两种相反效应相互抵消。但动物实验只有一组 HepG2 或 BEL-7402 xenograft（正文在动物实验部分没有明确说是哪个细胞系），且只在终点（移植后多少天？正文没写）测量了肿瘤重量和 CD31 染色。

"late stage"的定义是什么？动物实验从接种到测量持续了多久？如果只测了终点肿瘤大小，无法观察到不同时间点的生长曲线变化，也就无法支撑"胞内 vs 胞外在早期和晚期作用不同"这种时序性结论。

### 74 例患者样本中 PEDF 表达与预后无关联，作者未解释矛盾

摘要开头就说"PEDF had no association with patients' prognosis, although PEDF was highly expressed and inhibited angiogenesis in HCC tumor tissues"——这是本文要解释的"paradox"（矛盾）。作者的解释是"胞内促肿瘤 vs 胞外抑血管相互抵消"。但如果真的是这样，那应该在组织层面看到：（1）胞内 PEDF 高的患者预后差；（2）胞外 PEDF（血浆 PEDF）高的患者预后好；（3）两者同时高时预后居中。

但正文只做了组织总 PEDF 的 IHC 染色和 Kaplan-Meier 曲线，没有区分胞内 vs 胞外 PEDF 的 IHC 模式（例如在癌巢 vs 血管内皮中的表达），也没有测血浆 PEDF 水平。没有这些分层数据，"抵消"这个解释只是假说，不是证据。

### TCGA 分析只用了 50 对癌/癌旁配对样本

Methods 写"Fifty pairs of HCC patients were collected and were used for analyzing gene expression difference of tumors and adjacent tissues"——这是 TCGA 中的 50 例，正文没有说清楚是自己从 TCGA 抽取的还是用的公共数据库已发表的数据。50 对样本量偏小，做基因差异表达分析时 I 类错误可能偏高。作者用了什么统计方法（DESeq2？edgeR？）、校正了什么混杂因素、阈值是多少（|log2FC|≥1？FDR≤0.05？），正文都没说。

### 统计方法的具体参数缺失

Methods 写Kaplan-Meier 用"univariate analysis"，但没有说明：（1）PEDF 表达的高低分组用的是什么阈值（中位数？四分位？最佳分割点？）；（2）随访时间多长？中位随访多久；（3）Cox 比例风险模型是否检验了比例假设。对于 74 例样本，K-M 曲线的中位生存时间估计很不稳定。

### 无法核实（需补充材料）

mPEDF 突变体的具体突变位点与结构设计；亚细胞分馏（胞质/胞核/培养基）验证 PEDF 的真实定位；AMPK 泛素化的 E3 连接酶鉴定与 Co-IP 验证；动物实验中晚期的具体时间点；患者样本中胞内 vs 胞外 PEDF 的 IHC 分层；TCGA 分析的完整参数；Kaplan-Meier 分析的详细设置——正文均未提供，本批判无法核实。

DeepSeek
