# KLF4 通过抑制上皮–间质转化减轻肺纤维化（*Scientific Reports*，2017）
证据基础：全文（*Scientific Reports*，2017；DOI: 10.1038/s41598-017-14602-7）

## 第一遍：研究方法与统计

### 五例病人配五例"癌旁正常肺"，图注却写 N = 4

Results 起句是 "lung tissue sections from 5 IPF patients and 5 lung cancer adjacent normal tissues were acquired to undergo immunohistochemistry staining"，Fig. 1 图注却写 "The values were expressed as mean ± SD. N = 4 for each group. ***P < 0.001 by t-test."。正文与图注在样本量上直接冲突，读者无法确定 Fig. 1C 的定量到底基于四例还是五例。更根本的问题在对照的选择：癌旁肺来自肺癌切除标本，虽然形态学上"正常"，但存在肿瘤场效应、吸烟暴露与年龄构成的系统差异，用它代表健康肺组织是一个需要论证的近似。文中没有给出两组病人的年龄、性别、吸烟史与肺功能，也没有说明 IPF 的诊断分期与取样部位。此外，Fig. 1C 以 IRS 评分定量，而 IRS 的两位评分者一致性、阈值选取都没有交代，这类半定量评分在没有盲法时很容易偏向预期方向。

### 转基因小鼠的启动子从未交代，全身过表达被当作"上皮 KLF4"

Methods 写 "Mice with overexpression of KLF4 were constructed by injection of plasmid DNA of KLF4 into zygote of FVB mouse following standard pronuclear injection by Cyagen Biosciences"，随后只有 "Positive founders were identified by PCR" 与一对引物序列。哪一段启动子驱动 KLF4、插入拷贝数、使用了哪一个建系、表达是否受内源调控，全部缺失。原核注射加随机整合得到的通常是全身性过表达，而结论句写 "Epithelial KLF4 is a promising potential target"，把全身转基因的效果直接归给气道上皮。要支持这一限定，至少需要上皮特异的启动子（如 CC10 或 SPC 驱动）或在蛋白水平证明肺上皮富集。另一个可检验的推论是：若过表达是全身性的，血管内皮、成纤维细胞与炎症细胞同样高表达 KLF4，而这些细胞在纤维化中的作用未必同向，方向相反的效应会互相抵消或叠加，使整体表型难以归因。

### 2×2 设计被拆成两两 t 检验，交互项从未估计

实验结构是四个格子：野生型/转基因 × 盐水/博来霉素，Fig. 2C–F 的 H&E、Masson、Ashcroft 评分与羟脯氨酸都在这四组之间比较，图注写 "The values were expressed as mean ± SD from N = 5 in each group. *P < 0.05 and **P < 0.01 by t-test."。要回答"过表达是否减轻博来霉素所致纤维化"，正确做法是双因素方差分析并检验交互项，而不是四次两两比较。两两 t 检验既无法区分"主效应"与"交互"，也没有对六次比较做任何校正；若交互项不显著，所谓"减轻"就可能只是转基因组基线偏低所致，而本文没有报告基线差异。以 Ashcroft 评分为例，四个格子里到底检验了哪两对，读者无法从星号位置反推；若只比较"转基因+博来霉素"与"野生型+博来霉素"，那么交互项是否成立仍需单独检验，而这一步从未出现。

### 误差的离散度在方法与图注之间换了定义

Methods 的 Statistical Analysis 写 "Data are expressed as mean ± SEM"，Fig. 1、Fig. 2、Fig. 3 的图注却一律写 "mean ± SD"。SEM 与 SD 在同一批数据上相差根号 n 倍，n = 5 时相差约 2.2 倍；误差棒用哪一个，直接决定读者对组间差异幅度的判断。这种冲突在全文三处图注中一致出现，说明不是单次笔误，而是方法与图注分别成稿后未统一。统计学描述的不一致会让读者无法重算任何一次比较，也使"*P < 0.05"的可信度打折。按惯例，描述性统计用 SD、推断性图形用 SEM 是一种可行选择，但需要前后一致并在图注注明；方法与图注各写一套，读者只能靠猜测判断误差棒代表什么。

### 动物实验缺随机化、盲法与样本量依据

Methods 写 "Male FVB mice with an average weight of approximately 25~30 g and aged from 8~11 weeks were intratracheally instilled with saline or 5 mg/kg of bleomycin on day 0 and 8. Mice were killed on day 21. Experiments were carried out using 5–7 mice per group."。没有随机化方法，没有说明 Ashcroft 评分由几人、是否盲法完成，没有样本量估算，也没有排除标准。Ashcroft 评分是半定量目测评分，评分者对分组的知情程度足以左右结果；羟脯氨酸虽为客观生化指标，但每组 5 至 7 只的规模只能检出较大的效应。文中"5–7"这一区间本身也说明实际每组动物数不齐。博来霉素在 day 0 与 day 8 各给一次，这一双次给药方案比单次给药更接近慢性损伤，但文中没有说明为何选 5 mg/kg、为何在第 21 天处死，也没有剂量探索数据，而读片时间点会直接影响纤维化评分的高低。

### EMT 的定量只有两个孤立百分比，计数规则不明

Results 写 "It is estimated that approximately 10% of cells undergoing EMT, characterized by positive staining of both epithelial and mesenchymal phenotype markers colocalized in the lungs"，随后写 "The proportion of cells undergoing EMT in lungs of bleomycin-induced pulmonary fibrosis model with overexpression of KLF4 was about 3.8%"。Methods 只交代 "at least 5 visual fields were included in each section" 与 "The number of cells and double-staining positive cells were manually counted"，没有说明每视野总细胞数、双染判定的阈值、是否设单标对照以排除通道串色、是否有两人独立计数及一致性检验。10% 与 3.8% 这两个数因此不是可复算的比例，而是两次目测的结论。更关键的是，E-cadherin 与 fibronectin 双阳性并不等于细胞发生了谱系转化：纤维化肺组织中的肌成纤维细胞本身可表达 fibronectin，E-cadherin 在部分间质细胞中也有低水平表达，双染阳性很容易由邻近细胞的信号叠加造成。缺少单标对照与共聚焦 z 轴层扫，这个数字的可解释性有限。

### siRNA 的细胞类型在方法与结果之间不一致

Methods 写 "The double-strand RNAs (100 nM) were transfected into A549 cells with lipofectamine 2000"，Results 写 "we transfected AECs with KLF4 siRNAs or control siRNA"，Fig. 5 的全部 knockdown 数据标注为 AECs。A549 是肺癌细胞系，AEC 是原代肺泡上皮细胞，两者的 KLF4 基线、TGF-β 反应性与转染效率都不同。文中只给了一条 siRNA 序列，验证仅到 mRNA 水平（"KLF4 siRNA was shown to efficiently decrease KLF4 mRNA level"），没有蛋白水平验证，没有第二条独立序列，也没有回补实验。以单序列加单层验证支撑"内源 KLF4 的作用"，强度不足。若 siRNA 确实做在 A549 上，Fig. 5 的结论只能说明 KLF4 在肺癌细胞系中的作用；若做在 AEC 上，则 Methods 的写法有误。两种情况下作者都需要更正其中一处，并补上蛋白水平的敲低验证与第二条独立序列。这一处矛盾若不更正，读者无论按 Methods 还是按 Results 引用，都会误判结论的适用范围。

### 无法核实（需补充材料）

IPF 与对照病人的年龄、性别、吸烟史、分期与取样部位；Fig. 1C 究竟基于四例还是五例；转基因构建的启动子、拷贝数与建系信息；四个格子比较所用的具体检验与交互项；每组实际动物数；Ashcroft 评分的评分者人数与盲法；双染计数的总细胞数与单标对照；siRNA 实验所用细胞类型与蛋白敲低效率——正文与所附材料均未提供，本批判无法核实。

DeepSeek
