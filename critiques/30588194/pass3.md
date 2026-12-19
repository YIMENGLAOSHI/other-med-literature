# 癌/睾丸抗原 MAGEA3 与 STAT1 相互作用并重塑肿瘤微环境（*International Journal of Medical Sciences*，2018）
证据基础：全文（*International Journal of Medical Sciences*，2018；DOI: 10.7150/ijms.27643）

## 第三遍：写作、报告规范与可复现性

### 测序数据的存放与流程描述都是空白

全文没有数据可得性声明，也没有把 RNA 测序数据存入 GEO 或 SRA 的编号。方法一节对测序只交代了服务商（北京基因组研究所武汉分部）与分析工具（DAVID 网页版，并给了网址），没有交代建库试剂盒、读长、质控、比对软件与版本、表达量估算方法、差异分析模型、以及是否去除低表达基因。给出 DAVID 的网址却省略上游全流程，读者可以重做富集分析，却无法从原始读段重做差异分析。对一篇以"转录组改变"为核心证据的文章，这等于把最不可替代的一步留在了作者实验室的硬盘里。

### 定量方法的细节缺一整层

qRT-PCR 一节写了 Trizol、逆转录试剂盒、2 μg 起始 RNA、SYBR Green 与 β-actin 内参，却没有引物序列（正文与补充材料都没有）、没有扩增效率、没有复孔数、没有计算方法（ΔΔCt 还是标准曲线）、没有熔解曲线。免疫印迹一节只写"probed with primary specific antibodies"，四个抗体只给厂商（Cell Signaling、Abcam、Bioworld），没有货号、克隆号、稀释比；唯一给了具体信息的是 Co-IP 用的抗 HA、抗 Flag、抗 STAT1 与抗 MAGEA3 的厂商。ELISA 只给试剂盒厂商（Biolegend、Abcam），没有标准曲线范围与检测下限。成管实验给了 Matrigel 体积（0.15 mL）与孔型（48 孔），没有给细胞接种数。这些都是可直接补上的信息，其缺失使"可重复"停留在叙述层面。

### 图注的 n、误差与检验三项中至少缺一项

Fig. 2A 的图注写"Average results from more than two samples are shown in the right panels"，"more than two"不是样本量；同一图注的 B 部分写"Data are represented as mean ± s.d. *p<0.05; **p<0.01. All p-values were calculated using a two-tailed Student's t-test"，格式规范，但 A 部分对应的检验未标。Fig. 4、Fig. 5 的图注给出 mean±s.d. 与三星档位，但同样没有 n。Fig. 6 的成管实验图注只有两组比例尺，既无 n 也无检验，而这是摘要点名的"生物学验证"。Fig. 1 的四组 Co-IP 图注未说明重复次数。图注中"Average results"这一说法在定量免疫印迹里含义模糊：是三块胶的平均，还是同一块胶三次曝光的平均，两者对误差的估计完全不同。

### 摘要对数据的转述有两处失真

第一处是"3083 STAT1-related genes were identified in RNA seq results based on the database"——3083 是数据库里"STAT1-related"基因集的规模，不是 RNA 测序"鉴定"出的基因数；写成一个被动发现，会让读者以为测序本身得到了 3083 个 STAT1 相关基因。第二处是摘要的"274 STAT1-related genes to be significantly altered"，而结果中两个 siRNA 分别有 635 与 428 个差异基因，274 是交集。此外结果写"were involved in 27 KEGG pathways"，而 Fig. 3E 只展示"top 15 pathways with p-value<0.05"，剩下 12 条既未列出也未在补充材料中给出。三处叠加，使读者对效应规模的印象系统性地小于（或大于）实际数据。

### 讨论里的引用与论断没有对齐

讨论用较大篇幅综述 STAT1 的肿瘤抑制功能、MHC-I 调控与巨噬细胞极化，这些背景与本文数据的关系是间接的：本文只测了 STAT1 的磷酸化与一批下游转录本，没有测 STAT1 的转录活性（无 ISRE 荧光素酶报告）、没有测 STAT1 的核转位定量（免疫荧光只有代表图）、没有做 STAT1 敲低以证明表型依赖 STAT1。因此"STAT1 介导"这一环节在讨论中被大量文献支撑，在数据中却没有被直接检验。讨论末句"Our findings will provide new strategies in MAGEA3-targeted immunotherapy"同样没有对应的实验：既没有做过与疫苗、TCR 或检查点阻断的联合，也没有测 HLA-I 的细胞表面蛋白水平（只测了 HLA-B 的 mRNA）。

### 结构完整性与声明

文章采用 Introduction、Materials and Methods、Results、Discussion 的标准结构，Results 的小标题写成完整句（如"Silencing MAGEA3 up-regulates pY-STAT1 expression in Hs294T cells"），可读性好。缺失的声明有四项：作者贡献、利益冲突、数据可得性、以及细胞系鉴定与支原体检测。资助信息（NSFC 81671637、81472645）写在 Acknowledgments 内，未说明资助方角色。伦理方面因全部为商业细胞系，无需审批，但 HEK293T 的来源写作"kept by our department"，未给来源与传代数；这在 2018 年的细胞系误认问题背景下属于应当交代的信息。

### 术语与标题

标题的三个判断里，"Interacts with"有 Fig. 1 的四组 Co-IP 支撑，"Remodels the Tumor Microenvironment"在全文找不到对应的测量对象。同一概念的写法也不统一：标题作 "Cancer/testis Antigen"，摘要首句作 "Cancer-testis antigen"，关键词作 "cancer/testis antigen"，三处并存而不加说明，检索时会分散。结果小节标题写成完整句（如"Silencing MAGEA3 up-regulates pY-STAT1 expression in Hs294T cells"），这对读者定位结论有帮助，但也因此让每一节标题都带上了因果动词（up-regulates、regulates、impairs），而其中"impairs"一节的全部证据只是一张成管照片。

### 无法核实（需补充材料）

两条 siRNA 的序列、转染效率与敲低验证方式；RNA-seq 的测序深度、生物学重复数与差异基因完整列表；GO/KEGG 富集所用背景基因集与多重检验校正方式；Matrigel 成管实验的定量方法与重复次数；pY-STAT1 与总 STAT1 的原始灰度值；HEK293T 与 Hs294T 的来源、STR 鉴定与支原体检测；数据可得性、作者贡献与利益冲突声明；参考文献条目（抽取文本未含参考文献表）。以上各项均无法从所据文本核实。

## 版本与同行评审状态

本文在 `metadata/papers_北医.jsonl` 中没有 `peer_reviewed` 字段记录，无法据此确认同行评审状态。所据文本为 PMC/Europe PMC 的 JATS 全文，含摘要、引言、方法、结果、讨论、致谢与参考文献，未见出版日期行，也未见版本说明，无法确认是出版方排版版本还是接收稿。期刊的评审类型在正文中没有任何交代，没有审稿报告或评审历史随文发布。全文未见预印本、勘误或更正的标注；参考文献列表在抽取文本中为空，因此也无法通过引文核对是否存在后续更正。以上均无法核实，不作推断。

DeepSeek
