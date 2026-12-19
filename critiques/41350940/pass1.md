# IGF2BP3 识别 m6A 调控小鼠精子发生中的组蛋白—鱼精蛋白替换（The EMBO Journal，2025）
证据基础：全文（The EMBO Journal，2025；DOI: 10.1038/s44318-025-00659-y）

## 第一遍：对照设置、分组选择与统计处理

### 对照组是杂合子而不是野生型

从 Fig. 2 起，绝大多数比较的分母是 Igf2bp3+/− 小鼠，而不是 +/+。Fig. 2B 同时列出三组（8、8、28 只），但机制实验（Figs. 3–5）的对照统一用杂合子。方法节交代了原因的一半：为加快获得敲除雄鼠，作者让"sub-fertile Igf2bp3−/− males"与"fertile Igf2bp3−/− females"交配，即部分敲除小鼠来自敲除×敲除的组合。这意味着这些个体的卵母细胞里没有母源 IGF2BP3 蛋白，合子缺失与母源缺失叠加在一起；而对照组杂合子仍带一个功能等位。用杂合子作对照，既无法排除单倍剂量不足，也无法把表型干净地归给合子基因型。

### 依表型挑选动物进入机制实验

方法节写明："To minimize variability and more accurately reflect the mechanisms by which IGF2BP3 regulates spermatogenesis, Igf2bp3−/− male mice with impaired fertility were selected for the experiments presented in Figs. 3–5"。这是一句坦率但危险的交代：先看生育力表型，再决定哪些动物进入机制研究。文中同时承认敲除雄鼠的生育力从亚fertile到不育不等（生育力队列 36 只）。按表型筛选会把效应量放大，并使机制结论只适用于"表型严重"的亚群；若轻症与重症的分子基础不同，结论就不能外推到整个敲除群体。

### 组学筛选用了未校正的 P 值

差异表达的标准是"|log2 (fold change)| > 1.5 and corresponding statistical significance (P value < 0.05)"，由 DESeq2 给出，但没有使用校正后 P（FDR）。在检测上万个转录本时，以未校正阈值筛选会把大量假阳性带入下游；而 Fig. 4F 的 426 个"翻译效率升高且为 IGF2BP3 靶标"的基因，正是建立在这一阈值之上。翻译效率定义为 RNC-seq 与 RNA-seq 的 FPKM 之比（TE = FPKM_RNC / FPKM_RNA），比值本身没有不确定度估计，作者只用 Wilcoxon 检验比较两组分布，未对单个基因的 TE 变化做统计检验。RNA-seq 与 RNC-seq 的生物学重复数在方法与图注中都没有出现。

### eCLIP 的重复一致性与峰判定

两个 IP 与两个 size-matched input 配对，得到 16,579 与 28,494 个峰、5,095 个重叠靶基因；峰的门槛是 log2(fold change) > 2 且 −log10(P) > 2。文中给出的重复一致性证据是最小二乘回归的 R²，没有 IDR（不可重复发现率）或其他重复间一致性统计。此外 eCLIP 用的是整只成年睾丸，而功能实验的对象是分选后的圆形精子细胞；跨细胞类型的结合图谱与单一细胞类型的功能读数之间存在映射误差，文中以"生殖细胞特异表达基因"的过滤来缩小这一差距，但过滤依据来自他人 scRNA-seq 数据，不是本文的验证。

### n 的含义在不同面板间漂移

qPCR、RIP-qPCR、MeRIP-qPCR 多为 n = 3 biological replicates，这一层写得清楚。问题出在图像类指标：Fig. 7F 写"n = over 88 cells from three biological replicates"，把细胞数当作 n；Fig. 2I 写 n = 4 biological replicates，Fig. 2K 写 three biological replicates。生育力队列为 36、18、18 只雄鼠，但同窝兄弟共享母体与笼位环境，彼此不独立，文中未用混合效应模型处理窝别效应。

### 检验选择与一处自相矛盾

统计节写"GraphPad Prism 5 ... Student's t test or ordinary one-way ANOVA"，未写事后检验方法，未提多重比较校正；同一篇的试剂与软件表中却列"GraphPad Prism 9.0"。统计节还列出"EMSA"，而全文没有任何电泳迁移率变动实验。这两处说明方法段与正文在定稿时没有对齐。

### 无法核实（需补充材料）

RNA-seq 与 RNC-seq 的重复数与 TE 的统计检验；eCLIP 两个重复的 IDR；筛选所用 P 值是否经 FDR 校正；按表型入选的动物数量与原始分组；各图像面板的细胞计数单元。

DeepSeek
