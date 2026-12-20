# KHSRP 敲低抑制乳头状肾细胞癌进展并增强吉西他滨敏感性（Frontiers in Pharmacology，2024）
证据基础：全文（出版社网页全文；DOI: 10.3389/fphar.2024.1446920）

## 第三遍：规范、可复现、伦理与文字

## 版本与同行评审状态

文章刊于 Frontiers in Pharmacology，2024 年，文章编号 1446920，DOI 为 10.3389/fphar.2024.1446920。Frontiers 采用交互式评审，通常在文首列出"Edited by"与"Reviewed by"以及评审日期，但抽取文本中没有这两栏，也没有"Received / Accepted"日期链，因此评审轮次、评审人身份与是否公开评审报告均无法核实。文本中未见预印本标识，是否先以 preprint 流通无法确认。该刊为完全开放获取，按惯例使用 CC BY 许可，但抽取文本未显示许可条款字样，具体协议无法核实。文末有"Publisher's note"，声明文中观点不代表出版社或编辑与评审人，这属于出版社标准免责声明。

### 必备声明缺项

Frontiers 的稿件模板要求"Funding"独立成节，本文没有这一节。CRediT 贡献表中，GW、TX、KW 三人被标注"Funding acquisition"，说明研究确有经费来源，但正文未披露基金名称与编号。这一缺项直接影响读者判断是否存在产业利益。数据可用性声明写"原始贡献已包含在正文与补充材料中，进一步询问可联系通讯作者"，既没有数据集编号，也没有代码仓库；TCGA 的派生矩阵、分组规则与生存分析脚本都未提供，按现有信息无法重建 Table 1 与三条生存曲线。补充材料只提到 Supplementary Table S1（引物序列）与若干 Supplementary Figure，正文引用编号在"S1""S2"与"Supplementary Figure 1B"之间混用，读者难以对应。

### 伦理声明覆盖范围不清

伦理部分给出两个批号：上海第十人民医院伦理委员会 2020tjdx050，动物实验委员会 SHDSYY-2020-1726。就动物部分而言，给出批号是合格的做法；但文中没有说明遵循 ARRIVE 指南，没有随机化、盲法与人道终点的描述。就人体部分而言，Figure 1J 与 1K 展示了"配对 ccRCC 样本"与"pRCC 配对样本"的 Western blot，说明使用了人体组织，但全文没有写样本例数、来源科室、纳入时间、知情同意形式，也没有说明 2020tjdx050 这一批号是否覆盖这些组织。TCGA 数据属公开去标识数据，通常可豁免，但作者未作区分。一篇同时使用公共数据库、人体组织与活体动物的论文，应当把三者的伦理依据分开陈述。

### 作者贡献表的形式化痕迹明显

十一位作者，几乎每人都被标注了 Methodology、Project administration、Writing–original draft 与 Writing–review and editing；"Conceptualization"出现在六人身上，"Supervision"出现在四人身上。这种人人全能的分配方式使贡献表失去区分功能。通讯作者在正文中没有标出，读者只能从元数据推断。对一篇包含生物信息、细胞实验、材料合成与动物实验四个板块的论文，合理的做法是按板块指明负责人，例如谁做 TCGA 分析、谁做纳米粒合成与表征、谁做动物实验。

### 术语误用贯穿全文

最突出的问题是把"translation"写成"transition"：摘要、引言、讨论与结论共出现四次"clinical transition"，而作者想表达的是"临床转化"。其次是"ex vivo"被用来指代所有体外细胞实验，而 ex vivo 通常指离体组织或器官的短期培养，用词与实验内容不符。第三是把 H&E 染色写成"histogram equalization"（直方图均衡化，一种图像处理算法），出现在描述主要脏器病理的句子里。第四是把动态光散射写成"digital light synthesis"（一种 3D 打印工艺）。第五是"GESA"应为 GSEA，"6-wells palate"应为 plate，"5^104"应为 5×10^4。这些不是笔误级别的小疵，而是把不同学科的专业词挪到了不相干的位置，会让读者怀疑实验是否真的由具备相应训练的人完成。

### 图表与正文的指认混乱

Figure 1 的图注把 (A) 标为配对分析、(B) 标为 ccRCC 与癌旁的比较，正文的顺序正好相反。Figure 1 的图注还把 KHSRP 拼成"KHSPR"。Figure 2 的图注标题是"KHSRP 敲低在体外抑制细胞迁移与侵袭"，其下却列出 (A)(B)(C) 三幅 GO/KEGG 与 GSEA 图，功能富集结果被放在迁移侵袭的标题之下。Figure 6 的图注写"IVIS and HE images"，方法节用的却是 AniView100 成像系统，两处设备名不一致。Figure 4 的 (D) 图注写"IC50 for Gem in normal and low expression groups"，"normal"指什么（KHSRP 表达正常？未转染对照？）无法确定。

### 方法与结果之间的可追溯性不足

引物序列放在补充表，但正文没有给 qPCR 的扩增效率与熔解曲线；Western blot 只写抗体来自 Abcam，没有货号、稀释比，也没有提供未裁剪的原始膜图；Transwell 与划痕实验没有写独立重复次数与每孔计视野数；EdU 只写 10 µM、2 h，没有写阳性细胞计数方式。动物实验部分，方法写"每 3 天静脉注射 200 µL"，但没写纳米粒浓度，等于没有剂量；没写每组只数；没写首次给药时间。这些缺项使得同一实验在另一实验室无法复现，也使读者无法判断统计比较的分母。

### 文字层面的其他问题

"Meanwhile, the relationship between KHSRP expression and T-stage (p < 0.05; Figure 1C), N-stage..." 一句缺谓语，是残句；"A total of 291 pRCC and 32 normal tissue transcriptome data"把 data 当单数；"UGS NPs could been effectively uptake by the tumor cells"时态与语态皆误；"which indicting that UGS treatments caused no obviously damages"同样如此；方法节标题写"USG NPs preparation"，正文一律用 UGS。参考文献表共三十七条，抽取文本中部分条目缺期刊名与年份，无法逐条核对；其中关于 KHSRP 在非小细胞肺癌中抑制侵袭的文献与本文结论方向相反，作者在讨论中提到了这一矛盾，但没有给出解释，只以"不同肿瘤中作用不同"一句带过。

### 摘要的写法与全文口径不一

摘要按"背景—发现—材料—体内—生信—结论"的顺序叙述，读起来像一份项目汇报，而不是结构化摘要。它没有给出任何具体数值：没有表达倍数、没有 P 值、没有肿瘤抑制率，也没有说明 siRNA 的序列与细胞系名称。Frontiers 的摘要通常允许并鼓励给出关键定量结果，本文反而全部略去，于是读者只能接受定性判断。摘要也缺少临床试验或动物实验的注册信息，而这在涉及体内疗效的论文中越来越被要求。此外，摘要未列出关键词，全文也没有缩略语表，KHSRP、UGS、pRCC、Gem 等缩写在正文首次出现后仍被反复重新定义。

### 可复现性清单式的补正

若要达到可复现，至少需补：TCGA 数据版本与标准化脚本；高低表达的分组规则；生存分析的事件数与 Cox 结果；siRNA 第二条序列与回补实验；细胞系 STR 鉴定与支原体检测；抗体货号与未裁剪膜图；纳米粒的 DLS 原始分布、Zeta 电位、载药量与释放曲线（含介质与 pH）；动物实验的每组例数、剂量、随机化与盲法；以及一份 ARRIVE 清单。以上多数属于补材料即可解决的问题，但缺了它们，本文目前只能作为方向性提示阅读。

DeepSeek
