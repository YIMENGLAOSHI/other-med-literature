# 尿液代谢组学揭示猴痘患者类固醇激素合成通路的代谢紊乱（*iScience*，2025）
证据基础：全文（*iScience*，2025；DOI: 10.1016/j.isci.2025.112554，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 差异代谢物的数量在四处互相矛盾，无法确定哪一个是结果

「Monkeypox infection caused downregulation of a large number of metabolites」一节给出的数字是「a total of 19671 metabolites were identified (Figure S3A), of which 369 metabolites were upregulated and 7880 metabolites were downregulated due to MPXV infection。HIV-MPXV infection caused 246 metabolites up-regulated and 8463 metabolites down-regulated」，紧接着又写「a total of 559 differential metabolites were identified」。到讨论节中，数字变成了另一套：「significant changes of 198 metabolites in MPXV urine and 206 metabolites in HIV-MPXV urine. And we found 160 overlapping significant metabolites changes in both groups」。于是同一项研究里出现了 19671、8249（369 加 7880）、559、198、206、160 六个互不衔接的计数，没有任何一句解释它们分别对应哪一步筛选。这不是表述风格问题：摘要的核心主张是「MPXV 感染造成广泛的代谢紊乱」，而「广泛」的规模在文中可以是 8,249 个也可以是 198 个，相差四十倍。

### 把特征当作代谢物，把 19,671 当成分子数

「19671 metabolites were identified」这一句本身就不成立：非靶向 LC-MS 在正负离子双模式下检出的 19,671 个对象是特征（feature，即 m/z–保留时间对），其中包含同位素峰、加合离子、碎片与同一分子的多重信号。方法节「Untargeted liquid chromatography with tandem mass spectrometry analysis」只交代用 Compound Discoverer 3.3 做峰提取、加合离子归并、缺失值填补与库匹配，没有给出去重后的化合物数、鉴定等级（是否有标准品、是否有二级谱）或假发现率。把一个特征数写成代谢物数，会让读者以为这是一份两万个分子的清单，而实际可用于生物学解释的只有被二级谱匹配到的那一小部分。

### 筛选只用 P < 0.05 与 VIP > 1，没有任何多重比较校正

方法节明确写「The significant differential metabolites were screened as following: p value <0.05 and VIP value >1」。在近两万个特征上按 0.05 的阈值做组间检验，仅随机波动就应产生近千个「显著」特征，而本文的「下调」数量达到 7,880 个，这个规模已经不能用生物学差异解释，更像是把整体信号强度下降（比如尿液浓度、离子抑制或归一化方式）读成了逐个分子的下调。文中确实出现了「Benjaminiand and Hochberg」字样，但它只用于通路富集（「bioinformatics analysis was performed using MetaboAnalyst and Benjaminiand and Hochberg」），没有用在代谢物筛选这一步。此外，OPLS-DA 的 VIP 是从每组二三十个样本、两万个变量的模型中产生，其排序稳定性极低，把它作为第二道闸门并不能替代 FDR。

### 诊断标志物的 AUC = 1，是在同一批数据上选完再算的

「Potential metabolite markers for identifying MPXV and HIV-MPXV infection from patients」一节写：「we used a random forest-based Monte-Carlo cross validation machine learning feature selection method to select representative markers. The ROC analyses of the top twenty metabolites ... ROC curves with AUCs values higher than 0.8 were selected」，随后报告「5′-dehydroadenosine (AUC-ROC = 0.963), urocanic acid (AUC-ROC = 1), and pseudouridine (AUC-ROC = 0.8426)」。问题在于选择与评价用的是同一批样本：先按 AUC 从二十个候选里挑出大于 0.8 的，再把这几个的 AUC 当作诊断性能报告。这个过程必然高估性能，而 AUC 恰好等于 1（完全区分）正是过拟合的典型征象，尤其是在 26 例对 40 例的样本量下。文中没有独立验证集、没有留出法或嵌套交叉验证的结果，也没有报告 95% 置信区间；「Monte-Carlo cross validation」被写进了方法名，却没有给出任何一折的具体数值。

### 尿液没有做肌酐校正，而尿液浓度本身受饮水与肾功能支配

方法节「Sample processing and clinical data collection」与「Untargeted liquid chromatography with tandem mass spectrometry analysis」写明了取样容器、液氮速冻、−80 °C 保存与 100 μL 尿样的提取流程，但全文没有出现肌酐（creatinine）校正，也没有比重、渗透压或 24 小时尿量的记录。以尿中代谢物的峰强度直接做组间比较，会把「入院患者饮水少、尿液浓缩」与「代谢物真实升高」混为一谈；类固醇激素的尿排泄量本来就需要用肌酐或尿量标准化才有可比性。本文报告的方向以「广泛下调」为主，而住院急性期患者尿液浓缩通常导致整体浓度升高，方向并不一致，这说明还存在其他系统性因素（归一化方式、离子抑制、采样时点），但作者没有讨论任何一项。

### 统计流程写的是蛋白质组学工具，与实际使用的软件不符

「Quantification and statistical analysis」一节原文是：「All data were analyzed using R (version 3.5.0) and differential metabolomic analysis was performed using the MSstats R package, which includes log2 transformation, normalisation and p-value calculation on the Spectronaut and Skyline quantitative data」。MSstats、Spectronaut 与 Skyline 是蛋白质组学的定量工具，本文的数据来自代谢组学的 Compound Discoverer 与 metaX（Key resources table 亦列出 metaX、XCMS、ropls），全文没有任何质谱蛋白质组实验。同一节的 R 版本写 3.5.0，而 Key resources table 里列的包版本为 4.0.3。这段文字要么是从另一篇稿件沿用，要么是模板错误；无论哪种，读者无法据此复现统计步骤，而 p 值恰恰是全文所有结论的基础。

### ELISA 换了另一批样本，且激素类用药未排除

「ELISA」一节写：「Due to missing parts of the sampleswe selected 23 cases in single MPXV infection, 20 cases in HIV infection, 25 cases in MPXV and HIV coinfection and 20 cases in healthy volunteers from the total number of participants in each group」，即 ELISA 的例数与发现集（23、32、26、40）不同，且没有说明是否为同一批受试者的子集。更关键的是 Table 1 列出了治疗构成：MPXV 组抗组胺药 42 例（85.71%）、抗菌药 22 例（44.9%）、激素类药物 3 例（6.12%），而 PLWH 组的激素类药物为 0、抗病毒药为 19 例（73.08%）。激素类用药直接影响尿中类固醇激素水平，抗病毒与抗菌治疗也可能改变代谢谱，全文没有把这些用药作为协变量或排除标准处理。

### 无法核实（需补充材料）

19,671 个特征去重后的化合物数与鉴定等级；369、7,880、559、198、206、160 各组数字各自的筛选条件；OPLS-DA 模型的 R2Y 与 Q2Y；随机森林特征选择的折数、每折样本数与独立验证集；ROC 的 95% 置信区间；肌酐校正或尿量标准化数据；ELISA 四个亚组与发现集的重叠情况；激素类用药的具体品种与剂量；样本灭活的具体方法（加热、去污剂或其他）与灭活前后代谢物的稳定性；四组样本的采集时点（病程第几天）。以上信息在正文与可见补充材料中均未给出，本批判无法核实。

DeepSeek
