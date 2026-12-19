# 器官转移谱刻画晚期 NSCLC 中 PD-L1 阻断的总体与部位特异性免疫相关不良事件（*npj Precision Oncology*，2026）
证据基础：全文（*npj Precision Oncology*，2026；DOI: 10.1038/s41698-026-01375-4，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 多变量模型从不列出协变量

`Statistical analyses` 一节把方法写得很简："The association between the baseline metastatic status and both overall and site-specific irAEs was analyzed using logistic regression and Cox regression, expressed as OR and HR, respectively, with 95% confidence intervals (CIs)."。全文反复出现"multivariate logistic regression analysis and multivariate cox regression analysis"，`Fig. 1D` 的图注也写"Multivariate logistic regression analysis and multivariate cox regression analysis for the risk of irAEs based on organ metastases"。但进入模型的协变量到底是年龄、性别、ECOG、吸烟史、PD-L1 表达、治疗线数中的哪几个，正文一处也没有交代。多变量与单变量的差别正是这类研究的关键：OAK 与 POPLAR 是二线试验，入组人群的体能状态与转移负荷高度相关，若不校正 ECOG 与转移灶数目，"骨转移保护、脑转移危险"很可能只是整体疾病负荷的代理变量。

### 置信区间跨两个数量级，事件数却从未出现

部位特异性分析给出的效应量是：肺炎 OR 3.25（95%CI 1.02–10.30）、肾上腺功能不全 OR 12.71（1.52–106.20）、眼部炎性毒性 OR 21.17（1.73–258.29）、肾上腺转移者的肾上腺功能不全 OR 15.22（1.45–159.59）。上限到 258 的置信区间意味着分子只有个位数事件，标准的 logistic 回归在这种情况下会产生分离（separation）与极大似然估计不稳。全文从头到尾没有给任何一种 irAE 的事件数，只给 OR、HR 与 P 值；`Fig. 1A` 只给"Percentage of various types of irAEs"。没有 2×2 表的四个格子，读者无法判断 OR 21.17 是不是由两三例事件撑起来的，也无法复算。

### 以死亡为删失的 KM 忽略了竞争风险

`Statistical analyses` 一节写"Time to irAEs was defined as the interval between a patient's randomization into the clinical study and the first occurrence of the irAEs or the time of study discontinuation"，并用 Kaplan-Meier 加 log-rank 比较累积风险。晚期 NSCLC 的死亡是高频事件，骨转移患者的中位生存通常更短；把死亡当作删失，等于假设"死亡者若活着会以同样速率发生 irAE"。实际情形相反：随访时间短的人被观察到 irAE 的机会更少，而 KM 不会为此校正。于是"骨转移者 irAE 更少（OR 0.52）"至少有一部分可以完全由暴露时间不足解释。作者在讨论中确实写了"this benefit may come at the cost of reduced efficacy of immunotherapy"，承认骨转移预后差，却没有做以死亡为竞争风险的累积发生率分析（cumulative incidence function）或 Fine-Gray 模型，这一点直接决定了"保护因素"这一命名的可信度。

### 九种器官乘二十一种 irAE，没有校正的搜索

`Metastatic landscape and irAEs` 一节列出了九类转移部位（肾上腺、脑、骨、肺、肝、胸膜、胸腔积液、纵隔、其他）与二十一种 irAE（肾上腺功能不全、结肠炎、糖尿病、脑炎、格林-巴利综合征、溶血性贫血、肝炎、甲亢、垂体炎、甲减、脑膜炎、脑膜脑炎、心肌炎、肌炎、肾炎、眼部炎性毒性、胰腺炎、肺炎、皮疹、严重皮肤反应、血管炎）。`Fig. 3A, B` 是在这个矩阵上做的多变量扫描，正文点名了九个"显著"结果，全部以 p < 0.05 判定。按 9 × 21 的组合计，即使全部为真阴性，也会出现约十个 p < 0.05 的格子；本文没有做 FDR 或 Bonferroni 校正，也没有预先指定主要终点。`Fig. 2A` 的两两比较矩阵同样是多格扫描，`Fig. 2A` 图注只说"Significant results are in red font"，未说明校正方式。

### 评分系统的切点在两个队列里各选一次

`Development of a metastasis-based scoring system for irAE prediction` 一节写"We first performed multiple logistic regression analysis to establish a predictive model ... The model coefficients are scaled from –10 to 10 and rounded to the nearest integer for clinical use"，随后"Patients were divided into two groups according to the cut-point based on Maximally Selected Rank Statistics (MSRS)"。问题有两层：其一，模型在同一批 708 例上拟合、又在这批数据上选切点、再用同一批数据画 KM，`Fig. 4B` 的 p = 0.009 没有任何内部验证（bootstrap、交叉验证或乐观度校正），必然高估；其二，"验证队列"（BIRCH 与 IMpower110，516 例）同样是"patients were stratified into high- and low-risk groups based on MSRS"，即在验证集中重新选切点，这不是外部验证，而是把同一套流程在新数据上重跑一遍。全文没有报告 AUC、C 指数、校准曲线或决策曲线，也没有给出评分表每一分的具体系数，"scaled from –10 to 10"的完整映射只在 `Fig. 4A` 的列线图里。

### 百分比的分母无法闭合

`1. Results` 首段写"The numbers of patients with rash, hepatitis, and hypothyroidism were 147 (24.5%), 88 (53.7%), and 47 (21.8%), respectively (Fig. 1A)"。三个括号里的百分比分别对应 600、164、216 的分母，而全文的样本量只有 708，发生任何 irAE 的人数是 260。147/708 = 20.8%，147/260 = 56.5%，88/260 = 33.8%，47/260 = 18.1%，没有一组能同时对上这三个百分比。这说明三个百分比各自用了不同的分母（可能是各亚组的人数），但正文与 `Fig. 1A` 图注都没有说明。对一个以"发生率"为核心结局的研究，发生率的分母写不清是致命的。

### 只分析了试验的试验臂，丢掉了最有力的对照

`Population` 一节说明 OAK 与 POPLAR 是"randomized phase III and II trials ... comparing atezolizumab versus docetaxel"，总样本 1403 例，而"a subset of 708 patients who received atezolizumab was included"。既然拿到了个体数据，多西他赛臂本可以作为对照，用来区分"免疫相关"与"化疗背景毒性"：若骨转移者在使用化疗时 irAE 类事件同样少，那么"骨转移保护"就不是免疫学现象。现设计只描述单臂内部的相关，无法回答"这些不良事件是否真的由免疫机制驱动"。

### 无法核实（需补充材料）

Logistic 与 Cox 模型的协变量清单；各 irAE 的事件数与 2×2 表；随访时间中位数与删失比例；竞争风险分析；多重比较校正方式；主要终点是否预先指定；METscore 每一分的系数与完整评分表；AUC、C 指数与校准曲线；BIRCH 与 IMpower110 的切点数值；OAK 与 POPLAR 分队列的结果。以上在 PMC 正文 HTML 与可见图注中均无法核实。

DeepSeek
