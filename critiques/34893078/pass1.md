# 应用纳米孔测序快速鉴定呼吸机相关性肺炎相关病原体（*Respiratory Research*，2021）
证据基础：全文（*Respiratory Research*，2021;22:310；DOI: 10.1186/s12931-021-01909-3）

## 第一遍：研究方法与统计

### 病例定义在相邻两句里自相矛盾

Methods 的 "Patients and group definition" 先写 VAP 的判断标准："Chest X-ray or CT showing new or progressive inﬁltrating, consolidation, or ground glass shadows, accompanied by 2 or more of the following—temperature over 38 °C, purulent airway secretion, and white blood count above 4–10 × 109/L"。紧接着的下一句是 "Those suspected of having VAP were deﬁned as meeting at least one of the 4 criteria"。前一句要求"影像 plus 至少两项"，后一句只要"四项里满足一项"。两句给出的是两个宽窄完全不同的人群，读者无法判断最终 83 例按哪一套纳入。同一句里还有一处单位问题："white blood count above 4–10 × 109/L" 把参考区间（4–10）当成了阈值，"above 4–10" 在语义上不成立。这三处合在一起，使入组条件不可复现；而对一项以"敏感度/特异度"为核心输出的研究，人群定义直接决定分母。

### 参考标准把被测方法写进了"真值"

Fig. 7 给出判定规则："Meeting one of the following conditions indicates that pathogens exist: 1). Microbiology culture positive; 2). qRT-PCR positive; 3). qRT-PCR suspected with metagenomic sequencing positive or suspected"。第 3 条把 metagenomic sequencing 的结果纳入"病原存在"的定义，而被评价的正是 metagenomic sequencing 本身。这是诊断准确性研究里最典型的 incorporation bias：当金标准包含指标试验时，指标试验的敏感度会被系统性抬高、特异度会被压低，且无法通过统计方法校正。更直接的后果是 Table 4 的三列不可比——qRT-PCR 本身是参考标准的一部分，它的 90.29% 敏感度几乎是被定义出来的；测序的 89.15% 中有一部分也来自第 3 条的自我确认。Table 4 的整张表因此不能读作三种方法的平行比较。

### 阳性阈值在同一批 83 例上反复试选

Discussion 自陈："In this study, we modiﬁed the criteria for several times, and found that the deﬁnition of 'pathogen reads over 1 read and 1% of all pathogenic genome' to deﬁne positive and 'pathogen only have 1 read but over 10% of all genomics' to deﬁne suspect had best sensitivity and speciﬁcity. But this deﬁnition is only used in this study"。阈值的设定依据是"在同一批数据上表现最好"，且没有独立验证集。这类做法会使报告出来的敏感度与特异度带上乐观偏倚，偏倚大小取决于试了多少种组合，而文中只写 "several times"，没有给出试过的阈值清单。作者在局限性里承认"是否适用于其他数据仍需研究"，态度是诚实的，但 Table 4 与摘要的数字仍以这套调优后的阈值呈现，读者无从折价。

### 培养与测序用的不是同一份标本

Sample collection 写 "2 ETAs from patients suspected of having VAP were collected within 24 h: one was used for microbiology culture in the clinical laboratory of PUTH, and the other was taken to our laboratory for further research"。这意味着"配对"只发生在患者层面，不发生在标本层面：两份吸引物在气道内的取材位置、黏稠度、宿主细胞比例都可能不同。Discussion 把培养阳性而测序阴性的病例归为 "sampling error"，并引 Dickson 等关于气道菌群空间分布的研究——这个解释本身是合理的，但它同时否定了 Table 4 的配对逻辑：如果两份标本可以不同，那么"测序漏检"与"培养取到了另一个部位"就无法区分，逐病原的敏感度与特异度也就失去了配对比较的意义。

### 三个阶段的分母不同，低质量子集被外推到全体

研究分三步：第一步 12 例（其中只有 S01、S02、S03 三例做了去宿主与不去宿主的测序比较）；第二步 29 例 "low-quality DNA samples (OD value 260/280 or 260/230 were out of 1.8–2.0)"；第三步全部 83 例。第二步的 29 例是按 DNA 质量筛出的子集，用它得出 "average sensitivity: 85.8% vs. 86.35%, average speciﬁcity: 100% vs. 91.15%"，再据此推荐"非 PCR 建库为首选"。问题在于：这 29 例的质量分布与其余 54 例不同，而结论要推广到 83 例。摘要把 85.8%/86.35% 与 89.15%/37.77% 并列陈述，却不标注两者分母不同（29 与 83）、人群不同（低质量 vs 全部）。三套数字并列而不标分母，读者极易把它们读成同一队列的不同侧面。

### 没有做分析灵敏度，标准菌株只用于"损耗"比较

"Positive control strains collection" 一节说明 7 株标准菌（ATCC 与 PUTH 临床分离株）被调成 "4.5 McFarland (McF)" 悬液，用途是 Table 2 的"皂素去宿主是否同时损耗细菌"的 qPCR 比较。全文没有做梯度稀释后的测序，因此没有 reads/CFU 的检出下限，也没有加标回收率。缺少分析灵敏度会带来一个直接后果：Table 4 里"培养阳性、测序阴性"的病例（K. pneumoniae S11；P. aeruginosa 与 A. baumannii S40；以及 S44、S45、S55、S63、S23、S43）无法区分"病原确实不在标本里"与"丰度低于本流程的检出限"。对一个宣称"5–6 h 出结果"的方法，检出限是必须先给参数。同样缺失的是对 qRT-PCR 这一路对照的性能描述：方法节只写 "qRT-PCR was used to conﬁrm 7 identiﬁed pathogens in this study"，引物在 Additional file 1 Table S1，但没有给出每个靶标的扩增效率、检出限与阴性判定阈值（Fig. 7 只给了 "CT value < 30" 这一条），因此 qRT-PCR 被当作参考标准的一部分时，它自身的可靠性也没有被评估。

### 无法核实（需补充材料）

最终 83 例按哪一套 VAP 定义纳入；阈值试选的完整清单与每次试选的性能；两份 ETA 的取材部位与时相差异；29 例低质量子集的基线特征与其余 54 例的比较；reads/CFU 的检出下限与加标回收实验；每例的测序读长、总 reads 与病原 reads 数；Kraken2 所用数据库的名称、版本与置信阈值——正文与可见图注均未提供，本批判无法核实。

DeepSeek
