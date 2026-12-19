# Drug-Path：一个药物诱导通路数据库（*Database*，2015）
证据基础：全文（*Database*，2015；DOI: 10.1093/database/bav061）

## 第二遍：证据强度与结论边界

### "嗅觉转导"被一千多种药同时"诱导"，这是伪影而非发现

Results 写 "The pathway with the maximum number of drugs is olfactory transduction, which is induced by more than 1000 drugs"，并把它当作库的一个特征来陈述。嗅觉受体基因家族约占人类基因组的 3%，其中绝大多数在 MCF7 中并不表达，芯片上相应探针的信号处于噪声底；一个以全基因组为背景的富集检验，遇到这种"通路大、表达低、噪声占比高"的基因集，极易被判为显著。换言之，得到的不是"药物影响嗅觉"，而是"方法在低表达大基因集上产生系统性假阳性"。作者把这个结果放在显眼位置而未作任何生物学合理性检查，等于把方法缺陷当成卖点。

### oligomycin 的最显著通路是系统性红斑狼疮

Methods 举的例子是 "we identified that the most significant pathways potentially induced by oligomycin were 'olfactory transduction' and 'systemic lupus erythematosus' through its upregulated genes and downregulated genes, respectively"。oligomycin 是线粒体 ATP 合酶抑制剂，其转录反应以能量代谢与应激为主；把它的第一号下调和通路定位到一种自身免疫病，只有两种解释：通路注释本身把大量非特异基因归入该病（KEGG 的疾病类通路确实常包含 HLA 与通用信号分子），或者富集检验的背景设定有误。这两种解释都与"药物诱导通路"的命题相冲突，作者却以"例如"的方式把它写成正常输出。

### 一种药影响 94 条通路中的 40 条，说明缺乏特异性

"The drug with the maximum number of pathways is daunorubicin, and it can impact as many as 40 pathways"。40/94 ≈ 43%。一个蒽环类药物在转录层面确实多效，但同时命中四成以上的通路，更可能反映的是细胞毒性应激的共性反应（DNA 损伤、凋亡、细胞周期阻滞、氧化应激相互勾连）。数据库没有对通路做层级归并，也没有提供"相对特异性"指标（例如该通路在全部 1294 种药中被命中的频率），使用者看到"40 条通路"时无法区分"这药特有"与"几乎所有毒性药物都这样"。

### 从未与已知药物机制做过一致性比较

文章把 Drug-Path 定位为对 DrugBank、KEGG、SMPDB 的补充，理由是"这些库的通路依赖已验证的药物靶点，数量有限"。这个定位要成立，前提是 Drug-Path 至少能与已知机制对上：已知靶点的药，其诱导通路应包含该靶点所在通路。全文没有做这项比对，没有算命中率、没有算覆盖率、也没有列出任何一对"已知机制—本文结果"的对照。没有这一步，"补充"就只是"另一套注释"，而不是"经过标定的补充"。

### 转录本丰度变化被等同于通路被"诱导"

摘要写 "drugs normally induce the activation or repression of distinct pathways"，方法上做的却是差异表达基因的过表征分析。过表征只能说明"某通路里的基因在这批差异基因中占比偏高"，不能说明该通路被激活或抑制：一条通路的成员基因可能同时包含上调与下调，通路活性还取决于磷酸化、定位与代谢物浓度。本文用 "upregulated pathways" 与 "downregulated pathways" 两个名字把方向固定下来，实际只是"富集到的上调基因所属通路"与"富集到的下调基因所属通路"，两者都不是通路活性。概念名称与测量层次之间的这一错位贯穿全篇。

### 没有任何外部数据或湿实验验证

验证只到"网页能打开、检索有结果"这一层：作者展示了检索流程、SVG 着色、下载功能，没有用第二套转录组数据（如 GEO 中的独立药物处理数据集）复现任何一条药物—通路关联，也没有 qPCR 或蛋白水平验证。对一个以"资源"自居的数据库，功能可用性可以算一种验证，但内容正确性完全没有被检验。数据库类论文的通病在这里表现得很典型：工程实现写得清楚，内容效度一句未提。

### 药物数量的口径在摘要与正文之间滑动

摘要说 CMap "contained gene expression profiles induced by more than 1000 drugs"，Methods 说 "we selected 1294 drugs"，Results 又说库含 "1294 drugs"。三处数字本身不矛盾（前者描述 CMap 的规模，后者描述本文所用子集），但并列出现会让读者误以为 1294 就是 CMap 的全部。真正需要说明而没有说明的是：1294 是 MCF7 上做过实验的全部药物，还是经过某种筛选后的子集；这 1294 种里有多少只有单个 instance（单次剂量、单次时长），单个 instance 的药其"诱导通路"只基于一次测量。

### 无法核实（需补充材料）

"olfactory transduction 由 1000 多种药诱导"这一结果在通路大小与表达丰度校正后是否仍成立；oligomycin 与 SLE 通路的共享基因清单；daunorubicin 40 条通路的逐条名称与 FDR；与 DrugBank/KEGG 已知机制的一致性比对；第二套转录组数据的复现结果；1294 种药中单 instance 药的比例；任何湿实验验证——正文与所据文本均未提供，本批判无法核实。

DeepSeek
