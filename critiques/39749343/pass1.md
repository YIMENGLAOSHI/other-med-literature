# 液-液相分离相关基因特征用于结肠癌预后预测（Frontiers in Immunology，2024）
证据基础：全文（Frontiers in Immunology，2024；DOI: 10.3389/fimmu.2024.1514613）

## 建模流程的顺序问题

Methods 的流程是：TCGA-COAD 内筛差异基因→与 DrLLPS 的 4494 个基因取交集→单因素 Cox 得 253 个预后相关基因→在 TCGA 与 GSE39582 合并的 1010 例上做无监督聚类→按 1:1 随机分训练集与测试集→LASSO Cox 建 14 基因模型。

问题出在随机切分的位置。253 个基因是在全部样本（含后来的测试集）上由 Cox 筛出的，聚类也在全部 1010 例上完成。测试集从第一步起就参与了特征选择，其 AUC 不构成独立验证。真正的外验证应按队列切分：TCGA 建模、GSE39582 验证，或反之。本文把两队列先合并再随机切，等于用同一批数据做了两次拟合。

## 终点被合并成一个词

Fig. 2D 称 "Survival curves of OS in two LLPS clusters based on 1010 colon cancer patients"，但两个队列的终点不同：TCGA 提供 OS，GSE39582 提供的是复发/无复发生存。Fig. 5H 用 TCGA 的 PFS，Fig. 5I 用 GSE39582 的 RFS。同一模型在三个终点上分别展示，正文却统一称 OS。事件定义不同的样本混在一起做 Cox，风险比的含义无法解释。

## 批次校正与结局混杂

Methods 用 sva 的 ComBat 校正 TCGA TPM 与 GSE39582 表达谱的批次。两队列的差异不只在平台：随访终点、手术年代、辅助治疗策略都不同。以"队列"为批次做校正，会把与结局相关的队列差异一并抹去；校正后再合并，模型学到的信号有多少来自生物学、多少来自被平滑掉的技术差异，无法拆分。

## 差异基因的筛选标准前后不一

Methods 写 "screening criteria of P<0.05 and |log2FC|>1"，Results 写 "adj. p<0.05 与 |log2FC|>1"，得到 8002 个差异基因。若用未校正 P，8002 这个数在 2 万基因的背景下不难达到；若用校正后 P，则需要交代校正方法与检验次数。两种写法对应不同的假阳性率，读者无法判断 253 与 14 这两步筛出的是信号还是噪声。

## 三个切点与两套 AUC

"According to the median value of LRRS, patients in the train and test group were divided into high and low risk groups"——训练集、测试集、总体各用自己的中位数，三个切点不同，跨图比较"高危组"时比的可能不是同一群人。AUC 也有两套：Fig. 5C 报总体 1/3/5 年 0.677/0.730/0.697，Fig. 6D 报 LRRS 的 AUC 为 0.680。两处的时间点、样本与计算方式均未说明，也没有给置信区间。

## 免疫分析的检验数量

Fig. 7D 用 xCELL、TIMER、quanTIseq、EPIC、ConsensusTME、ABIS 六种算法各评数十种细胞类型，Fig. 7E–G 再叠加免疫功能、检查点基因与综合评分。统计方法只写"两组用 Kruskal-Wilcoxon、多组用 Kruskal-Wallis"，没有多重比较校正，也没有报告每个面板的检验个数。在数百次比较中挑出显著项，是这类图最常见的假阳性来源。

## 体外验证的强度

POU4F1 只在 HCT-8 一株细胞中过表达，读数是 CCK8、克隆形成、划痕与 transwell，n = 3 生物学重复。没有敲低或回补，没有剂量关系，也没有证明 POU4F1 与相分离有关——作者在讨论中承认这一点。以此支撑"关键基因"的定位，证据不足。

DeepSeek
