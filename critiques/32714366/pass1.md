# 结直肠癌 lncRNA 相关竞争性内源 RNA 网络的构建与综合预后分析（*Frontiers in Genetics*，2020）
证据基础：全文（*Frontiers in Genetics*，2020；DOI: 10.3389/fgene.2020.00583，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 三个"验证集"是从主队列里随机抽的子集，不是验证

`## Construction of Nomogram` 写"There were 335 patients included in the nomogram, and the whole enrolled cohort was considered as the primary cohort. Fifty percent, 70%, and 90% of patients from the primary cohort were randomly selected as validation sets."模型在主队列（全部 335 人）上拟合，随后从同一批人里随机抽出 50%、70%、90% 作为"验证集"，三个子集彼此重叠，且都与训练数据重叠。这不是验证，是同一数据的重复抽样。后果可以直接在数字上看到：同一个模型在主队列的 C-index 为 0.838（95% CI 0.785–0.891），在三个"验证集"中却分别为 0.822、0.845 与 0.842，其中两个高于主队列。随机子集的 C-index 若真由同一模型算出，只应在主队列值附近波动并因样本缩小而区间变宽，不可能系统性地更高。正文把它们并列展示，读者会以为模型在三个独立队列中得到了重复。

### 预后基因的初筛在 161 个 lncRNA 上做逐一检验，没有校正

`## Survival Analysis` 写"Using univariate Cox regression, the associations between overall survival (OS) and the lncRNAs, miRNAs, and mRNAs in the ceRNA network were assessed. Genes with a P < 0.05 in the univariate Cox regression analysis were included into the stepwise multivariate Cox regression analysis."被检验的候选是网络中的 161 个 lncRNA、97 个 miRNA 与 161 个 mRNA。在零假设为真时，按 α=0.05 计算，161 次检验的期望假阳性约为 8.05 个；本文报告"14 lncRNAs, 11 miRNAs, and seven mRNAs"具有显著预后价值，三个数字分别只比各自的期望假阳性数高 6、6 与 2 个。也就是说，初筛得到的基因列表中相当一部分完全可以由随机波动解释。作者没有对初筛做 FDR 控制，也没有在独立数据中复核这 14、11、7 个基因。

### X-tile 的最优切点与 Cox 模型用的是同一批生存数据

`## Survival Analysis` 写"The optimal cutoff values for RNA expression were determined by X-tile software"，X-tile 的原理是扫描所有可能的切点并选出使组间生存差异最大者，而这一步正是在同一批 335 例的生存数据上完成的。紧接着用这批已被最优化的分组去做 univariate Cox 并取 P<0.05，再进入 stepwise 多因素。整个链条里，切点、入选基因、系数三者都来自同一份结局数据，没有任何一步使用与结局无关的信息。风险评分的公式在方法中未给出（没有列出系数），只在结果中出现基因名单，读者无法判断最终的九个 lncRNA 系数来自哪一步回归。

### 风险评分再按中位数二分，显著性由分组方式保证

`## Survival Analysis` 写"utilizing the median of the risk scores of lncRNA, miRNA, and mRNA as the threshold, we classified the risk into high and low"。三套评分各自按本队列中位数切成 168 与 167 两组（Table 1 的人数正是 168 与 167），因此每组各占一半，组间比较的自由度与事件数被最大化，log-rank P 值在这种设计下天然偏小。Table 1 给出的多因素 HR 分别为 lncRNA 风险 4.900（2.485–9.662）与 miRNA 风险 4.027（2.155–7.524），效应量之大在结直肠癌预后文献中并不寻常——原因不难推断：风险评分本身就是用同一批生存数据拟合出来的，再把它当作"基线协变量"放回同一个模型，等于让结局参与了自变量的构造。

### 全文没有报告死亡例数与随访时间

Table 1 只写"Patient N = 335"，逐行给出各变量的例数，但没有一行是事件数或随访时长。`## Establishment and Internal Validation of the Nomogram` 报告 C-index、AIC 与三个验证集的 C-index，却始终没有说明这 335 人中有多少人死亡、中位随访多久、删失比例多少。没有事件数，就无法判断 22 个 RNA 与若干临床变量构成的多因素模型是否过拟合；没有随访时间，就无法判断 1 年、3 年、5 年预测所依据的风险集是否足够。这是预后模型论文最基本的一项报告要求，本文完全缺失。

### 把"肿瘤复发"与"肿瘤状态"当作基线预后因素

Table 1 的变量列表里有"Tumor recurrence"（No 261、Yes 74）与"Neoplasm cancer"（Tumor free 153、With tumor 182）。前者是随访期发生的事件，后者是随访时的状态，两者都不是基线变量。把它们放入"预测总体生存"的 Cox 模型，属于用未来信息预测未来：患者必须先活到复发，才会被标记为"复发"，这种变量与生存时间的关联部分是定义造成的。Table 1 显示复发组的 HR 为 0.740（0.348–1.572），方向甚至与常识相反，正说明这类变量在模型中的行为不可解释。同样，"Residual tumor（R1+R2）HR 2.948"是术后病理信息，尚可作为基线，但与复发变量混在一起，读者无法分辨模型的时间零点。

### 列线图的变量在表与正文之间对不上

`## Establishment and Internal Validation of the Nomogram` 先写"The independent prognostic indicators of CRC include the age, N stage, M stage, lncRNA risk score, and miRNA risk score"，紧接着写"The smallest AIC value and highest C-index occurred when we incorporated five variables (age, tumor stage, lncRNA risk score, miRNA risk score, and mRNA risk score)"。前一句的五个变量含 N 与 M，后一句的五个变量含 tumor stage 与 mRNA 风险，两组清单只有 age、lncRNA 风险、miRNA 风险三项重合。Table 1 的多因素列只在 Age、N、M、lncRNA risk、miRNA risk 五行有数值，tumor stage 与 mRNA risk 的多因素格是空的。列线图究竟用了哪五个变量，从表与正文都无法确定。

### 网络构建的数量在两处对不上

`## Construction of a ceRNA Network` 写"Ultimately, we selected 161 DElncRNAs, 97 DEmiRNAs, and 161 DEmRNAs for the construction of the ceRNA network"，lncRNA 与 mRNA 都是 161 个；而摘要写"One hundred sixty-one CRC-specific lncRNAs, 97 miRNAs, and 161 mRNAs were identified"。两处一致，但这个巧合本身可疑：网络中 lncRNA 与 mRNA 的数目恰好相同，而正文又说"these 97 miRNAs were found to interact with the 161 of the DEmRNAs"，即 miRNA 与 mRNA 的靶向关系筛出的也是 161 个。考虑到 DEmRNA 总数为 2,086，与 97 个 miRNA 有靶向关系的基因远不止 161 个，这个数字更可能是把 lncRNA 的 161 误抄到了 mRNA 一栏。网络规模直接决定后续 Cox 的候选集，这一处需要核对原始输出。

### 无法核实（需补充材料）

335 例的死亡数与中位随访；风险评分公式中各 RNA 的系数；九个 lncRNA、八个 miRNA、五个 mRNA 的入选路径（stepwise 的进入与剔除标准）；X-tile 得到的具体切点数值；三套风险评分的表达值单位与归一化方式；50%、70%、90% 随机抽样的随机种子；C-index 的计算是否做了乐观度校正；列线图五个变量的最终清单；ceRNA 网络构建时是否用表达相关性约束 lncRNA–miRNA 配对；Supplementary Table S1 至 S5 的实际内容（正文只有外链）。以上均未提供，本批判无法核实。

DeepSeek
