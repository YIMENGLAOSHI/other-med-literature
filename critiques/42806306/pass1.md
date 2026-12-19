# 中性粒细胞胞外诱捕网经线粒体 ROS 与钙信号障碍驱动脓毒症 CD4⁺ T 细胞功能失调（*Molecular Medicine*，2026）
证据基础：全文（*Molecular Medicine*，2026；DOI: 10.1186/s10020-026-01607-0，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 队列描述重复粘贴，Sepsis-3 的操作定义与全文使用的 SOFA 不相容

`## Human participants` 一节里，同一段话出现了两遍「50 例脓毒症患者」：「This study included 50 adult patients with sepsis and 31 healthy controls recruited from the Second Affiliated Hospital of Hebei Medical University. This prospective study enrolled 50 patients with sepsis from the Intensive Care Unit (ICU)」。紧接着「Sepsis was diagnosed according to the Sepsis-3 criteria to ensure consistency in NETs assays」出现了一次，隔两句又出现一次「Sepsis was diagnosed according to the Sepsis-3 criteria, which encompass abnormalities in temperature, heart rate, and respiratory rate」。前一句只提标准名称，后一句给出了具体内容，而这个内容与全文其余部分矛盾：摘要与结果反复使用 SOFA 评分（Sequential Organ Failure Assessment）作为疾病严重度指标，并把 MPO-DNA 与 SOFA 做相关分析；SOFA 是肝、肾、凝血、循环、神经与呼吸六系统的器官功能评分，不由体温、心率、呼吸频率构成。把 Sepsis-3 描述成三项生命体征的异常，既不是该标准的定义，也解释不了后文为什么 SOFA 能作为严重度的连续变量。

这一处不能算笔误，因为它关系到入组人群到底是什么。若按文中所写的「体温、心率、呼吸频率异常」入组，纳入的是全身炎症反应而非脓毒症；若按真正的 Sepsis-3（感染 + SOFA ≥ 2）入组，那么这 50 例的 SOFA 分布、器官功能障碍类型与感染部位都应当报告。全文对这三项一个字都没有，临床特征只有一句「Further details are provided in Table S1 and Table S2」，而补充表在 PMC 正文中不可获取。

### 动物实验的给药方案前后矛盾，且联合组与单药组的剂量不对等

`## CLP mouse model and treatment` 写「Twenty-four hours post-CLP, mice were administered intraperitoneal injections of DNase I (5 mg/kg body weight; cat. no. 10104159001, Roche), mitoTEMPO (2 mg/kg body weight; cat. no. SML0737, Sigma-Aldrich), or a combination thereof.」下一段却写「In the mitoTEMPO treatment group, mitoTEMPO (2 mg/kg) was administered intraperitoneally both preoperatively and 24 h post-CLP. In the combination treatment group, mitoTEMPO was administered following the same schedule, with an additional single intraperitoneal injection of deoxyribonuclease I (5 mg/kg) administered 24 h and 48 h after surgery.」

这里有三个互相冲突的点。第一，给药起点：前一段说全部在CLP 后 24 小时开始，后一段说 mitoTEMPO 在术前就给了一次。术前给药是预防，不是治疗，而全文的叙述框架是「治疗脓毒症」。第二，联合组的 DNase I 写了「a single intraperitoneal injection」却又写「administered 24 h and 48 h after surgery」，一次注射对应两个时间点，自相矛盾。第三，也是最实质的一点：若联合组确实在 24 小时与 48 小时各给一次 DNase I，那么联合组接受的 DNase 总量是 DNase 单药组（仅 24 小时一次）的两倍；同时联合组的 mitoTEMPO 给药时点与 mitoTEMPO 单药组相同。在这种设计下，「联合优于任一单药」这一结论无法归因于机制上的协同——它至少部分来自剂量的不对等。要证明协同，必须让联合组的每种药物剂量与对应单药组完全一致，并报告析因设计或至少是等剂量的三臂比较。

### RNA 测序没有报告样本数与生物学重复

`## Bulk RNA sequencing and functional annotation` 交代了建库试剂盒、测序平台（NovaSeq 6000，150 bp 双端）、比对工具（HISAT2 v2.0.4）、定量单位（TPM）与差异标准（|log₂FC| ≥ 2 且 FDR ≤ 0.05），技术细节相当完整。但全节没有出现一个数字：用了几位供者的 CD4⁺ T 细胞、每个时间点几个生物学样本、是否做了技术重复。`## Results` 随后报告「we identified 2,052 differentially expressed genes (1,412 upregulated, 640 downregulated)」，两个数字相加确实是 2,052，算术没有问题，但 2,052 这个数的分母完全未知。

这一缺失的后果很直接。若每个条件只有 1 个样本，PCA 上的「distinct global transcriptome profiles」只是三管 RNA 的差异，无法与个体间变异区分；若是 3 对 3，则应在方法中写明并给出检验的自由度。文中还把 PCA 结果与两篇他人文献并列引用（「(Parackova et al.; Kaltenmeier et al.) (Fig. 5A)」），把自家数据的图注挂上他人引文，进一步模糊了「这是本文的结果」与「这是文献的结论」的界线。

差异分析工具的选择也需要说明：limma 原为芯片设计，用于 RNA-seq 的 TPM 值时通常需要 voom 变换或改用 limma-trend、DESeq2、edgeR。文中只写「Differentially expressed genes (DEGs) were identified using the limma package in R」，没有说明是否做了 voom 转换、是否过滤低表达基因。对 2,052 个 DEG 这样一个数量偏大的结果，预处理细节会显著影响结论。

### NETs 的制备、浓度与体内暴露量之间没有可换算的桥

`## In Vitro induction of NETs` 用三种诱导剂制备 NETs：PMA（100 nM，4 小时）、LPS（30 μg/mL，4 小时）与 50% 脓毒症患者血清（8 小时），随后 400 × g 离心去细胞、18,000 × g 离心 10 分钟收集上清。功能实验中的用量是「SS-NETs (5 μg/mL, based on dsDNA concentration)」，作用 3 天。这里有几个未被处理的问题。第一，NETs 制品不是纯 DNA，它同时含有组蛋白、MPO、NE 与残余诱导剂；PMA 是强效的蛋白激酶 C 激活剂，能直接改变 T 细胞的氧化还原状态，而文中没有洗去残余 PMA 的步骤，也没有用「同等浓度 PMA 单独处理」作为对照。第二，DNase I 预消化被用作特异性对照，这一步做得好，但 DNase 只能去除 DNA 骨架，不能去除组蛋白与中性粒细胞颗粒蛋白，因此「DNase 可逆转」只证明 DNA 骨架是必要成分，不证明整个效应来自 NETs 这一结构。

第三，也是最关键的一处：人体血浆 dsDNA 在结果中写作「Control vs. Sepsis: ... plasma dsDNA [0.638 vs. 1.491, P < 0.001]」，两个数字没有单位。没有单位就无法与体外的 5 μg/mL 对照，也无法判断体外使用的浓度是生理暴露的 1 倍、10 倍还是 100 倍。同一段里 MPO-DNA 与 NE-DNA 也给了数值（1.570 vs. 3.508、1.781 vs. 3.474）而无单位，这类指标通常是吸光度或相对单位，本可以直接标注。

### 统计报告只给阈值不给量，多个关键比较没有样本量

`## Statistical analysis` 写得很规范：Shapiro–Wilk 检验正态性、Levene 检验方差齐性、正态用 t 检验或单因素方差分析加 Tukey、非正态用 Mann–Whitney 或 Kruskal–Wallis 加 Dunn、相关用 Pearson 或 Spearman、分类变量用卡方。问题出在结果侧。全文的比较几乎全部只写「P < 0.05」「P < 0.001」或图注里的星号，没有给出确切的 P 值、没有效应量、没有置信区间。图注中的 n 也不齐：Fig. 1G–I 标「(n = 4) and sham group (n = 4)」，Fig. 3C 为「sham (n = 4), DNase I (n = 4), CLP (n = 4), and CLP + DNase I (n = 4)」，Fig. 7B 为「(n = 8)」，而 Fig. 4、Fig. 5、Fig. 6 的多组比较没有任何 n。

以 n = 4 的四组比较为例，方差分析后做 Tukey 校正，要检出中等效应量（f ≈ 0.4）的统计功效大约只有三成；在这样的样本量下得到「无显著差异」的结论（例如「mito-TEMPO 不影响 NETs 形成」）并不等于不存在效应。Fig. 1B 的相关分析写「(n = 50, R.2 = 0.4874, P < 0.001)」，R.2 应为 R²，且 R² = 0.4874 意味着相关系数约 0.70——一个循环 DNA 标志物与 SOFA 的相关达到这个强度，在 50 例的横断面样本里属于偏高的值，而作者没有做任何校正（年龄、感染部位、肾功能、是否使用血管活性药物），也没有报告散点图的分布形态。

此外，生存分析只写了「Survival curves of mice monitored for 7 days ... (n = 8)」，没有说明用的是 log-rank 还是 Wilcoxon，也没有给出任何生存曲线的 P 值；而摘要写「the combination significantly improved 7-day survival compared with monotherapy or vehicle」，这个 significantly 在全文中找不到对应的检验统计量。

### 无法核实（需补充材料）

50 例脓毒症患者与 31 名对照的感染部位、病原体、SOFA 分布、血管活性药物使用、28 天死亡率；Sepsis-3 的实际执行方式；Table S1 与 Table S2 的内容；RNA-seq 的样本数与生物学重复；limma 是否做 voom 转换；NETs 制品中残余 PMA 与 LPS 的浓度；人血浆 dsDNA 的单位；体外 NETs 浓度的选择依据；mitoTEMPO 在 Jurkat 细胞实验中的浓度；各组小鼠的确切 n 与随机化方法；生存曲线的检验方法；CD8⁺ T 细胞钙流实验的样本量与统计结果；Treg 比例的检测方法与 gating 策略。以上均无法从正文核实。

DeepSeek
