# PCGA：表型—细胞—基因关联分析综合网络服务器（*Nucleic Acids Research*，2022）
证据基础：全文（*Nucleic Acids Research*，2022；DOI: 10.1093/nar/gkac425，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 2,214 个"细胞类型"其实是 2,214 个聚类

正文在数据处理处给出一句定义："we refer to each cell cluster in each dataset as a cell type"。按这句话，摘要里的"2,214 human cell types"不是 2,214 种生物学细胞类型，而是 2,214 个来自不同数据集的细胞聚类；同一组织内的同一类细胞，只要出自两篇 scRNA-seq 研究，就会在计数中出现两次。紧随其后的处理规则是"Cell clusters identified as the same cell types within a scRNA-seq dataset were merged"——合并只在单个数据集内部执行，跨数据集不去重。这直接改变结果的读法：当 Table 2 把类风湿关节炎的显著细胞类型列为淋巴细胞、T 细胞、B 细胞、NK 细胞、树突状细胞、单核细胞、肥大细胞与巨噬细胞时，读者无法判断被计入的是若干独立研究中的若干 T 细胞簇，还是一个统一的 T 细胞参考谱。Table 1 用 6,598 与 FUMA 的 2,679 相比，于是这个数字比较的不是分辨率，而是两份数据清单的规模。

### 每簇只取表达最高的 10% 细胞求均值

同一处写明"we averaged UMI counts of the top 10% highly expressed cells within each cell cluster"。用簇内表达最高的十分之一细胞代表整个簇，是一个会系统性抬高选择性表达信号的操作：REZ 计算的是组织或细胞类型的选择性表达，而选择性表达正是 DESE 判定的唯一输入。取高表达亚群而非全簇均值，会把簇内异质性（例如静息态与激活态 T 细胞）压成一条偏高的表达谱，并使"选择性"更容易越过高阈值。文中没有给出选择 10% 而非 25%、50% 或全簇均值的理由，也没有给出该阈值变动后显著细胞类型清单是否稳定的敏感性分析。同段另有两条过滤——"filtered out the cells with < 300 UMI counts"与"Cell clusters with < 15 cells … were removed"——后者尤其值得追问：由十余个细胞估计出的簇均值方差极大，却与上万细胞的簇在同一张表里按 P 值排序。

### 超几何检验把上百万个 P 值当作独立伯努利试验

正文写"Assumed that we obtained a total of N association P-values, of which M association P-values are significant"，随后给出 N、M、n、k 的定义与超几何富集的思路，但在"the enrichment P-value for phenotype category H and tissue/cell-type category T is:"之后直接转入下一小节，公式本身没有出现在文本里。抛开公式缺失，这一检验的独立性假设也不成立：同一个 GWAS 会对多个组织各产生一个关联 P 值，同一表型下多个高度相关的 GWAS（UK Biobank 的身高、BMI 类性状尤其如此）会被分别计数，1,871 个 GWAS 与 12 类组织构成的列联表里，每个格子都塞进了大量互不独立的观测。超几何分布的方差在此被低估，P 值被系统性压小。正文报出的数字正符合这一模式：精神与心理表型对神经组织的 P=2.24×10⁻²⁴²，心血管表型对心血管组织 P=4.70×10⁻²³，免疫血液表型对免疫血液组织 P=1.95×10⁻⁶²；更极端的是"P = 0"在结果中出现三次（人与小鼠的神经细胞、小鼠的结缔组织细胞）。P 值不会等于零，这些格子应报为低于计算精度下限。

### 54 个组织与 43 个器官两套编号并存

方法处写"we mapped the cell types of scRNA-seq datasets and tissues of bulk RNA-seq datasets to 43 unified organs/tissues according to their sampling tissues/organs"，而摘要与讨论都用 54 个组织。两个数字的差额没有被解释。若 54 个 GTEx 组织被折叠进 43 个器官，则第一步组织层面的估计与第二步细胞层面的估计用了不同的分类轴；层次化流程（Figure 1B）在"按已显著的组织自动提取其下属细胞类型"时，究竟哪些细胞类型被纳入，取决于映射表 Supplementary Table S1 的写法，而映射规则不在正文。对一个以"自动选择"为卖点的服务，这条规则就是结果可复现性的关键，却被整体放进了补充材料。

### 与 FUMA 的"敏感性、特异性"没有给出定义

正文称"although the estimation results of PCGA and FUMA are similar overall … PCGA shows greater sensitivity and specificity in some cases"。全文没有任何 ground truth——没有仿真数据、没有已知阳性集、没有独立实验验证——因此 sensitivity 与 specificity 在数学上无法计算；实际给出的是两种方法 P 值排序的 Spearman 相关，CAD 0.67、MDD 0.21、RA 0.85。MDD 的 0.21 意味着两种方法对 119 个细胞类型的排序几乎不相关，而正文仍将它归入"similar overall"。两法显著细胞类型的计数（CAD 为 13 对 12）同样不可比：显著个数取决于纳入的细胞类型数与数据集数，文中只写"All of the unique cell-type expression datasets are selected to run for FUMA"，既未给数据集个数，也未给各自的 Bonferroni 分母，因此"PCGA 找到更多"这一观察无法排除检验负担差异。

### 无法核实（需补充材料）

超几何检验的完整公式与校正的检验总数；1,871 个 GWAS 中未产生任何显著组织或细胞类型的比例；置换或阴性对照表型的结果；10%、300 UMI、15 个细胞三个阈值的敏感性分析；43 个器官映射表的具体内容；FUMA 运行时实际载入的数据集清单与版本；组织层面与细胞层面各自的多重校正策略。以上决定富集 P 值能否成立的信息，正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
