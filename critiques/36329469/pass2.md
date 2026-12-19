# 人体各部位由人内源性逆转录病毒转录的 hervRNA 图谱（*Genome Biology*，2022）
证据基础：全文（*Genome Biology*，2022；DOI: 10.1186/s13059-022-02804-w）

## 第二遍：证据强度、偏倚与结论边界

### 拿筛选过的子集去比未筛选的全体

正文写 “the median expression levels of hervRNAs varied from 1.56 to 3.16 TPM … obviously higher values than those of lncRNAs (median: 0.72–1.93 TPM)”，这个比较的两端并不对称：一侧是 13,889 个已经通过“半数样本 count>5 且 TPM≥0.1”门槛的位点，另一侧是全库 lncRNA 的完整分布。被门槛刷掉的一定是低表达者，剩下的中位数自然上移。用同样的逻辑还能反过来说“hervRNA 占多聚腺苷酸化转录本的比例仅 0.19–1.91%，远低于蛋白编码基因的 45.89–95.98%”——同一组数据，换一个统计量得出相反的印象。真正能支撑“生理条件下丰度可观”的做法，是把 HERV 全体（含未过门槛者）与 lncRNA 全体放在同一门槛下比较，文本没有这样做。

### 只保留唯一比对，等于系统性地删掉年轻家族

方法与讨论都承认只保留唯一比对到 HERV 位点的转录本，“multiple-mapping transcripts … were difficult to be assigned to a specific locus and thus dismissed”。分类结果正是这条规则的影子：13,889 个位点中 solo-LTR 8,139 个（58.6%），full-length 仅 718 个（5.2%），嵌合 1,838 个，截短 3,194 个。solo-LTR 序列短、拷贝少、最容易唯一比对；年轻的、多拷贝的家族最容易被丢弃。而全文最醒目的两个家族级判断——“睾丸特异位点显著富集 LTR12C 家族（P<2.2×10−16）”与“皮肤族裔差异位点中 51 个属 HERV-K 家族”——恰好都落在被删得最狠的那一类上。当偏倚的方向与结论的方向一致时，这个结论不能算独立证据，只能算“在可唯一比对的子集里观察到”。

### 疾病关联是一条三级漏斗，每级都换了分母

路径可以逐段数出来：cis-ervQTL 在 22 个复杂疾病的 GWAS 汇总统计中做富集（Fisher 精确检验，BH 校正），得到 19 个相关疾病；再用 coloc 得到 102 个 hervRNA 对应 15 个疾病；接着“剔除 68 个与七种自身免疫病相关的位点”，最后按“最具生物学相关性的部位”留下 12 个（精神分裂 4、双相 2、抑郁 1、ALS 1、房颤 3、冠心病 2）。前两级还有明确的统计规则，第三级完全是判断。coloc 的 PP4>0.9 只说明两个性状共享同一个可信因果变异，既不表示 HERV 表达变化在疾病之前，也不排除这个变异其实通过邻近宿主基因起作用——文本自己写明这些位点“one is inserted in the disease-associated host gene and half reside at the antisense region”。共享信号与因果中介之间，隔着一步没有做的实验。

### 所谓“验证”是同一管线的自我重复

1,000 Genomes 的 372 个类淋巴母细胞样本跑出 473 个表达 HERV，其中 93% 在 GTEx 的 EBV 转化淋巴细胞中也能检出，表达量高度相关（Fig 1b）。这是同一套组装—定量流程在两个数据集上的自洽性检验，用的还是同一种细胞。真正的实验验证只有两小批：5 个位点做全长 RT-PCR 加 Sanger 测序（Fig 1c，凝胶条带），另外 5 个位点做 RT-qPCR（Fig 1d），全部在同一株 HSF 细胞系（CTCC-003-0165）里完成。它能证明“管线没有系统性造假”，不能证明这 13,889 个位点在别的实验室、别的平台、别的个体上也成立。

### 结论段里最远的一步没有对应数据

讨论把“小鼠 ERV 慢性激活与海马依赖的记忆损伤相关”（引文 48）推成 “hervRNAs may also exert functions in human memory and cognition”，又由小脑富集与 ALS 关联推成 “hervRNAs may be involved in cerebellum function”。本文没有任何行为学或认知表型的测量，唯一的敲低实验是在 HSF 细胞系里做 3 个重复。这两句放进“待检验的假说”是恰当的，放进结论段就成了没有锚点的主张。同样，“HERVs are physiologically important rather than constitute ‘junk DNA’”这一判断，靠的是表达图谱加共表达网络，属于功能推断而非功能证明。

### 跨项目的比较没有做批次处理

HERV_00001450 在胶质母细胞瘤中降低的依据是 TCGA-GBM（肿瘤 165 例、正常 5 例）与 GTEx 正常样本合并后做 Wilcoxon（P<2.2×10−16）。正常侧只有 5 例，且来自另一个项目、另一套建库与测序流程；TPM 是样本内归一化，跨项目不可直接并列。文中没有 ComBat 之类的校正，也没有把 5 例 TCGA 正常样本单独呈现。这个比较在方向上或许成立（肿瘤去分化、HERV 沉默），但现有写法把两个项目的差异也算进了“GBM 与正常”的差异里。

### 摘要一句话里同时抬高与降级

摘要的原话是 “we elucidate that the dysregulation of expressed HERVs might be associated with various complex diseases”。“elucidate”对应的是富集分析加共定位，属于关联层面的统计信号；“might be associated”又退回到最弱的表述。同一句里既宣称阐明、又限定为可能，读者无从判断作者自己把证据放在哪一级。更贴合的写法是“在 22 个 GWAS 中观察到 cis-ervQTL 与疾病风险变异的共定位信号，提示表达失调可能与这些疾病共享遗传基础”，把动词压回到数据能承受的高度。

### 无法核实（需补充材料）

coloc 分析中每个位点的 PP4 分布与敏感性阈值（是否试过 0.8、0.95）；富集分析里背景变异集的匹配维度与实际样本量；家族分类时是否对 mappability 做过校正；TCGA 5 例正常样本的来源、批次与病理确认；认知与小脑功能假说是否有任何未发表的行为学数据；HSF 细胞系之外是否有第二个细胞系的重复——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
