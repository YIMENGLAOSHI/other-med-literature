# TMEM166 负向调控未折叠蛋白反应，影响肝癌细胞生长与索拉非尼耐药（Cell Death & Disease，2025）
证据基础：全文（Cell Death & Disease，2025；DOI: 10.1038/s41419-025-08176-w）

## 第二遍：证据强度与结论边界

### 临床相关性是"组织层面"的，不是"细胞层面"的
摘要写 "TMEM166 expression was negatively correlated with the activities of UPR-related transcriptional factors ... in the cells"。这句话的支撑是 Fig. 1E 与 Fig. 8A——GEPIA 与 CADSP 上的肿瘤组织表达相关，以及作者自己做的几张 IHC 代表图。组织水平的负相关与"细胞内两个分子相互抑制"之间隔着生态学谬误：同一块肿瘤里 TMEM166 低的区域与 ATF4 高的区域是否重叠，本文没有做连续切片共染或单细胞层面的证据。而作者自己的细胞实验（LO2、Huh7、BEL-7402 三株的横比，Fig. 1A、1C）恰好是三株细胞，n = 3，相关系数无从谈起。

### 一条长链，每段都靠药理工具
主张的路径是 TMEM166 → 稳定 ACSL3 → 脂滴储存 → FAO 受限 → ATP → AMPK 去磷酸化 → mTORC1 → 翻译加速 → ER 应激 → UPR。九步中，ACSL3 一段有回补实验（Fig. 5H、5I）支持，其余各段主要靠抑制剂：TUDCA（化学伴侣）、CHX（翻译抑制）、Torin（mTOR 抑制）、Etomoxir（CPT1A 抑制）、ISRIB（eIF2B 调节）。这些工具没有一个只作用于目标分子，尤其 Etomoxir 在高浓度下影响线粒体复合体 I，ISRIB 改变的是全局翻译起始而非 ATF4 特异。缺的是遗传学上位实验：组成性激活的 AMPK、mTORC1 的组成性激活或 Raptor 敲低、ACSL3 与 TMEM166 双敲。没有这些，链条只能算"每一步都不矛盾"。

### 增殖与耐药被归到不同分支，这个分工很有意思，但证据不对称
Fig. 7 显示 ISRIB 与 ATF4 敲低都能削弱 KO 细胞的增殖与克隆形成，而 XBP1、ATF6 敲低无影响；Fig. 8 反过来，MCK8866 与 XBP1、ATF6 敲低改善索拉非尼敏感性，ISRIB 与 ATF4 敲低无影响。两组结果互不重叠，读起来很干净。但要注意，Fig. 8 的读出仍是 5 μM 单点活力，而 Fig. 7 的读出是活力加克隆形成两种。若用 IC50 重做，分支分工是否仍成立，目前无法判断。

### "首次"的措辞与既有文献
摘要与合作者讨论共出现四次"首次/for the first time"。其中"TMEM166 负向调控 UPR"确实是新提法；但 TMEM166 抑制肝癌生长、TMEM166 与化疗耐药相关这两点，作者自己在讨论中引用了既往工作（包括 lenvatinib 耐药的那篇），因此"first to elucidate the relationship among TMEM166, ER stress, and HCC"需要收窄为"首次把 UPR 纳入该关系"。

### 缺失的关键实验
第一，动物实验。讨论的 Limitations 已承认缺小鼠肝癌模型，这一条最要紧：增殖与耐药都是在培养皿里测的，而 TMEM166 的已知功能包括诱导自噬与凋亡，体内微环境会改变这一平衡。第二，患者队列的生存分析。作者只做了 IHC 代表图与公共数据库的相关，没有自己的随访数据，因此"预后标志物"的说法缺少本地验证。第三，回补实验只做到 UPR 这一层：ACSL3 过表达可压低 KO 细胞的 XBP1s 与 ATF4（Fig. 5H），但能否同时把增殖速度与索拉非尼敏感性拉回对照水平，文中没有做；这一步若成立，"ACSL3 是必需中介"才算完整。

### 与既有结论的张力
作者前期工作显示 TMEM166 过表达通过 TP53 上调抑制肝癌细胞增殖；本文显示敲除促进增殖。两者方向一致，但若 TP53 在同一细胞系中起作用，KO 促增殖就可能部分经由 TP53 通路而非 UPR。文中没有在 TP53 背景下重复关键实验，这一替代解释未被排除。

DeepSeek
