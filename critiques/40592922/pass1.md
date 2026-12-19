# 多组学与单细胞分析鉴定动脉粥样硬化中的焦亡相关基因与亚型（*Scientific Reports*，2025）
证据基础：全文（*Scientific Reports*，2025；DOI: 10.1038/s41598-025-04398-2，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 所谓「内部验证」用的就是筛选基因的那一份数据，AUC 是循环论证的产物

「Diagnostic evaluation of key PRGs in AS」一节的原文是：「We first performed an internal validation using the GSE100927 dataset to evaluate the diagnostic performance of the five key genes.」而 GSE100927 正是最初用来做差异表达、做 LASSO、做机器学习排序的那一份数据（69 例动脉粥样硬化动脉对 35 例健康动脉）。五个核心基因是在这份数据上按「对分组的区分能力」挑出来的，再用同一份数据算 ROC，得到的 AUC 必然接近上界。这不是验证，是拟合优度的重述。

真正能称为验证的只有 GSE120521，而它的样本量是四例患者，且比较的是同一批斑块内「稳定区」与「不稳定区」，不是「病与对照」。也就是说，全文没有任何一次「在独立样本上区分 AS 与健康」的检验。摘要写「These PRGs demonstrated robust diagnostic potential in internal and external datasets」，其中「internal」指同一份数据，「external」指另一个完全不同的临床问题。两句话都不成立为诊断性能证据。

### 用五个基因聚类，再比较这五个基因在两类之间的差异，结论是构造出来的

「Immune infiltration analysis identifies distinct immune profiles in AS subtypes」一节写：「We then performed unsupervised hierarchical clustering based on their expression of the five key PRGs, dividing AS samples into two clusters」，随后「All five key PRGs were significantly upregulated in Cluster 2 compared to Cluster 1 (P < 0.001)」。

这句话在逻辑上没有信息量：聚类所用的特征就是这五个基因，任何以它们为输入的分组都会在这五个维度上分开，「全部上调且 P < 0.001」是算法的必然输出，而不是数据揭示的现象。要让它成为发现，至少需要证明三件事之一：这五个基因之外的全基因组表达在两类间也有系统差异；两类在独立数据上可重复；两类对应不同的临床结局。文中一项都没有给出——没有用全转录组做无监督聚类作对照，没有在 GSE120521 或 GSE159677 上复现这两个亚型，也没有任何随访或斑块稳定性指标。所谓「molecular subtypes」目前只是五个基因表达值的一个二分割。

### 检验方法按样本量而不是按分布来选，且 n = 3 时报出的 P 值在所选检验下不可能出现

「Statistical analysis」一节写：「For comparisons between two groups, the Mann-Whitney U test was used for n ≤ 5 or abnormally distributed data, while the two-tailed unpaired Student's t-test was used for n > 5 data points with a normal distribution.」把检验方法绑定在样本量上，等于承认 n ≤ 5 时不做正态性判断，同时默认 n > 5 就一定正态——这两条都与统计学常识相反。

更硬的问题出在算术上。Mann-Whitney U 的双侧精确检验在 3 对 3 时，全部可能的秩排列只有 C(6,3) = 20 种，最小双侧 p 值为 2/20 = 0.1；3 对 4 时为 2/35 ≈ 0.057。也就是说，在每组三例的设计下，无论组间差多大，Mann-Whitney 都不可能给出小于 0.05 的 p 值。而 Fig. 6 的图注明确写着「(B–C) Relative protein expression levels of Trem2 in aortas of WT and high-fat diet-fed Apoe−/− mice (n = 3)」「(I–K) Western blot analysis ... (n = 3)」，正文对应处却报告「significantly elevated ... (P < 0.05)」与「markedly suppressed ... (P < 0.05)」。这两处要么违反了自述的检验规则（实际用了 t 检验），要么 p 值不是从所述检验得来。方法节与结果节必须有一处是错的。

### 96 个模型与 23 个模型两个数字对不上，且没有交叉验证方案与独立测试集

「Screening of key PRGs in AS」一节的叙述是：「The predictive importance of PRGs was evaluated using 96 machine learning models, which demonstrated good predictive ability (Supplementary Fig. 2). Additionally, in 23 of these models, the average ranking of genes across models identified the most significant predictors (Fig. 2C, Supplementary Fig. 3).」

这里至少有三处无法理解。其一，96 与 23 是什么关系？是 96 个模型里有 23 个通过了某个筛选，还是排名只在 23 个模型上做？句子给出的语法不支持任何一种解释。其二，「good predictive ability」没有任何指标——没有 AUC、没有准确率、没有混淆矩阵，读者只能去看补充图。其三，整个机器学习流程没有交代重采样方式（几折、是否分层、是否嵌套）、没有随机种子、没有独立测试集，也没有说明 96 个模型是哪些算法族（随机森林、SVM、XGBoost、GLM 的组合？）以及超参数如何确定。在这种信息量下，「机器学习筛选」实际上无法被复现，也无法被质疑。

### 从 36 个基因收敛到 5 个的过程，每一步都在同一个集合里做减法

把筛选流程按文中顺序排出来：36 个 PRG 做 PPI 得到 30 个连通的基因；cytoHubba 四种算法各取前 10，四者交集得到 9 个 hub 基因；对这 9 个做 LASSO，保留 8 个；最后「the intersection of the LASSO-selected genes with the top 5 genes from machine learning rankings yield 5 core genes」。

问题在于「top 5 genes from machine learning rankings」是在哪 9 个基因里排名。如果排名池就是那 9 个 hub 基因，那么「取前 5」是从 9 个里按定义挑一半，交集必然落在 5 个之内——这一步没有增加任何约束，只是把 LASSO 保留的 8 个再按排名截断。整个过程没有一步引入外部信息（独立队列、功能实验、文献先验），全部在同一份表达矩阵、同一批基因上做递减。这种设计会稳定地产生一个「看起来经过五重筛选」的小基因集，但其稳定性从未被检验：换一种特征选择方法、换一个随机种子，得到的可能是另外五个基因。

### 动物实验把基因型与饲料同时改变，无法把表型归因于动脉粥样硬化

「Animals」一节写：「Apoe−/− mice were fed a high-fat diet (HFD; Junke Biological Co., Ltd., Nanjing, China) for 16 weeks. Wild-type C57BL/6 mice on a normal diet served as the control group.」对照组是野生型加普通饲料，实验组是 Apoe 敲除加高脂饲料，两个变量同时变化。

因此 Fig. 6A–C 报告的「Trem2 mRNA and protein expression were significantly elevated in the aorta compared to WT controls」只能说明「Apoe 缺失叠加高脂饮食的主动脉 Trem2 高于野生型普通饲料」，不能说明升高来自斑块形成，也不能排除来自高脂血症本身或 Apoe 缺失本身。要拆开这两个因素，至少需要 Apoe−/− 普通饲料组与野生型高脂组；两者都缺。对于一篇把 TREM2 定位为「AS 进展调节因子」的论文，这个对照缺失直接影响到结论的归因层级。

### 单条 siRNA、无回补、无通路抑制剂对照，因果推断只有一层

体外部分用「50 nM of si-NC or si-TREM2」处理 ox-LDL 负荷的 THP-1 来源巨噬细胞，随后测 Oil Red O、NLRP3、GSDMD-N、Caspase-1 p20、IL-1β、IL-18、LDH 与 CCK-8。全文只给出一条 siRNA 序列（「5'-GGAAGAUGAUGGGAGGAAA-3'」），没有第二条独立序列，没有回补实验，也没有用 NLRP3 抑制剂（如 MCC950）或 caspase-1 抑制剂做通路阻断对照。

在这种设计下，「TREM2 促进焦亡」只能读作「敲低 TREM2 后这批焦亡标志物下降」，而 siRNA 的脱靶效应、转染试剂本身的毒性、以及敲低导致的细胞状态整体改变都无法排除。尤其值得注意的是 LDH 与 CCK-8 这两个「细胞整体状态」指标也同向下降，这既可能反映焦亡减少，也可能反映细胞活力与膜稳定性因其他原因改变。要区分两者，需要一句关键对照：敲低 TREM2 但用 NLRP3 激活剂强行拉动通路，看表型是否被逆转。

### 无法核实（需补充材料）

GSE100927 的平台类型与探针注释方式；差异分析是否做了多重比较校正及其方法；机器学习 96 个模型的具体算法、超参数、重采样方案与随机种子；「23 of these models」的含义；五个核心基因的 AUC 数值、95 % 置信区间与判定 cutoff；CIBERSORT 的置换检验 p 值与去卷积拟合优度；ConsensusClusterPlus 的 k 值选择统计量（delta area、PAC）；sva 所校正的批次变量；动物每组例数与随机化、盲法；siRNA 转染效率与脱靶评估；NLRP3 抑制剂的对照实验。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
