# 预测疾病因果 miRNA 的计算模型（*Frontiers in Genetics*，2019）
证据基础：全文（*Frontiers in Genetics*，2019；DOI: 10.3389/fgene.2019.00935）

## 第一遍：研究方法与统计

### 在 2.46% 的正例率下只报 ROC-AUC，指标与问题不匹配

数据集包含 616 个 miRNA 与 440 个疾病，全部可能的配对是 616 × 440 = 271,040 个，其中被标为因果的只有 6,667 个，正例率约 2.46%。在这种极不平衡的设定下，ROC 曲线的横轴（假阳性率）以整个负例空间为分母，少数类别的排序质量会被大量真负例稀释，因此 ROC-AUC 0.928 完全可以与"前 100 个预测里只有几个正确"并存。作者没有报告 precision-recall 曲线、没有报告 top-k 精确率、没有报告富集倍数。对一篇声称"预测新的因果关联"的论文，读者真正需要的是"我按分数取前 N 个，能命中多少"，而本文给出的指标回答不了这个问题。作者在文中也没有给出任何阈值下的灵敏度与特异度，ROC 曲线之外没有任何可操作的数字。

### 全文没有与任何已有方法做对比

Introduction 自己列出了这一领域的代表工作：RWRMDA（Chen et al., 2012）、BNPMDA、MDHGI、LMTRDA、LRSSLMDA，并归类为"score function–based、complex network algorithm–based、machine learning–based、multiple biological information–based"四类。但 Results 里没有把这些方法在同一训练/测试划分上跑一遍，也没有引用它们在可比设定下的已发表 AUC。没有基线，0.928 这个数字既不能说明 MDCAP 优于前人，也不能说明它优于"按 miRNA 的已知疾病数排序"这种一行代码的启发式。这一项缺失使论文的核心主张——一个更好的预测器——在方法学上无法被评估。更麻烦的是，本文所用的相似度构造（疾病语义相似、miRNA 功能相似、GIP 核）与那些被引方法大量重叠，读者无法判断增益来自新算法还是来自数据版本更新（HMDD v3.1 比前人使用的版本更大）。

### 超参数在同一套十折交叉验证上调，又用同一套交叉验证报成绩

Methods 写 "10-fold cross-validation was performed on training set to optimize parameters"，Results 随后报告 "MDCAP achieved overall reliable prediction accuracy with an AUC of 0.925 on 10-fold cross-validation"。也就是说，调参所用的划分与报成绩所用的划分是同一套，属于在同一验证集上做模型选择再报告该验证集的表现，天然乐观。作者做了十次随机重复（平均 0.927 与 0.930）与五折重复（0.922 与 0.932），但重复的是数据划分，不是嵌套的超参数搜索，因此并没有消除这一偏倚。要给出无偏估计，需要嵌套交叉验证或一个完全独立的第三方数据集。文中"repeated ... randomly for 10 times"的做法只降低了划分带来的方差，降低不了选择带来的偏差，两者常被混为一谈。若把调参过程也算进重复（每次重新搜索），得到的均值通常会更低。

### 把"训练集中未出现过的 miRNA 或疾病"从测试集剔除，测试集被筛成了热点

Methods 明确写 "associations where the miRNA or disease name was not included in training set were discarded from the testing set since no prediction result will be produced for such associations"。这一处理在技术上是必要的（否则无法打分），但后果是测试集只剩下"该 miRNA 与该校疾病在训练集中都至少出现过一次"的配对，也就是文献研究最充分的那部分节点。冷启动情形——全新 miRNA、全新疾病——被系统性地排除在评估之外，而这恰恰是预测工具最有价值的场景。于是 0.928 描述的是一批"已被大量研究覆盖的节点之间的连线"，其难度低于真实应用。这一筛选还有一个副作用：它使测试集的正例率高于全集，测试集与全集的正例分布不同，指标因此不能直接外推到"给全部 271,040 个配对排序"的场景。

### 模型由五个部件拼成，却没有一个部件的贡献被单独量化

MDCAP 的输入包括疾病语义相似、miRNA 功能相似、高斯互作谱核相似、hub promoted index 调整后的转移矩阵，以及两路标签传播的分数合成。全文没有消融实验：逐一去掉某一项相似度、去掉 hub 调整、或只用单路传播，AUC 会变化多少，读者无从知道。其中 hub promoted index 的引入理由是一个观察——"we found miRNAs with a higher number of causal diseases were more conserved"——这属于用数据中的相关性去设计模型，若不给出该调整前后的对比，就无法判断它是提升了泛化还是仅仅拟合了训练集的热点结构。更彻底的做法是做一个"仅用 GIP 核"的极简基线，若它与完整模型相差无几，则五个部件的必要性都需要重新论证。

### 负例如何构造始终没有交代

标签传播需要一个二部图与一组已知标签，但本文从未说明 271,040 个配对中除 6,667 个正例之外的配对如何处理：是全部当作负例、当作未标记、还是在计算中忽略？正文与 Methods 摘要层面都没有交代，只写 "performed the label propagation on two matrices separately"。若把未标记配对一律视为负例，则问题退化为正例-未标记学习（PU learning），直接用普通二分类的 ROC 评估会系统性高估性能；若忽略未标记项，则传播的归一化方式需要说明。这一处是整个模型的地基，缺失使第三方无法判断分数的语义。它也解释了为什么前五名的分数都挤在 0.15–0.25：标签传播在稀疏二部图上的解本身就集中在低值区，若不说明归一化，读者会误以为 0.24 已经"接近 1"。

### 相关性分析用的统计量与数据分布不匹配

Fig. 3C 与 Fig. 4A、4B 都用"线性平滑 + 95% 置信区间阴影"呈现，正文只写 "cdn of miRNAs is positively correlated with miRNA family member numbers" 与 "cdn also has a significant negative correlation with SNP number"。三处都没有给相关系数、没有给检验方法、没有给 P 值、没有给 n。而依据作者自己的描述，"~50% of all the miRNAs have no causal information for any diseases"，即 cdn 是零膨胀且重尾的分布；在这种情况下线性拟合与 Pearson 相关都不合适，应报 Spearman 并说明零值处理方式（是否剔除、是否用零膨胀模型）。图形好看不等于统计正确。此外 Fig. 3C 的横轴"associated disease numbers"与纵轴"causal disease numbers"存在包含关系——因果数是关联数的子集——两者的正相关有相当一部分是构造性的，不能全部读作生物学规律。作者在正文对这一点的表述是"significantly correlated"，而四个字之上的统计支撑并不存在。

### 无法核实（需补充材料）

precision-recall 曲线、top-k 精确率与富集倍数；任何基线方法在相同划分下的性能；嵌套交叉验证或独立外部数据集的结果；五个模型部件的消融数据；未标记配对的构造方式；相关系数、检验方法与 P 值；训练集与测试集的划分文件；各步骤的参数取值与收敛判据——正文与 File S1 的摘要层面均未提供，本批判无法核实。

DeepSeek
