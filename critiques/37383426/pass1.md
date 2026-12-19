# 急性与持续性疼痛相关焦虑样行为的神经基础与转录组差异（*Frontiers in Molecular Neuroscience*，2023）
证据基础：全文（*Frontiers in Molecular Neuroscience*，2023；DOI: 10.3389/fnmol.2023.1185243，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 两个模型同时在三个维度上不同，无法只归因于"急性与持续"

`2.1. Animals` 一节写"persistent pain model received CFA injection (10 μL, 50% in saline)"，急性模型则是"formalin injection (10 μL, 1% in saline)"。两者容积相同，但刺激物、浓度与化学性质完全不同：福尔马林是直接的化学刺激并伴神经源性炎症，CFA 是免疫佐剂驱动的持续性炎性痛。行为测试时点也随之分开——formalin 组在注射后 1 天测，CFA 组在 3 天测。于是"急性 vs 持续"这一自变量里同时包含了刺激种类、炎症机制与测试时点三重差异，任何行为或脑区差异都不能唯一地归因于疼痛时程。若要支撑标题的"acute and persistent"，至少需要一个同时程的短效炎性刺激（如低剂量 CFA 早期时点）或一个同时长的重复福尔马林对照。

### 行为测试发生在疼痛已经消失之后

`3.1` 一节写"Formalin injection induced acute mechanical allodynia, which appeared 5 min after injection and lasted for about 2 h"，而同一节的焦虑测试是"we performed 10 min of open field (OF) and 5 min of elevated plus maze (EPM) tests after acute or persistent pain was successfully induced"，并在"1-day of formalin injection"时观察到差异。也就是说，测焦虑的那一刻，机械性异常痛觉已经消失约 22 小时。作者把它写成"acute pain-induced anxiety-like behaviors"，但数据结构是"一次短暂伤害性刺激后 24 小时的延迟行为改变"。CFA 组则相反：异常痛觉持续"at least 7 days"，测试时疼痛仍在。两组因此不是"痛时焦虑"与"痛时焦虑"的比较，而是"痛后焦虑"与"痛中焦虑"的比较，这一混淆直接动摇了"两类疼痛各自招募不同脑区"的推论基础。

### 同一实验内 n 在 OF、EPM 与 PWT 之间来回变动

`Figure 1` 图注给出的数字是：PWT 组 sham n = 9、formalin n = 9；OF 组 sham n = 12、formalin n = 12；EPM 同为 12 与 12；CFA 侧 PWT 为 7 与 7，OF 为 sham 12、CFA 10，EPM 又回到 7 与 7。`Figure 3` 更明显：OF 面板（D–G）写"sham group, n = 11; formalin group, n = 9"，EPM 面板（I, J）写 12 与 12，PWT 面板（K）也写 12 与 12。同一批接受同一病毒与同一 CNO 处理的小鼠，在三项测试里给出三个不同的分母，正文没有解释去向（是切片质量、注射位点偏离，还是数据剔除）。`2.6. Behavioral recording and analyzing` 一节只说"experimenters blinded to the experimental groups"，未提任何排除规则，因此读者无法判断这些差异是偶然缺测还是选择性保留。

### 十个脑区、两条时间曲线，却只用两样本 t 检验

`2.12. Statistical analysis` 一节把方法收得很窄："For comparing the experimental data between two groups, the two-sided Student's t-test was used."。`Figure 2C` 与 `Figure 2F` 各在 VLG、PAG、PVT、NAC、mPFC、LH、DG、CA3、BNST、BLA 十个区域做对照与疼痛组的比较，二十次检验没有任何多重比较校正，也没有按区域做整体检验（如双因素方差分析加交互项）。PWT 是 5 min、15 min、30 min 直至 2 h 或 7 天的重复测量，却逐时点做独立 t 检验，既未用重复测量模型，也未校正时间点。以 α = 0.05 计，二十次比较中出现一次假阳性的概率接近 0.64，"BNST 在急性痛中激活最显著、mPFC 在持续痛中激活最显著"这一核心排序，正建立在未经校正的逐格比较之上。

### c-Fos 的统计单位是切片，不是小鼠

`2.9. Immunohistochemistry` 一节写"A total of 9 brain slices from 3 animals per condition were quantified using the NIH ImageJ software"，`Figure 2C` 图注写"N = 3, n = 9 slices each group"。九张切片来自三只动物，切片之间不独立，若把 n = 9 代入 t 检验即构成伪重复（pseudoreplication），会把组内方差低估约三分之一，P 值被系统性压低。正确做法是以动物均值作为统计单位（n = 3），或用嵌套模型把切片作为随机效应。三只动物本身也偏少：c-Fos 计数的动物间变异通常大于切片间变异，用 n = 3 的均值做组间比较，任何单只动物的异常都会主导结果。

### 化学遗传学只有抑制一臂，且缺给药时机的对照

`2.7` 与 `2.8` 两节给出的是 hM4Di 单侧方案：双侧各 0.2 μL、滴度 2–5 × 10¹² particles/ml、恢复 21 天、CNO 3 mg/kg 腹腔注射、测试前 40 min 给药。全文没有 hM3Dq 激活实验，因此"该脑区的兴奋性神经元活动是行为所必需"只能证明必要性，不能证明充分性；而摘要用的措辞是"The c-Fos expression indicates that the bed nucleus of the stria terminalis (BNST) is activated only in acute pain"，把相关性的 c-Fos 直接写成"激活"并承担因果。CNO 只用一个剂量、一个时点，也没有在未表达 DREADD 的动物上单独给 CNO 以排除氯氮平代谢物的非特异效应；mCherry 对照组虽同样接受 CNO，但无法区分"抑制有效"与"CNO 本身有镇静作用"。

### 转录组：三只小鼠、宽松阈值、无正交验证

`2.11. RNA-sequencing data analysis` 一节写"Genes with adjusted value of p (Benjamin–Hochberg corrected) less than 0.05 and absolute log2FC greater than 0.5 were considered differentially expressed genes"，并把 GSEA 的显著阈设为"Enriched GO terms with adjusted value of p less than 0.2"。0.5 的 log2FC 只有 1.41 倍，FDR 0.2 意味着每五个被宣称富集的通路里可以有一个是假阳性，两者叠加使 `Figure 6C, D` 的富集热图非常"好看"却难以复核。每组仅 3 只小鼠，PCA 的三个点之间没有置信椭圆，`Figure 5B, D` 的"clear separation"在 n = 3 时几乎必然出现。全文没有对 Oxt、Drd1、Drd2、Chrna3、Adora2a、Nos1 等关键基因做 qPCR 或原位杂交验证，`Figure 7C, D` 直接以 TPM 呈现，读者无法判断这些差异是否可重复。

### 无法核实（需补充材料）

福尔马林与 CFA 组 c-Fos 染色的取材时间点（`Figure 2A` 只画了时间轴，正文未给小时数）；每个行为实验的实际入组动物总数与剔除原因；病毒表达的覆盖率与注射位点偏离者的处理；CNO 单独给药对照；`Figure 2` 中十个脑区的逐区域 P 值与效应量；RNA-seq 的测序深度、比对率与样本相关性矩阵；GSEA 的完整排序表与 NES；行为原始轨迹数据。以上在 PMC 正文 HTML 与可见图注中均无法核实。

DeepSeek
