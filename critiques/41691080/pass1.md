# Kinic 指数：面向肝细胞癌的 AI 预测模型与多靶点药物发现框架（*npj Precision Oncology*，2026）
证据基础：全文（*npj Precision Oncology*，2026；DOI: 10.1038/s41698-026-01324-1）

## 第一遍：设计、建模与统计

### 指标的名字与它的输入不是一回事

KinicI 被命名为"异烟酰化指数"，但它的输入是六个基因的 mRNA 表达（XPO1、G6PD、GPD2、CYP2C9、XPO5、GPT）。TCGA 与 GEO 队列里没有任何 Kinic 修饰的定量——没有质谱，没有位点特异性抗体。也就是说，这个指数测量的是转录本丰度，不是它名字所指的翻译后修饰。摘要中 "integrates multi-omics data" 的表述会让读者以为含修饰组学，实际只有转录组。

### 验证集被用来挑模型

Methods 有一段关键的话："For each configuration of the model, the C-index was calculated from the TCGA-LIHC dataset and the OPE000321 dataset, and the configuration possessing the maximum C-index value across the two datasets was regarded as optimal。"即 101 个配置的取舍同时看了训练集与所谓独立验证集。此后报告 OPE000321 的 1/2/3 年 AUC（0.710、0.668、0.672）已不再是无偏估计。这是本文在方法层面最实质的缺陷，任何"external validation confirmed the robustness"的表述都受它影响。

### 交叉验证的说法前后不一

Fig 4A 的图注写 "A 10-Fold cross-validation framework enables C-Index calculation for 101 distinct prediction models"，Methods 却写 "both leave-one-out (LOOCV) and tenfold cross-validation strategies were applied"。C-index 究竟在哪种框架下算得、折间方差多大，正文没有交代；也没有任何乐观度校正（bootstrap .632+ 之类）。

### 切点、事件数与量纲都没说

高低风险如何划分（中位数？最优切点？）正文未写，只写 "distinguishing high-KinicI and low-KinicI samples"。TCGA 队列保留 364 例肿瘤、50 例正常，但死亡事件数未报告，也没有每变量事件数的讨论。多因素 Cox 给出 HR 5.140（单因素）与 4.134（多因素），只有点估计，没有置信区间；纳入的协变量清单在正文中也找不到。对 HCC 而言 HR 大于 4 属异常之大，提示评分的缩放方式对结果影响很大，而缩放恰恰没有报告。

### 单因素筛选没有多重性控制

26 个 Kinic 相关 DEG 做单因素 Cox（P<0.05 → 13 个），未做 FDR；共识聚类 k 从 2 到 10 逐个尝试后取 k=2，选择依据是"最稳定"，但 CDF 曲线与 delta area 的数值未给，也没有聚类稳健性指标（如轮廓系数）。这些步骤都在同一队列上完成。

### 单细胞与空间分析的信息不足

GSE149614 含 10 例样本，得到 25 个 cluster、8 个细胞群，但 QC 阈值、是否跨样本整合、每群细胞数均未报告。空间部分只有一张切片（GSM6177612，GSE203612 记为"including 1 HCC sample"），用 SPOTlight 去卷积。一张切片无法支持"肿瘤边缘 vs 中心"的一般性结论。

### 药物筛选流程的算术与逻辑

ZINC-250K 被写作 "2,49,445 compounds"（印度式千分位，与全文其余数字格式不一致），随后 "identified 2,39,122 compounds with poor solubility and cell permeability … (Lipinski=False)"，再从中筛出 374 个 CYP2C9 配体与 16 个 G6PD 配体。先"识别出性质差的化合物"再据此保留，句子逻辑含混：究竟是剔除还是保留这批分子，读者无法判断。文中还把 ADMET-AI 称为 "ADMET-AI database"，它是预测模型而非数据库。

### 对接与动力学的验证环节缺席

Vina 打分 −7.6 与 −6.9 kcal/mol 属中等偏弱结合。没有阳性对照（例如已知 CYP2C9 抑制剂在同一协议下的分数），没有重对接 RMSD 验证，没有富集曲线；100 ns 分子动力学只给 RMSD、Rg、RMSF、SASA 与氢键数，没有结合自由能计算，也没有重复轨迹。更明显的一处是配对颠倒：前文写 ZINC000256048345 靶向 CYP2C9、ZINC123333373 靶向 G6PD，两句之后却变成 "CYP2C9-ZINC123333373 与 G6PD-ZINC000256048345" 复合物并据此做动力学。

### 一处方向性错误

讨论与结果都以"更高的 TIDE 评分"推出"可能从免疫检查点阻断获益"。按 TIDE 的通行定义，评分越高表示免疫逃逸倾向越强、对 ICB 的应答越差。这个方向与算法含义相反，若不改正，整段免疫治疗推论需要重写。

DeepSeek
