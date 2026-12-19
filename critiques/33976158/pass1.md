# RFC4/Notch1 信号反馈环促进 NSCLC 转移与干性（*Nature Communications*，2021）
证据基础：**非全文批判（仅摘要+元数据）**（DOI: 10.1038/s41467-021-22971-x）

## 第一遍：研究方法与统计

### 这是一次非全文批判，摘要只给出两个数字

所据文本为标题、DOI、一行作者与单位、PubMed 摘要与 "Journal Article; Research Support, Non-U.S. Gov't" 这一出版类型。因此本次批判属**非全文批判（仅摘要+元数据）**，细胞株、动物模型、样本量、给药方案、统计方法一律不作推断。摘要中出现过的量只有两处："RFC4, a DNA replication factor amplified in more than 40% of NSCLC tissues" 与 "two public datasets involving more than 1500 NSCLC patients"。其余全部是定性动词：directly binds、competitively abrogate、forming a positive feedback loop、confers resistance、tightly correlated。对一篇以"反馈环"为核心命题的论文，两个数字都不指向环本身，这决定了摘要能承载的判断非常有限。

### ">40%" 的分子与分母都没有交代

"amplified in more than 40% of NSCLC tissues" 至少有四层不明：检测对象是组织芯片、手术标本还是公共数据集；"amplified" 的判定用的是 FISH、阵列 CGH、SNP array 还是转录组推断；阈值是拷贝数 ≥4、≥6 还是相对倍数；分母是全部 NSCLC 还是某一亚型（腺癌与鳞癌的扩增谱差异很大）。40% 这个数字若来自鳞癌为主的队列，就不能直接搬到腺癌；若来自转录组推断，则测到的是表达而非拷贝数。摘要把一个高频事件作为立论起点，却没有给出让读者判断其可比性的任何一项。

### 公共数据集的分析没有说清是哪两个、算了什么

"analysis of two public datasets involving more than 1500 NSCLC patients showed that RFC4 gene amplification, and high RFC4 and NICD1 levels were tightly correlated with NSCLC metastasis, progression and poor patient prognosis"。缺的是：数据集名称与版本、两套数据是否患者重叠、终点是总生存还是无复发生存、"metastasis" 与 "progression" 分别用什么字段定义、是否做了多变量校正（分期、年龄、吸烟、组织学类型）、以及相关系数或风险比。1500 例是一个不小的数字，但它只能提高相关性的精度，不能替代校正；而"tightly correlated"是没有量纲的形容。

### 竞争性结合的主张需要一个定量框架

"RFC4 ... directly binds to the Notch1 intracellular domain (NICD1) to competitively abrogate CDK8/FBXW7-mediated degradation of NICD1"。这句话里有两个需要分开处理的对象：CDK8 是激酶，通常通过磷酸化 NICD1 促进其泛素化降解；FBXW7 是 SCFFB7 的底物识别亚基，直接结合磷酸化的 NICD1。把两者合写成 "CDK8/FBXW7-mediated degradation" 在机制上可以接受，但"competitive"要求 RFC4 与其中至少一方在 NICD1 上的结合界面重叠。摘要没有给结合区域定位、没有给竞争实验的剂量-反应、也没有给 RFC4 是否影响 CDK8 对 NICD1 的磷酸化。缺少这些，"competitively"与前面的 "essential"一样，属于尚未在摘要中落地的强词。

### "反馈环"需要时相动力学，摘要只给了两个静态事实

支持环的证据在摘要里是两条：RFC4 "directly binds to NICD1"并稳定它；RFC4 "is a functional transcriptional target gene of Notch1 signaling"。两条合起来说明二者互为上下游，但"环"要成立还需要第三个要素——扰动其中一个后，另一个的变化在时间上有先后且能自我维持。摘要没有给出 Notch 抑制后 RFC4 下降的时相、也没有给出 RFC4 敲低后 NICD1 半衰期的变化曲线。以一个环描述两个互为因果的节点，是这类论文最常见的表述跳跃。

### 干性与转移被并列，但各自的读数没有出现

标题把 "metastasis and stemness" 并列，摘要写该环 "not only leads to NSCLC tumorigenicity and metastasis but also confers NSCLC cell resistance to treatment with the clinically tested drug DAPT"。干性的判定方式（成球实验、ALDH 活性、CD133/CD44 表型、系列移植的极限稀释）一项未提；DAPT 抗性的定量（IC50 变化倍数、凋亡比例、停药后恢复）也未提。二者是本文题名的另一半，却只以"leads to"与"confers"两个动词出现。

### 无法核实（需补充材料）

- 细胞株（是否含 EGFR/KRAS/ALK 背景明确的模型）与动物转移模型；
- ">40%" 的检测方法、阈值、队列构成与组织学亚型分布；
- 两个公共数据集的名称、版本、重叠情况与终点定义；
- 多变量模型与风险比、置信区间；
- RFC4 与 NICD1 的结合区域与竞争实验的定量；
- Notch 抑制后 RFC4 的时相变化与半衰期；
- 干性实验的具体读数；
- DAPT 的浓度、处理时长与 IC50；
- 样本量与统计方法。

DeepSeek
