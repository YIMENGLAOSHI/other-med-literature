# SMC3 在胶质瘤中高表达并与较好预后及 B 细胞相关免疫特征相关（*Technology in Cancer Research & Treatment*，2026）
证据基础：全文（*Technology in Cancer Research & Treatment*，2026；DOI: 10.1177/15330338261454517，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 免疫组化的高/低分组由评分本身定义，随后又用同一评分比较两组

`## Data Acquisition and Expression Analysis` 交代了 Allred 评分的构成（PS 0–5、IS 0–3、总分 0–8），随后写「samples were subsequently classified into high- or low-expression groups based on the total score」。切点是多少、依据是什么、是否参考既往文献或 ROC 约登指数，全部没有写。

结果部分紧接着给出「Quantitative scoring confirmed that high-expression cases had significantly elevated SMC3 levels compared with low-expression cases (P < 0.0001; Figure 1F)」。这是一句同义反复：分组变量与被比较的变量是同一个 Allred 总分，两组之间的差异是分组操作的算术必然，P 值的大小只反映切点离中位数有多远。它不能作为「免疫组化证实了 SMC3 高表达」的证据，因为循环论证不产生新信息。真正需要这一步回答的问题是「44 例中有多少例高表达、切点定在几分、按此切点分组后两组各有多少事件」，这三个数字全文都没有。

同一段的另一个子图也有问题：「LGG samples exhibited higher SMC3 expression than GBM (P = 0.016; Figure 1G)」是本文唯一一处报告了确切 P 值的 IHC 比较，而它比较的是 Allred 评分在 LGG 与 GBM 之间的分布。44 例中 WHO II 级 6 例、III 级 13 例、IV 级 25 例（表 1），LGG 组只有 19 例。以 19 例对 25 例的秩和检验得出 P = 0.016，这个结果对切点、对病理医师的判读差异都很敏感，而文中没有报告两位病理医师之间的一致性（κ）。

### 三个单因素 HR 建立在三种不同的量纲上，不能互相印证

`## Association of SMC3 Expression With Prognosis` 给出三组单因素 Cox 结果：CGGA-325 的 HR = 0.981（95% CI 0.964–0.998，P = 0.028）、CGGA-301 的 HR = 0.665（0.507–0.874，P = 0.003）、验证队列 HR = 0.314（0.115–0.859，P = 0.024）。文中据此写「Univariate Cox regression further supported the protective role of SMC3 expression」。

问题在于这三个 HR 的「每单位」指的不是同一件事。CGGA-325 是 mRNA 测序，SMC3 的表达值以计数或 TPM 计，数值动辄成百上千，因此每增加一个表达单位对应的风险变化极小，HR 才接近 1（0.981）；CGGA-301 是芯片数据，表达值通常是经过 log2 转换的荧光强度，量级在个位数到十几之间，每单位对应的 HR 自然远离 1（0.665）；验证队列用的是 Allred 总分，每升 1 分对应 HR 0.314。三个数字的量级差异几乎完全由测量尺度决定，把它们并列称作「一致支持保护作用」，等于用三个不同单位的斜率互相印证。

这一点还影响亚组分析的可比性：`## Stratified Survival Analyses` 全部在 CGGA-325 上做，用的仍是 0.981 这个每单位 HR，而亚组分析里报告的是 P 值而非 HR。当主效应的 HR 与 1 只差 0.019 时，任何一个亚组里的「显著」都需要格外小心，因为它可能只是样本量变化带来的标准误波动。

### 正常脑组织的例数从未出现，「肿瘤 vs 正常」这一比较无法核对

`## SMC3 Is Highly Expressed in Gliomas` 的第一句是「In the CGGA-325 cohort, SMC3 expression was significantly higher in glioma tissues compared with normal brain tissues (P < 0.0001; Figure 1A)」，随后写「This finding was further validated in two GEO datasets (GSE4290 and GSE50161; both P < 0.0001; Figure 1B–C)」。

三个数据集里正常脑组织各有多少例、来自哪里（尸检、癫痫手术对照、瘤周组织？），全文没有一处数字。GSE4290 与 GSE50161 的样本构成也没有交代（各自多少例肿瘤、多少例对照、分级如何）。这不是细节问题：「肿瘤高于正常」是本文的第一个结论，也是摘要的第一句结果，它的效应量完全取决于对照的例数与来源。瘤周组织在分子上并不等同于正常脑，若对照组取自瘤周，差异会被系统性夸大。

同一段的检验方法也值得追问。`## Data Acquisition and Expression Analysis` 只写「Differential gene expression analyses were performed using GraphPad Prism 9.0, with statistical comparisons conducted via two-sided t-test or one-way analysis of variance (ANOVA)」，没有说明表达值是否做了 log 转换、是否检验过方差齐性、是否有多个探针对应同一基因时如何合并。对测序计数资料直接用 t 检验，在低表达基因上会给出偏小的 P 值。

### 免疫浸润的相关分析没有校正肿瘤纯度，而纯度正是 ESTIMATE 的直接输出

`## Association of SMC3 Expression With the Immune Microenvironment` 报告：低 SMC3 组有更高的 ImmuneScore、StromalScore 与 ESTIMATE score，以及更低的肿瘤纯度（两个队列均 P < 0.001）。随后 `## Correlation of SMC3 Expression with Immune Cell Infiltration` 报告 SMC3 与 B 细胞浸润正相关（「Spearman R > 0.25, P < 0.001」）、与浆细胞正相关（R = 0.358）。

这两组结果在方法上是耦合的：ESTIMATE 的 ImmuneScore 与肿瘤纯度是同一组基因表达的两种读法，纯度低就意味着非肿瘤细胞多；而 TIMER2.0 的细胞比例估计同样是从 bulk 表达反卷积得到的，其数值必然随肿瘤纯度变化。当高 SMC3 组的纯度更高（即单位组织内肿瘤细胞更多、免疫细胞更少）时，免疫细胞比例的估计整体下移，此时某个细胞类型与 SMC3 呈正相关，可能只说明该细胞类型下降得比别人慢，而不是它在生物学上「更多」。

要排除这种解释，标准做法是把纯度作为协变量做偏相关，或在多因素模型中校正纯度，或至少在纯度分层内重算。文中三个队列都算了纯度，却没有一处把纯度放进相关分析。作者在讨论中把结果解读为「high SMC3 expression was associated with lower immune and stromal scores ... Interestingly, within this immunosuppressive environment, high SMC3 expression was significantly positively correlated with B cell and plasma cell infiltration」，这个「within」所描述的嵌套关系，恰恰是最需要纯度校正的地方。

### 交集分析是循环定义的，四个「枢纽基因」不构成新发现

`## Pathway Enrichment and Key Gene Intersection Analysis` 的写法是三步：先用「Correlation analysis (Cor > 0.5)」选出与 SMC3 相关的基因，再与「MSigDB C7 immune signature gene sets (B cell-related)」取交集得到 629 个基因，再与「KEGG_B_CELL_RECEPTOR_SIGNALING_PATHWAY」取交集得到 CHUK、GSK3B、AKT3、PIK3CA 四个基因，最后写「Notably, all four converge on the PI3K–Akt signaling pathway」。

最后这一句是交集操作的算术结果，不是生物学发现：既然四个基因是从 KEGG B 细胞受体信号通路里筛出来的，而该通路本身包含 PI3K–Akt 分支，那么「四个基因都汇聚到 PI3K–Akt」在筛选完成的那一刻就已经成立。同理，「SMC3 与 B 细胞特征相关」这一说法也部分来自把 C7 中与 B 细胞有关的集合作为筛选条件——先假定相关性属于 B 细胞，再证明它属于 B 细胞。

三个数字缺口让这一步无法复核：Cor > 0.5 的基因一共有多少个（629 的分母）、C7 中具体用了哪些集合（C7 是一个包含数千个免疫签名的大类，其中既有 B 细胞签名也有 T 细胞、单核细胞与刺激条件签名）、以及「Cor」是 Pearson 还是 Spearman。作者在方法段写的是「SMC3-related gene sets were intersected with the MSigDB C7 immune signature gene sets (B cell-related)」，括号里那三个词是全文对「B 细胞相关」的唯一界定。

### 亚组分析既无交互检验，也无多重性校正

`## Stratified Survival Analyses` 在 CGGA-325 上按 IDH、1p/19q、MGMT、年龄、性别、分级六个变量分组，报告了六个「显著」的亚组：MGMT 未甲基化 P < 0.0001、1p/19q 未共缺失 P = 0.035、≤42 岁 P = 0.0067、>42 岁 P = 0.022、男性 P < 0.0001、LGG P = 0.0071，并以「No significant survival differences were observed in other subgroups」收尾。

这里缺两样东西。第一是交互检验：要说明「SMC3 的预后价值在某个亚组中保留」，需要给出该亚组与其余亚组之间 HR 差异的交互 P（treatment-by-subgroup 的 analogy），而不是在每个亚组内各做一次 log-rank。第二是多重性：六个变量各自二分，至少十二次比较，未做任何校正；而以 0.035、0.022 这样的 P 值与十余次比较并存，假阳性几乎必然出现。

同一段还有一处内在的紧张：`## Correlation of SMC3 Expression With Clinical Characteristics` 已经表明高 SMC3 与 1p/19q 共缺失（P < 0.001）、IDH 突变（P < 0.01）、低级别（P < 0.01）、年轻（P < 0.001）、MGMT 甲基化（P < 0.01）全都相关。而这些正是胶质瘤最强的预后因素。当暴露变量与五个已知预后因素同时相关时，任何未经校正的总生存比较都不足以支持「SMC3 保护性」的结论——这一点在第二遍展开。

### 无法核实（需补充材料）

Allred 评分的高/低切点及其依据；44 例中高表达与低表达各多少例、各有多少死亡事件；两位病理医师评分的一致性；正常脑组织的例数与来源（CGGA-325、GSE4290、GSE50161 各自）；Cor > 0.5 的基因总数；C7 中具体使用的基因集合名称；「Cor」的相关系数类型；Supplementary Figure 1（多因素 Cox 的森林图）与 Supplementary Figure 2（CGGA-301 的临床相关性）的内容；TIMER2.0 分析中三个算法的具体输出与 R 值；验证队列的随访时长与删失比例；GSEA 的 NES 与 FDR 具体数值。以上均无法从正文核实。

DeepSeek
