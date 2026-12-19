# 慢性眼压升高小鼠初级视皮层的突触与树突棘被消除（*Neural Regeneration Research*，2026）
证据基础：全文（*Neural Regeneration Research*，2026；DOI: 10.4103/nrr.nrr-d-24-00394，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复核性

### 讨论把 Otx2 的方向写反了

结果段列出十个显著基因："five significantly upregulated genes (Mst1, Tmem30c, Pde6g, Zfp82, and Fpr2) and five significantly downregulated genes (Gprc5d, Otx2, Lhx8, Lpar5, and Krt8)"，Otx2 属于下调组。到了讨论，同一批数据被写成 "Our RNA-seq findings indicated Otx2 upregulation in the contralateral V1 region, implying a potential self-regulatory process in V1 after synaptic and dendritic spine loss"。上调与下调是相反的结论，而作者据此推出的"自我调节过程"完全依赖"上调"这一方向：Otx2 上调 → PV 中间神经元成熟 → 稳定突触结构 → 阻止进一步可塑性。若 Otx2 实际是下调，推论应当反过来（PV 网络失稳、可塑性被打开），整段解释需要重写。这不是排版错误，因为它连带改变了机制解释的方向，且讨论中此后再未回到原始数据核对。

### 方法段出现一个不存在的药名

造模一节写 "topicalamide (5 mg/mL, Shenyang Xingqi Pharmaceutical Company, Shenyang, China) was administered for pupil dilation"。散瞳药是 tropicamide（托吡卡胺），"topicalamide" 不是任何药物名称——字面上它是"局部用酰胺"的意思。在一段描述前房注射的关键操作里出现这种错误，会让复现者不确定到底用了什么药、浓度是否 5 mg/mL（托吡卡胺常用 0.5%–1%，即 5–10 mg/mL，数量级尚可）。同段还有 "procaine hydrochloride (5 mg/mL, Alcon, Shenyang Xingqi Pharmaceutical Company)"，把两个不同的生产商并列写在同一个括号里，来源信息自相矛盾。

### 拼写与语法错误贯穿全文

摘要第二句 "leading to axonal transport dysfuntion"（dysfunction）；图注中 "Alexa Flour 488"（应为 Alexa Fluor，至少在 Figure 2 与 Figure 4 的图注中各出现一次）；Figure 4 的缩略语表写 "IF: immunofluorescene"（immunofluorescence）；讨论写 "the neuroactive ligand‒receptor interaction signaling pathway identified via KECG analysis"（应为 KEGG）；统计一节写 "A two-tailed P value less than 0.05 was considered to be statistically significance"（应为 significant）；文末 "Additional file: : IOP curves of both eyes"（双冒号）。这类错误单看都不影响结论，但本文的图注承担了大量方法与统计信息（尺寸阈值、n、检验方法），读者必须逐字阅读，错误的密度因此成为实际障碍。

### "去薄的颅骨窗"实际上是开颅

双光子一节写 "a thinned-skull window measuring 3 mm in diameter was generated employing a high-speed drill, followed by delicate extraction of the thinned portion of the skull using microforceps. The dura was then gently removed with microforceps to enable imaging"。把颅骨薄化后整片取出、再撕去硬脑膜，这已经是一次开颅（craniotomy），而不是文献中通常所说的 thinned-skull preparation（保留完整颅骨与硬脑膜）。命名的差别不是文字问题：开颅去硬脑膜会带来局部炎症、脑搏动与光学质量的改变，而"thinned-skull"这一术语在读者心中对应的是创伤更小的另一种制备。作者在方法里如实描述了操作，但用了一个与其不符的名字，容易在二次引用时被误传。

### 眼压没有绝对值，图示也不能替代

全文关于眼压只有 P 值与"峰值""回落"的定性描述，没有一处 mmHg 数值。Figure 2B 是一条眼压曲线，但正文既没有给出基线值与峰值，也没有给出两组的差值。对模型论文而言，这是最基础的一组数字：读者需要知道模型把眼压从约多少升到约多少、维持多久、回落到什么水平。缺了它，"慢性高眼压"这个标签无法被量化，也无法与其他微珠模型或 DBA/2J 模型比较。

### 一处没有检测却下了结论

讨论写 "The lack of observable changes in neuronal density may be attributed to the fact that the neurons were in the early stages of injury and exhibited no notable signs of apoptosis or necrosis"。全文只做了 NeuN 染色计数，没有 TUNEL、没有 caspase-3、没有 PI 或 Fluoro-Jade 染色，也没有形态学的凋亡特征描述（核固缩、凋亡小体）。因此"没有明显的凋亡或坏死迹象"这一句在数据上没有依据；作者真正能说的是"NeuN 阳性细胞数未减少"。这一区别在神经退行性研究的语境里很重要，因为神经元胞体缩小而数目不变，既可能是可逆的萎缩，也可能是凋亡尚未完成、NeuN 表达已下调的早期阶段——后者恰恰无法用 NeuN 计数排除。

### 数据可得性与补充材料

文末写 "All data relevant to the study are included in the article or uploaded as Additional file"，而实际提供的附加文件只有一项："IOP curves of both eyes in the OHT and NC groups"。本文做了 RNA-seq（Illumina NovaSeq 6000、HISAT2、DESeq2、KEGG 富集），却没有给出任何公共数据库的登记号（GEO、SRA 或 GSA）。在 2026 年发表的论文中，转录组原始数据不登记属于明显的规范缺口：读者无法复核差异基因列表、无法重跑富集分析，也无法验证讨论中关于 Mst1 与 Otx2 的那两个关键判断（其中一个方向已经写反）。作者贡献与基金信息在抽取文本中也未见，无法判断是原文缺失还是抽取遗漏。

### 值得肯定的规范要素

按该刊体例，本文有几处做得规范：动物来源、许可证号（"SCXK (Su) 2023-0009"）、饲养条件、麻醉剂与剂量（Avertin 250 mg/kg）都写明；伦理声明给出了具体的批准号与日期（"approval No. Z2021004; approval date: June 8, 2021"）以及所遵循的 ARVO 眼科与视觉研究动物使用声明，这在眼科论文里是标准做法；两性动物都被纳入（"Wild-type C57BL/6J mice of both sexes"），比只用雄性的研究更接近人群；影像参数（920 nm、25×/1.05 NA 水镜、2048×2048、0.75 μm Z 步进）与棘的判定规则（"A spine was classified as a different or new spine if it deviated by more than 0.7 µm"）都写得足以复现；突触计数的尺寸阈值（VGlut1 0.25–2.2 μm²、PSD95 0.35–1.8 μm² 等）也逐一列出。这些细节说明作者具备写清方法的能力。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，非出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法凭版式判断所见是出版方定稿还是接收后未排版的稿件。正文未交代该刊的同行评审模式（开放评审、单盲或双盲），也未附评审历史或作者回复，评审过程无法核实。文中未见预印本声明、勘误或版本更新说明；考虑到讨论中 Otx2 的方向与结果段相反，若后续有更正，本批判所据文本无法反映，此项无法核实。可以确认的是文章带有伦理批号、利益冲突声明、编校人员署名（C-Editor、S-Editors、L-Editors、T-Editor）与数据可得性声明，符合该刊正式发表版本的体例。

DeepSeek
