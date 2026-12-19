# H3K27me3 负向调控 miR-1275 是胶质母细胞瘤细胞胶质诱导的关键环节（*Molecular Oncology*，2019）
证据基础：全文（*Molecular Oncology*，2019；DOI: 10.1002/1878-0261.12525，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 动物实验段先写"三组"再写"四组"

`## Materials and methods` 之下描述皮下移植瘤的一段，前半句是 "the mice were randomly divided into three groups (n = 5)"，紧接着的下一句却是 "These four groups were injected intraperitoneally once per day with vehicle, 20 mg·kg−1 luteolin, 100 mg·kg−1 GSK J4, or combination of luteolin and GSK J4, respectively, for 14 days"。列出的处理确为四组（溶媒、木犀草素、GSK J4、联合），因此"three groups"应为笔误；但这一段同时承载着分组、给药、瘤径测量与统计口径，一个数字的错位就足以让读者怀疑 n=5 是每组的例数还是总例数。Figure 6D 的图注写 "n = 5 per group"，四组共 20 只，与 "Data are means ± standard deviation (SD) of 5 mice/group" 一致，可以反推出正确读法是四组各 5 只。可问题没有到此结束：同段写 "After 7 days, palpable tumors developed (50 mm3), and the mice were randomly divided into three groups"，即分组发生在成瘤之后。成瘤后随机化本身是正确做法，但文中没有交代随机化的实施方式，也没有交代 7 天时 20 只小鼠的瘤体积是否在分组间均衡——若分组时瘤体积不齐，14 天后的生长曲线差异会被基线差异放大。Figure 6E 报的是 "Statistical analysis was performed with repeated-measure ANOVA"，而 `## Materials and methods` 的统计段只列了 "one-way ANOVA or Student's t-test (two-tailed, unequal variance)"，两处方法学声明不一致，重复测量模型也未说明是否做了球形性校正。

### 25 μg 的 miRNA 转染量在数量级上不可能成立

`## Materials and methods` 的 miRNA 功能获得/缺失实验写 "cells were seeded in 35-mm dishes at 70–80% confluence and then transfected with 25 μg miRNA mimics or inhibitors with Lipofectamine RNAiMAX"。35 mm 皿的常规 miRNA 转染量在 20–50 nM 量级，折算质量约为 0.1–0.2 μg；25 μg 高出两个数量级以上，若真按此执行，RNAiMAX 的脂质与核酸比例会严重失衡并产生大量细胞毒性。同一节里 "dbcAMP (100 mm ...)"、"KT5720 (10 mm ...)"、"GSK J1 (10 mm ...)"、"EPZ005687 (10 mm ...)" 一律以 "mm" 标注，而图注中又出现 "0.5 mm dbcAMP"、"10 μm EPZ005687"、"0.125–1 mm dbcAMP"，大小写与词头混乱。这类混乱很可能部分来自文本抽取对 mM/μM 的大小写处理，但"25 μg"这种量级错误无法用抽取解释。对一篇以转染为核心手段的论文，转染量、试剂比例、细胞数与转染效率四项里缺三项（只说了皿径与汇合度），实验不可复现。

### 52 个候选的筛选以形态学为第一终点，既无量化也无盲法

`## Results` 描述筛选流程时写 "we performed gain- or loss-of-function assays for 52 miRNA candidates"（与 Tables 1、2 中 34 个上调加 18 个下调正好合计 52，这一点自洽），第一轮判据是 "we first identified 21 of 52 DEmiRs whose mimics or inhibitors reversed the morphology alteration induced by dbcAMP"。形态学改变是显微照相的定性判断，文中没有给出判读标准（细胞体是否变圆、突起长度阈值）、没有判读者人数与一致性、没有盲法、也没有说明 52 个候选各自做了几次独立实验。第二轮才引入增殖与 GFAP，最后收敛到 miR-1275。整个流程只在 Figure 2A 里以示意图呈现，21 个初筛阳性里为何最终只保留一个，没有给出其余 20 个被排除的具体数据。这种"先形态后分子"的漏斗在筛选类论文里常见，但当唯一胜出者决定了全文主线时，初筛的判读可靠性应当至少给出量化与盲法。

### 筛选表自身的数值与表格标题对不上

Tables 1、2 是全文的入口数据，两表的标题分别是 "miRNA expression levels increased more than three-fold in dbcAMP-treated DBTRG cells" 与 "miRNA expression levels decreased by more than 70% in dbcAMP-treated DBTRG cells"，两表都同时列出 6 h 与 12 h 两个时点的比值。逐条核对，Table 2 中 hsa-miR-1275 的两个值是 "0.21051474" 与 "1.70215574"：6 h 下降 79%，12 h 反而升高 70%，与表格标题"下降超过 70%"直接冲突，也与全文"dbcAMP 下调 miR-1275"这一核心前提冲突。同一表中还有多条同样情形，例如 hsa-miR-3662（0.21051474 与 1.21579411）、hsa-miR-3065-3p（0.26312895 与 1.51965906）；反方向的问题出现在 Table 1，hsa-miR-139-5p 的 12 h 值为 1.38969202、多条记录为 1.21562156，均未达到"三倍"的门槛。

还有一个更基础的数据质量问题：两张表里大量数值精确重复，1.21562156 出现多次，3.15951595、1.05280528、4.21232123、5.26622662 也各自重复。这正是低计数 miRNA 在归一化后触到量化下限时的特征——分子或分母被同一个最小值替换，比值就被钉在几个离散点上。若如此，这些"倍数变化"携带的信息量远低于其小数位数给人的印象，而作者按 3 倍/70% 的阈值从中挑出 52 个候选，阈值两侧的排序在很大程度上是噪声。全文没有给出各 miRNA 的原始 reads 数、没有给出检测下限、没有说明 6 h 与 12 h 是两个独立样本还是两个时间点的均值。

### ChIP-qPCR 没有 IgG 与阴性区对照

H3K27me3 在 pri-miR-1275 启动子区的富集是"表观抑制"这一结论的直接证据，方法段写 "ChIP products were assayed via SYBR Green ChIP-qPCR using the following set of primers: (sense) GCAGAAATACCTCACCAAGTTTTTA and (antisense) TTTGGCATACTTACAGACACAAGAC, encompassing the pri-miR-1275 promoter region"。全文只有这一对引物，没有 IgG 对照、没有不含 H3K27me3 的阴性区域（如看家基因启动子或编码区）、没有 input 归一化的说明、没有抗体效价或特异性的验证。结果报为 "enrichment of repressive H3K27me3 marks in the promoter region of pri-miR-1275 was increased more than twofold compared with the control"（n=3）。在两倍量级上，缺 IgG 与阴性区对照意味着无法排除"所有位点的 H3K27me3 普遍升高导致的假阳性"——而本文 Figure 5F 恰好显示 dbcAMP 使全局 H3K27me3 升高，这正是最需要位点特异性对照的情形。此外，一个启动子区仅用一对引物覆盖，"encompassing the pri-miR-1275 promoter region" 覆盖多宽、是否包含转录起始位点上游的 CpG 岛，均未说明。

### 荧光素酶实验只做了一个突变体、一个剂量

Figure 4D 的结果是 "the miR-1275 mimic reduced the luciferase activity of DBTRG-05MG cells containing the wild-type luciferase plasmid by 40% while having no impact on cells containing the mutant plasmid"，方法段给出的突变引物只有一条（"GCGGCTCGAGACCCAGCAACTCCAACTAACAAGAAACTCAGGGGGTTGGGGCAGTCTGGAGGGGC"），没有配对的反向引物，也没有列出被突变的碱基。40% 的抑制幅度在 3'UTR 报告体系中属于中等，文中未做 mimic 浓度梯度、未用 inhibitor 做反向验证、未在突变体中回补。更关键的是，GFAP 的内源调控只测了蛋白（Figure 4A、4B 的 Western），没有测 GFAP mRNA；若 mRNA 不变而蛋白下降，支持翻译抑制；若 mRNA 同向下降，则更可能是间接的转录效应，两种机制对"直接靶向"这一结论的意义完全不同，而这恰是本文没有做的那个实验。

### 无法核实（需补充材料）

四组小鼠成瘤后随机化的实施方式与分组时瘤体积的均衡性；重复测量 ANOVA 的球形性校正；25 μg 转染量的原始记录与实际转染效率（转染后 miR-1275 的过表达倍数全文未报）；52 个候选 miRNA 初筛的重复次数与形态学判读标准；21 个初筛阳性被逐一排除的数据；Tables 1、2 中 6 h 与 12 h 的样本定义与原始 reads；ChIP 的 IgG 对照、阴性区引物与 input 归一化；GFAP mRNA 水平；miR-1275 在 GBM 组织与正常脑组织中的表达差异；患者来源标本的知情同意与伦理审批（正文只写了动物伦理，未提人体材料审批）；GEO 两个登录号（GSE89745、GSE119161）分别对应 miRNA 测序还是 mRNA 测序；Figure 2 中各步的独立实验次数（图注只标 n=3）。

DeepSeek
