# IL-33 诱导的 TREM2⁺ 巨噬细胞经 CREG1-IGF2R 轴促进强直性脊柱炎的病理性新骨形成（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202500952，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 清除巨噬细胞同时阻断了关节炎本身，新骨减少无法归因

`Macrophages Accumulate and Play an Essential Role in Pathological Bone Formation` 一节写"Depletion of macrophages prior or post to arthritis induction significantly mitigated inflammation score and pathological new bone formation in the CAIA model"，讨论也承认"preemptive depletion of macrophages prior to arthritis induction arrested the onset of arthritis"。这句话对本文的因果链是致命的：CAIA 是抗体加 LPS 诱导的炎症模型，巨噬细胞是关节炎的启动细胞，先把它们清掉，关节炎症根本不发生，新骨自然少。此时"新骨减少"是"炎症减轻"的下游结果，而不是"巨噬细胞直接促骨"的证据。要区分这两条路径，需要在新骨形成启动之后（例如造模第 10–14 天）再做清除，并在炎症评分匹配的前提下比较新骨体积；`Figure 1N–P` 只给了 PBS 与氯膦酸两组的对比，没有给出"炎症相当而新骨不同"的分层。

### 全身给药敲低，却把结论写在巨噬细胞名下

`Mouse Strains and Model` 一节写"shIL‐33 and shCREG1 (100 µl i.v. twice a week)"，即尾静脉注射 shRNA 慢病毒的全身敲低。`TREM2+ Macrophages Promote Pathological New Bone Formation by Secreted CREG1` 一节据此写"To validate the functional relevance of CREG1 in vivo, we administered shCreg1 lentivirus via tail vein injection ... This led to a remarkable alleviation of pathological bone formation"。尾静脉给药的慢病毒会转导肝、脾与骨髓中的多种细胞，CREG1 在血管平滑肌、红系细胞与滋养层细胞中都有表达（讨论自己列举了这些），因此新骨减少不能归因于"TREM2⁺ 巨噬细胞分泌的 CREG1"。同样的逻辑问题出现在 shIL-33 上：IL-33 可由内皮、上皮与成纤维细胞释放，全身敲低后无法判断是哪一种细胞来源的 IL-33 在起作用。真正能支撑"巨噬细胞来源"的是巨噬细胞特异的 Cre（如 Cx3cr1-Cre 或 Trem2-Cre）配合 floxed 等位基因，本文没有做。

### 关键基因的缺失模型没有基因型与背景信息

`Mouse Strains and Model` 一节写"Trem2 knockdown (KO) mice were donated from Professor Nu Zhang's laboratory"，把 knockdown 与 knockout 混用，随后又写"wild‐type (WT) and Trem2‐KO C57BL/6J mice (male, 6 weeks)"。一只真正的 Trem2 敲除鼠应为 TREM2 蛋白完全缺失，而本文的全部表型论证都依赖"TREM2⁺ 巨噬细胞"这一群细胞的存在与功能；若该品系实为敲低（残余表达），"TREM2⁺ 巨噬细胞缺失导致新骨减少"就要打折扣。方法也没有给回交代数、遗传背景纯度、基因型鉴定引物与敲除策略，读者无法判断这只鼠与 DBA/1 背景的 CAIA 模型之间是否存在背景混杂（文中两套 CAIA 分别用 DBA/1 与 C57BL/6J，抗体剂量也不同，1.5 mg/20 g 对 4 mg/20 g）。

### 人体样本的分母在方法、图注与正文之间三套

`Patients` 一节写"Thirty‐two patients (15 with AS and 17 with non‐AS) were enrolled"，而图注给的是：`Figure 1J, K` 的 IHC 与半定量"n = 12 per group"，`Figure 1L, M` 的流式"n = 6 per group"，`Figure 2G, H` 的流式"n = 5 per group"，`Figure 2I, J` 的免疫荧光"n = 6 per group"，`Figure 4G, H` 的 CREG1 IHC 又是"n = 12 per group"。同一批 15 例 AS 与 17 例非 AS 组织，在不同图上出现 12、6、5 三种分母，正文没有任何说明。更关键的是对照组构成：非 AS 患者是"correction of scoliosis or spinal decompression of thoracic or lumbar stenosis"，其年龄、机械负荷与取材部位与 AS 患者的截骨部位不同，而本文把它们当作"age‐ and sex‐matched control"，只给了一句匹配声明，没有给年龄与性别的分布。

### 单细胞质控的方向写反了

单细胞部分的分选标准写"Cells for downstream processing and filtered out low‐quality cells and cell doublets were selected that had 1) a low number (<1000) of unique detected genes, and 2) a high mitochondrial content (10%) determined by the ratio of reads mapping to the mitochondria"。按字面读，这句话是在"保留"基因数少于 1000、线粒体比例高的细胞——恰好是通常被剔除的低质量细胞；作者的本意应是剔除这两类。这句话的方向错误使得整个 scRNA-seq 的细胞组成无法复核，而 `Figure 1C` 的"巨噬细胞是最丰富的免疫细胞"与 `Figure 2B` 的"TREM2⁺ 占巨噬细胞 58.96%"两个核心数字都建立在这次聚类之上。同一节还写"Expression values were then internally normalized to 10000 transcripts"，把 counts 写成 transcripts。差异基因的判定是"Wilcoxon rank sum test, requiring at least 1.28‐fold overexpression, expression in >25% of target cluster cells, and a p‐value < 0.05"，没有 FDR 校正。

### 统计方法在同一篇里有两套，且与图注不一致

`Statistical Analysis` 一节写"Differences between the two groups were analyzed using a two‐tailed Student's t‐test. One‐way analysis of variance with Tukey's post hoc test was used to compare differences between multiple groups. Inflammation scores were analyzed as repeated measurements with generalized estimating equations"，工具为 SPSS V.27 与 Prism V.7。但 `Figure 3F, G` 比较的是 CAIA 与 Trem2-KO 两组的 OSX⁺/OCN⁺ 细胞率，图注写"n = 5 per group. Student's t‐test"，而 `Figure 3J, K` 的共培养实验用了"One‐way ANOVA with Tukey's post hoc test"却只标 n 未标组数。全文没有样本量估算、没有随机化与盲法声明（组织学半定量由谁判读、是否知情均未写），也没有说明 `Figure 2C–F` 的四个时点（Day 0 到 Day 15）为何用单因素方差分析而不是重复测量模型。

### 共培养的分组只有"加与不加"，没有来源对照

`In Vitro Macrophages/Ligament Derived Progenitor Cells Co‐culture` 一节写"Fresh soft tissue from the dorsal surface of the hind paw from the CAIA mouse was collected 12 days after modeling ... The obtained macrophages 8 × 104 per well into 0.4‐µm pore inserts"。实验设计是"CAIA 来源的 TREM2⁺ 巨噬细胞 + LDPC"对"单独 LDPC"，`Figure 3I–K` 的茜素红、RT-qPCR 与免疫印迹都只比较这两组。缺的对照有两类：一是同批 CAIA 组织中去掉 TREM2⁺ 亚群后的巨噬细胞（用来证明促骨作用来自这个亚群而不是所有巨噬细胞），二是正常小鼠足爪组织的巨噬细胞（用来证明作用来自"病理状态"而不是"巨噬细胞"这一身份）。没有这两组，"TREM2⁺ 巨噬细胞促进成骨"实际只证明了"CAIA 病灶里的巨噬细胞能促进成骨"。`Figure 3J, K` 的统计用"One‐way ANOVA with Tukey's post hoc test"却只报告两组比较，也看不出第三组在哪里。

### 无法核实（需补充材料）

Trem2 品系的敲除策略、残余表达与回交代数；两套 CAIA 模型（DBA/1 与 C57BL/6J）的分工与抗体剂量差异的原因；巨噬细胞清除后炎症评分与新骨体积的分层数据；shRNA 慢病毒的转导效率与器官分布；人体样本的年龄性别分布与取材部位；scRNA-seq 的细胞数、测序深度与质控前后细胞数；bulk RNA-seq 与 scRNA-seq 的原始数据登记号。以上在 PMC 正文 HTML 与可见图注中均无法核实。

DeepSeek
