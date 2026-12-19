# 人类性别偏向性 microRNA 的鉴定与分析（*Genomics, Proteomics & Bioinformatics*，2018）
证据基础：全文（*Genomics, Proteomics & Bioinformatics*，2018；DOI: 10.1016/j.gpb.2018.03.004）

## 第三遍：写作、报告规范与可复现性

### 参考文献表没有随文本提供

正文的引用编号排到 [57]，出现在引言、方法与讨论的每一段，但所据文本在 "[NOTES] Peer review under responsibility of..." 之后即告结束，没有 "References" 一节。这意味着本批判无法核对任何一条引用：既无法确认"前人已鉴定 35 个血液性别偏向 miRNA"这一关键对照来自哪项研究，也无法确认 miR-200 家族与 GnRH 受体通路的那句陈述是否有原始出处。对于一篇综述性段落占三分之一篇幅的计算生物学论文，引用可核性直接决定其定位是否成立。一个可操作的补救是给出全部引用的 DOI 清单；这不需要新实验，只是一次整理工作。

### 表格的数字在文本层连成了一串

Table 1 的第一行抽取结果是 "Peripheral bloodGSE34608230176"，把数据集编号与其后的若干列数字粘在了一起；后续各行同样如此，例如 "GSE4157468131" 与 "GSE704253916532"。这是 XML 转文本时单元格边界丢失所致，不是作者的错误。但它有一个实际后果：读者无法从文本中重建每个数据集的 miRNA 总数与偏向 miRNA 数，也就无法复核"236 个候选占总量 14.0%"这一比例的分母。核对这类数字只能回到网页版表格或补充材料。对批判者而言，这一条也提醒了文本抽取的边界：所有依赖于表格列对齐的数字都不宜在纯文本层上做算术核对。

### 一个不存在的 miRNA 名称出现在正文

Results 写 "hsa-miR-45 and hsa-miR-16 exhibit higher expression level in male, which is in line with our results"。miRBase 中并没有 "hsa-miR-45" 这一条目，同一篇论文的别处写的是 "hsa-miR-424 and hsa-miR-451"，因此这处很可能是 miR-451 被截断，或 miR-45 与某个编号混淆。在一个以 miRNA 命名为基本工作对象的论文里，基因名出错会直接影响读者回查；若读者按 "hsa-miR-45" 检索，将得不到任何记录。这类错误在校对阶段只需与 miRBase 逐一比对即可排除，属于流程问题而非知识问题。对读者而言，遇到这类名称时应先回查 miRBase 最新版本，再判断是否引用本文的对应结论。同类的名称一致性还涉及 pre-miRNA 与成熟 miRNA 两个层级：TCGA 数据在基因层面，GEO 数据在成熟体层面，文中虽有一次说明，但通篇没有统一标注。

### 样本来源写了两个机构名，伦理写了三个委员会

Methods 写 "Blood samples from 9 healthy males and 9 healthy females were obtained from Ruike Donghua Translation Medical Research Center"，致谢却写 "The authors thank the staff of the Recovery Medical Technology Development Co. for their important assistance in human blood sample collection and storage"；两个名称既非同一机构的缩写，也无从判断是否为同一实体的中英文译名差别（"Translation" 疑为 Translational 之误）。伦理审批涉及 "the Ethics Committees of the Staff Hospital of Jidong Oil-field of Chinese National Petroleum, Beijing Tiantan Hospital, and Capital Medical University" 三家，而一批 18 份血样由三家委员会分别批准，各自的范围与批号都没有给出。更明显的用词问题是 "Written consent was obtained from all of the patients"——受试者是健康供者，不是患者。这类细节在伦理审查与稿件校对中都应被发现；对读者而言，它也是判断样本合规性的一个可见线索。若受试者是健康志愿者，宣称为"患者"还会影响读者对样本是否具疾病背景的判断。

### 没有代码，也没有中间数据

Methods 的每一节都写清了软件与数据库（miRBase 21、HMDD v2.0、ChIP-Atlas、TAM 2.0、DAVID、g:Profiler），但没有一行代码、没有一个处理后的表达矩阵、没有样本筛选的清单。可复现性在计算类论文里主要靠三样东西：输入清单、参数与脚本。本文只给了输入数据库的版本号，参数散落在正文（如"至少 5 个结合位点""上游 5000 bp 至下游 1000 bp"），脚本完全缺失。补充材料只有 Table S1–S7 与若干图，且以 "Supplementary data associated with this article can be found, in the online version" 一句指向期刊站点，实体未随文本提供。以本文的分析规模（八个数据集、上千个 miRNA、五类特征）而言，代码的重要性不低于结果表；没有脚本，即使补充表齐全，第三方也只能复核结论而不能复现结论。

### 一处配对检验没有说明配对的是什么

TCGA 段落写 "these MmiRs are more likely to show higher expression in females than males in the TCGA dataset (paired t-test P = 0.025)"。配对 t 检验要求成对观测，而这里的比较对象是两组 miRNA 的偏向方向，读者无法知道配对的是"同一 miRNA 在正常组织与癌旁组织中的偏向值"，还是"同一癌种内男女的表达差"。Methods 对此没有任何说明，正文也没有给出配对数。类似地，Fig. 1D 的 "t-test" 与 "N = 8–10" 并列，却未说明是独立样本还是配对样本。报告规范在这里的要求很简单：写明检验类型、配对单位与样本数，一句话即可，本文三样都缺。由于这一处结果被用来支持"性别偏向在癌旁组织中被反转"这一较强判断，配对结构的缺失尤其需要在修订时补齐。

### 体例与语言层面的完成度参差

全文把结果与讨论合并为 "Results and discussion" 一节，这在该刊是允许的，但本文在这种结构下没有区分"观察到的事实"与"作者的解释"，两类句子交替出现，读者需要自行剥离。语言层面，正文基本通顺，但有 "in coincide with their enriched function of brain development and aging" 这样的搭配错误，也有 "whether and how miRNAs exhibit sex-biased expression in tissues other than blood remained largely unexplored" 这类把疑问句与陈述句混写的长句。相对而言，局限段写得清楚、条理分明，是全篇最规范的一节；数据与方法的描述也比同年代的许多生物信息学论文完整，缺的是代码与数据这一环。若把脚本与处理矩阵补上，本文的复用价值会明显高于其结论价值。

### 无法核实（需补充材料）

参考文献表（所据文本中缺失）；Table 1 各数据集的 miRNA 总数与 MmiR/FmiR 计数；"hsa-miR-45" 的准确名称；18 份血样的三家伦理委员会批号与各自覆盖范围；两家机构名称的关系；配对 t 检验的配对对象与配对数；分析脚本与中间数据；Table S1–S7 与图 S1–S6 的实体——以上均无法从所据文本核实。

## 版本与同行评审状态

元数据没有 peer_reviewed 字段，本批判不把"已通过同行评审"当作事实。所据文本是 JATS XML 的纯文本抽取，含摘要、引言、结果与讨论、结论、材料与方法、作者贡献、利益声明、致谢与一条 "[NOTES]"；没有参考文献表，没有图表实体（Table 1 与 Figure 1–5 仅以题注形式出现），说明抽取至少丢失了两类内容，不能断言与出版方版本逐字一致。评审线索方面，文本末尾写 "Peer review under responsibility of Beijing Institute of Genomics, Chinese Academy of Sciences and Genetics Society of China"，致谢中写 "The authors are also grateful to the anonymous reviewers for their constructive comments"，据此可以确认本文经过该刊组织的同行评审、评审人匿名；但文本内没有评审报告、没有评审人姓名，也没有公开的评审文件，评审人数与深度无法确认。全文未提及预印本、勘误或版本更新；作者贡献写 "QC and YZ (Yuan Zhou) conceived the project... CC and WY drafted the manuscript. QC and YZ (Yuan Zhou) thoroughly revised the manuscript."。

DeepSeek
