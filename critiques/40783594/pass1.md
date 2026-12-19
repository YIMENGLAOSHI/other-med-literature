# 高尿酸经结合 MLCK 并抑制其泛素化降解诱发大鼠勃起功能障碍（*Communications Biology*，2025）
证据基础：全文（*Communications Biology*，2025；DOI: 10.1038/s42003-025-08607-6，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 三个临床队列的分母互不衔接，"独立危险因素"由排除标准造成

正文把临床部分拼成三项研究：Study I 在体检中心取 ED 33 例、对照 43 例；Study II 在男科门诊取 ED 94 例、对照 67 例，其中 ED 无高尿酸 53 例、高尿酸合并 ED 41 例；Study III 在代谢科按血尿酸分层为对照 21 例、轻度 20 例、中度 23 例、重度 20 例。三组人群来源、ED 判定方式（IIEF-5 问卷与主诉各一套）与抽样框架都不相同，却在 `Fig. 1D` 里被并列成同一个 OR 表。更关键的是纳入规则：心血管病、糖尿病、高血压、肥胖、激素失衡、神经损伤、阴茎硬结一律排除。ED 的常见病因因此被系统清空，剩下的暴露几乎只剩血尿酸一个变量，"hyperuricemia was a dominantly independent risk factor" 这句话于是成为排除标准的直接产物，而不是多变量调整的结果。

### OR 只给点估计，协变量清单缺席

`Fig. 1D` 给出 OR、95%CI 与 P 值，正文只转述 OR = 2.522 与 2.951，并写成"an increase of 100 μM in serum UA level was associated with an over 2.5-fold increase in the risk of ED"。2.951 已接近三倍，"over 2.5-fold"是向下取整的说法。`Statistics and reproducibility` 一节只交代"Risk factors for the disease were investigated using Logistic regression analysis to calculate OR and 95% CI"，没有列出进入模型的协变量，也没有说明单因素还是多因素、是否按年龄与中心校正。三项研究的年龄跨度 24–49 岁，ED 患病率在此区间随年龄单调上升，模型若不含年龄，"每 100 μM 增加 2.5 倍风险"极可能吸收了年龄与中心的混合效应。

### 灌胃剂量写成浓度，无法折算成 mg/kg

`Drugs and inhibitors` 一节称"the dose of benzbromarone and febuxostat was 1 mg/mL intragastric administration"，同时引用了 Reagan-Shaw 换算式"human equivalent dose (mg/kg) = rat dose (mg/kg) × (6/37)"。但全文没有灌胃体积，也没有给药时体重，1 mg/mL 无法换算为 mg/kg，公式列出来却没有代入。同一节还写"10 μM ML-7 ... and 50 μM 3170 ... in 100 μL 0.1% DMSO"，而 `Fig. 7A` 图注写"ML-7, 10 μM. 3170, 1 μM."。3170 的浓度在两处相差五十倍，读者既无法判断真实给药量，也无法复算剂量与效应之间的关系。

### 组织 Western blot 把两只大鼠合并成一个统计单位

`Fig. 4F` 与 `Fig. 7F–I` 的图注都写"Protein lysates from two rats were pooled randomly to generate each biological replicate (n = 3 pooled samples per group)"。每组 5–6 只动物被压成 3 个样本，统计单位从个体变成混合液，组内方差被压低，t 检验的自由度与 P 值随之失真。`Western blot (WB)` 一节用"limited protein yield from corpus cavernosum tissues"解释这一处理，但同一批动物在 `Fig. 2G–H` 的 ICP 分析里又是 n = 5 与 n = 6，两套统计单位混用，方法一节没有给出取舍规则。

### SPR 的浓度区间撑不起报告的 KD

`Surface plasmon resonance (SPR)` 一节写明尿酸母液 0.1 mM，稀释成 50、25、12.5、6.25 μM 四个浓度；讨论部分则写"KD values were 257 μM and 317 μM, exceeding the highest added UA concentration of 100 μM"。KD 比最高测试浓度高出 2.5 倍以上，说明结合曲线未进入饱和段，257 μM 只能是外推得到的表观值而非实测平衡常数。同一实验的对照更值得追问：WT 的 KD = 257 μM，N803A 为 312 μM（正文叙述）或 317 μM（讨论），同一个数出现两个版本。若 N803 真是关键结合位点，突变后亲和力应出现量级下降，约两成的差别落在方法误差范围内，恰好不支持作者想要的结论。

### 盲法与随机化由作者自己声明为不可行

`Study design` 一节写"investigators during data collection and analysis were not blinded to group allocation"，并说明基因型在分组前已知、细胞实验由同一人完成分组、采集与分析；随机化只在"a single genotype was divided into multiple groups"时启用。ICP 需要人工判读波形峰值，Masson 的壁厚与管径由 ImageJ 手工描边，这两个环节都对判读者知情敏感；不设盲会把效应量系统放大。`Statistics and reproducibility` 一节仅称"All experiments were independently repeated at least three times with consistent results"，没有给出任何一致性指标或重复实验的离散度。

### "无剔除"与四个时间点的实际存活对不上

`Study design` 结尾一句"There were no exclusions to report"，而 `Fig. 2` 要在 16、20、30、43 周四个时点重复测 ICP，`Fig. 2B` 的血尿酸曲线每个时点各 n = 5，`Fig. 2G–H` 的 WT 却是 n = 6。若真的没有任何动物被剔除、也没有任何动物在 43 周前死亡，两组数目应当从一开始就固定不变；两组基数不同（5 与 6）说明分组时就存在不等分配，而正文没有交代不等分配的原因。43 周相当于大鼠生命后期，长期高尿酸模型的肾损害在这类品系中并不罕见，正文既未报告死亡率，也未说明 43 周时点是否与前三个时点使用同一批动物（纵向重复测量）还是另取一批（横断面比较）。这两种数据结构对应完全不同的统计模型，而全文只用了逐时点的两样本 t 检验，没有做重复测量分析，也没有校正四个时点的多重比较。

### 细胞实验的浓度梯度与固定浓度不是同一套设计

`Fig. S6A` 用 0、100、200、300、400、500 μM 六个浓度处理原代 CCSMC 48 小时，得到"MLCK protein levels and MLC2 phosphorylation in CCSMC increased via uric acid concentration dependent"；主实验则统一用"10% DMEM with an extra 450 μM uric acid"，并在 `Fig. 5` 与 `Fig. 6` 的图注里重复这一配方。问题在于溶媒：450 μM 的额外尿酸需要先溶于氢氧化钠再稀释（讨论中提到"we dissolved UA powders into a sodium hydroxide solution, referred to the instructions from Sigma (#U0881)"），而对照组只加等体积培养基。若两组的终pH或钠离子浓度不同，平滑肌细胞的收缩表型本身就会改变，`Fig. 3F–I` 的凝胶收缩与鬼笔环肽染色面积差异便无法完全归因于尿酸。全文没有给对照组的溶媒匹配方案，也没有报告培养基实测尿酸浓度；10% FBS 自带的基础尿酸水平未知，"额外 450 μM"与患者血清 455.8 μM 之间的可比性因此停留在数字表面。

### 无法核实（需补充材料）

三项研究各自的筛查人数、拒绝参与人数与 IIEF-5 应答率；Logistic 模型的协变量清单与中心间异质性检验；灌胃体积、给药时体重与折算后的 mg/kg；3170 究竟用 1 μM 还是 50 μM；SPR 的传感图、拟合模型与 KD 置信区间；Uox-KO 大鼠血尿酸均值与标准差（正文只给"about 3.5 times"）；20 周与 43 周时血压、血糖、血脂、睾酮的逐项数值（正文以 `Fig. S2` 概括）；`Fig. S3` 与 `Fig. S7` 中 Masson 结果的归属。上述信息在 PMC 正文 HTML 与可见图注中均无法核实。

DeepSeek
