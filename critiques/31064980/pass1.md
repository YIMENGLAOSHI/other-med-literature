# miR-181a-5p 与 miR-181a-3p 协同抑制血管炎症与动脉粥样硬化（*Cell Death & Disease*，2019）
证据基础：全文（*Cell Death & Disease*，2019；DOI: 10.1038/s41419-019-1599-9）

## 第一遍：研究方法与统计

### 同一篇里的 n 在 5、6、7 之间来回换

Figure 2 的图注对 b、c 两个面板写 "n = 5"，对 d、e、f、g 写 "n = 6"；正文在描述斑块面积时又写 "19.1 ± 0.7% vs. 49.8 ± 3.6%, p < 0.01, n = 6 in each group" 与 "0.24 ± 0.02 mm2 vs. 0.53 ± 0.04 mm2, p < 0.01, n = 6 in each group"。Figure 3 写 "n = 6 per group"，Figure 6 写 "N = 7 per group"，Figure 7 的 a、b 写 "n = 5"、j 写 "n = 6"。同一批动物在不同终点上被取了不同数目，可能是组织取材失败，但正文没有说明任何剔除；五个数字也没有一处配有样本量估算或效应量假设。对以"斑块面积减少六成"为核心结论的动物实验，n 的来源与剔除规则是可复现性的第一项。

### 递送方式在方法一节里出现三种互相排斥的写法

"Animal experiments" 先写 "an equal volume of atelocollagen and miRNAs was mixed to form complexes according to the manufacturer's instructions"，紧接着写 "adenovirus expression of negative control, miR-181a-5p mimics or miR-181a-3p mimics (Genepharma Co. Shanghai, China) were injected intravenously to the mice twice a week for the last 4 weeks"。前者是核酸-胶原复合物，后者是腺病毒表达载体，同一段里两种制剂并存；而 Figure 7 的 e、j 面板又把体内试剂称作 "agomir"。全文没有给出任何一次注射的核酸量（µg/只）、腺病毒滴度（PFU/只）、注射体积或每只小鼠的总给药次数与累积剂量，也没有检测内皮细胞的转染/感染效率，只报了一个终点指标——主动脉内膜的 miR-181a-5p 升高 3.1 倍、miR-181a-3p 升高 2.3 倍（Figure 2b、2c）。三种制剂若真的混用，各组的可比性就无法成立。

### "协同"需要的交互检验，全文没有做

Results 最后一节比较四组：对照、miR-181a-5p 单转、miR-181a-3p 单转、两者共转（Figure 8a–d），结论是共转 "exerted more profound inhibitory effects ... than single miRNA mimic"，摘要与题目进一步写成 "cooperatively" 与 "synergistic effects"。判定协同至少要做双因素方差分析并报告交互项，或用析因设计检验"1+1>2"；本文的 Statistical analysis 只声明 "an unpaired two-tailed Student t test or one-way analysis of variance (ANOVA) followed by Bonferroni's multiple comparison post hoc test"。单因素方差分析加两两比较只能说明"共转组低于任一单转组"，这在两个作用于同一通路不同节点的 miRNA 之间是意料之中的叠加，不能区分相加与协同。Figure 8 的四个面板也都没有给出交互项的 P 值。

### 人血浆的组别人数在方法里与图注里互换了

"Human plasma samples" 写 "Human plasma samples were obtained from 15 patients who were diagnosed as coronary artery disease (CAD) under coronary angiography and 20 healthy controls"，即 CAD 15 例、对照 20 例。Figure 1 的图注写 "qPCR in human plasma samples from human subjects without (n = 15) or with CAD (n = 20)"，正好相反。两处必有一处错误，而这类错误直接影响读者对"病例组样本更少、对照组更多"这一非典型设计的判断。方法一节另给出了 CAD 定义（至少 70% 狭窄）与对照组排除标准（既往无心、外周或脑血管病），这一点是清楚的；但没有年龄、性别、吸烟、糖尿病、血脂与用药（尤其他汀）的匹配或校正，也没有说明采血时间与是否空腹。

### 循环 miRNA 用 RNU43 归一化，没有加外源 spike-in

"MiRNA expression was quantified using the TaqMan MicroRNA Expression Assay ... MiRNA expression level was normalized to that of the U43 small nuclear RNA (RNU43)"。血浆是无细胞体系，U43 这类小核仁 RNA 在血浆中的丰度既低又不稳定，且会随溶血与血小板活化而波动；细胞外囊泡 miRNA 研究的通行做法是加入外源线虫 miRNA（如 cel-miR-39）作回收率对照，并评估溶血程度。本文两者都没有做。若 RNU43 的 Ct 值在 35 例样本间波动较大，"CAD 患者血浆 miR-181a 降低"这一结论就可能部分来自归一化分母而非分子。

### 斑块定量取六个切面平均，这一点是对的

"Analysis of atherosclerotic lesions" 写主动脉窦斑块面积取 "the average of the positive staining areas in six sections from the same animal"，以动物为统计单元、以切面为技术重复，避免了把多个切面当作独立样本的伪重复；主动脉整体油红 O 面积以阳性面积占总主动脉表面积的百分比报告，也是该领域的通行口径。缺口在另外三处：没有随机化分组方法，没有测量者盲法（斑块面积由 Image-Pro Plus 5.0 半自动读取，仍需人工圈选），也没有说明处死时间点与取材顺序是否在组间平衡。

### 无法核实（需补充材料）

- 每次注射的 miRNA 剂量、腺病毒滴度、注射体积与总累积剂量；
- atelocollagen 复合物与"腺病毒表达的 mimics"是否同时使用，各组实际接受的是哪一种；
- 各组 n 在 5、6、7 之间变化的剔除原因；
- 随机化、盲法与样本量依据；
- 人血浆样本的年龄、性别、血脂与他汀使用情况；
- 血浆 miRNA 定量的 spike-in 回收率与溶血评估；
- Figure 6 时程实验中 7 个重复是独立细胞批还是同一批的复孔；
- 斑块面积的原始测量值与读片人一致性。

DeepSeek
