# 人肝细胞癌组织中具免疫抑制功能的 FOXP3⁺CD3⁺CD56⁺ 细胞群（*Scientific Reports*，2015）
证据基础：全文（*Scientific Reports*，2015；DOI: 10.1038/srep14757）

## 第一遍：研究方法与统计

### 同一批病人的肿瘤与癌旁被当成两个独立样本比较

摘要给出 "the natural T cells were found to be sharply decreased in tumor (5.871 ± 3.553%) versus non-tumor (14.02 ± 6.151%) tissues"，两组的 n 分别是 48 与 39。这两个数字来自同一批接受手术的肝癌患者：肿瘤组织与"距瘤缘大于 5 cm"的癌旁组织是配对取材的。配对设计的信息在于个体内的差值，用独立两样本 t 检验会把这部分信息丢掉，并把个体间差异（不同患者的肝硬化程度、炎症背景、取材量）全部计入误差项。39 与 48 的差额还说明有 9 例没有配对癌旁，文中没有交代这 9 例为何缺失，也没有给配对子集的差值分析。方法节只写 "Student's t test was used to determine the significance of the difference between group means"，没有配对 t 检验，也没有非参数替代。

### 三十四例、七个协变量，风险比的置信区间宽到二十余倍

Table 2 的模型同时纳入年龄、性别、TNM 分期、AFP、瘤内 TILs 高低、CD3⁺CD56⁺ 中 FOXP3⁺ 百分比、以及瘤内 FOXP3⁺CD3⁺CD56⁺ 百分比，共七项，样本 34 例。按每个变量至少需要十个事件的通行经验，这个模型需要约七十个事件才能稳定；肝癌切除队列的 34 例中，死亡事件数很可能只有十几例。结果是可预期的：唯一"显著"的估计为 HR 5.722，95% CI 1.209–27.082，P = 0.028。上限 27 倍意味着数据几乎不约束效应大小，下限刚过 1 意味着只要再发生一两例事件，显著性就可能翻转。这样的区间不能支撑"独立预后因子"的断言。

### 连续变量被中位数二分，两种分组给出相反方向

生存分析把 34 例按 "the median value of the percentage of FOXP3+ cells in the CD3+CD56+ population" 一分为二，每组 17 例。中位数二分把连续信息压成一个比特，效能损失约三分之一，且切点随样本变动。更值得注意的是同一指标的第二种分组：Fig. 5b 按"瘤内 FOXP3⁺CD3⁺CD56⁺ 占总 TILs 的比例"分组，正文说 "Again, increased intratumoral FOXP3+CD3+CD56+ cells predicted poor survival"，而 Table 2 中该变量的多变量结果对总生存是 HR 0.605（95% CI 0.152–2.397，P = 0.474），方向与"预后更差"相反。正文只引用了显著的那一个变量，没有解释同一现象两种切法为何给出相反符号。

### FOXP3 检测只做了细胞量够的样本，缺失不是随机的

Results 明确写 "intracellular staining for FOXP3 expression needed more cells than cell surface staining, thus only the tumor samples with sufficient isolated tumor infiltration lymphocytes were analyzed for the FOXP3 expression"。于是 48 例肿瘤中只有 41 例做了 FOXP3，39 例癌旁中只有 37 例。问题在于"细胞量够不够"与"瘤内淋巴细胞多不多"高度相关：TIL 少的肿瘤更容易被排除，而 TIL 少本身与预后差相关。被排除的 7 例因此不是随机缺失，生存分析所基于的 34 例是经过两道筛选（细胞量、随访）后的子集。文中没有做缺失机制分析，也没有比较被排除者与纳入者的基线。

### 四例肝血管瘤组织支撑了"完全缺失"

Fig. 2a 的对照只有 "control liver tissues (n = 4)"，讨论据此写 "we found no evidence for FOXP3 expression by CD3+CD56+ cells in normal liver or peripheral blood of healthy donors"，并在另一处用 "completely absent from normal liver tissues"。"完全缺失"是一个强断言，而 n = 4 的阴性观察在统计学上只能说明"在这四例中未检出"；以流式检测的灵敏度（通常 0.1% 量级）与四例样本量，无法排除低频率存在。良性血管瘤周围的肝组织也未必等于"正常肝"，文中用 "which are believed to have virtually normal liver tissues" 这一 "believed" 自行承认了这一点。

### 抑制实验只有一个比例、三例患者

Fig. 3c 的抑制实验把纯化的 FOXP3⁺CD3⁺CD56⁺ 细胞按 "a 2: 1 ratio" 加入自体 CD4⁺CD25⁻ responder 细胞，图注写 "Data are representative of three independent experiments from three individual HCC patients"。只有一个效靶比，没有 1:1、1:4、1:8 的梯度（这些梯度只在 TGF-β1 诱导的细胞上做了，Fig. 4d）；只有三例患者，没有逐例的抑制率与统计。以此支撑"imposed an inhibitory effect on anti-CD3-induced proliferation of naive T cells"是可以的，但支撑不了"potent"这一形容——没有剂量—反应曲线，就无法与经典 Treg 的抑制强度作定量比较，而文中恰恰做了这个比较（"comparable to that mediated by conventional Treg cells"）。

### 三组比较仍用两两 t 检验，多重比较无校正

Fig. 1a 与 Fig. 2a 各有三组（对照肝、肿瘤、癌旁），方法节只有 "Student's t test"。三组之间至少有三对比较，文中以星号标注显著性，未说明是否做了方差分析、是否校正。Fig. 3a 同时比较 FOXP3⁺ 与 FOXP3⁻ 两个亚群在 γδTCR、CD4、CD8、CD45RO、CTLA-4、CD127、CD25、Vα24 八项标志上的差异，八次检验无校正。以 α = 0.05 计，八次独立检验中出现至少一次假阳性的概率约三分之一。百分比数据在 22.76 ± 18.61% 这种标准差接近均值的分布下也不满足正态假设。

### 癌旁组织的定义与消化过程都会进入百分比

Methods 把癌旁定义为 "non-tumor (> 5 cm from the tumor margin) tissues"，只有一个距离下限，没有上限，也没有说明是否避开纤维化与坏死区。组织经 "mechanical dissociation and collagenase treatment" 后过 Ficoll，不同标本的消化时间、细胞存活率与碎片比例都会改变流式门控里的淋巴细胞圈定，进而改变"CD3⁺CD56⁺ 占淋巴细胞百分比"这一读数。文中没有报告任何一例的活率、没有报告每个样本采集的事件数，也没有报告同一标本两次染色的重复性。对以百分比为核心终点的研究，这些是最基本的质控项。

### 无法核实（需补充材料）

48 例与 39 例的配对关系及 9 例缺失原因；被排除于 FOXP3 检测的 7 例的基线；34 例的死亡事件数、随访中位时长与辅助治疗；多变量模型的完整系数与比例风险假设检验；各例流式活率与采集事件数；Fig. 3c 三例患者的逐例抑制率；正常肝对照 4 例的病理描述——正文与所据文本均未提供，本批判无法核实。

DeepSeek
