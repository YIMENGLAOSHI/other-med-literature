# 血浆TNFSF13B和TNFSF14作为儿童重症腺病毒肺炎的炎性指标（*Frontiers in Immunology*，2020）
证据基础：全文（*Frontiers in Immunology*，2020；11:614781；DOI: 10.3389/fimmu.2020.614781）

## 第一遍：研究方法与统计

### 对照组选择存在系统性偏倚

本文将20例"气管异物"儿童作为对照组，"who were verified without recent respiratory infections by clinical characteristics and image manifestations"。气管异物是需要急诊处理的外科疾病，这些患儿的临床基线（如病程、炎症反应、应激状态）与正常健康儿童或普通上呼吸道感染儿童都不同。异物刺激气道本身会引起局部炎症反应，可能导致BAL液中的某些细胞因子升高；同时，异物取出术通常在全麻下进行，手术应激也可能影响外周血炎症标志物水平。更关键的是，对照排除了"近期呼吸道感染"，但没有排除气管异物本身带来的"非感染性气道损伤"——而后者恰恰可能激活与HAdV感染重叠的炎症通路。如果作者想设"非病毒感染的呼吸道炎症"对照，应该招募细菌性肺炎或支原体肺炎患儿；如果想设"健康对照"，应该招募正常健康体检儿童。用"气管异物"作为对照，相当于用一种具有自身炎症性的疾病作为基线，可能高估或低估了HAdV感染组的真实差异。此外，对照组n=20、患儿组n=80（39 severe + 41 non-severe），组间样本量不平衡，Mann-Whitney秩和检验在不平衡样本量下的功效会受到影响。

### 多重比较校正的执行方式不可核实

本文同时检测了37种细胞因子的血浆和BAL两个部位（共74个比较），三组之间的两两比较涉及control vs non-severe、control vs severe、non-severe vs severe（3组×2部位=6套检验）。作者在Statistical and Bioinformatics Analysis节只写了"Data were considered significant at *P* < 0.05; *\*P* < 0.05; \*\*P < 0.01; \*\*\*P < 0.001; and \*\*\*\*P < 0.0001"，Table 1的注释a写"p values are two-sided and were adjusted by Bonferroni method for multiple testing"，但这个Bonferroni校正是针对什么范围做的？是每种细胞因子内部的两组比较（如TNFSF13B的control vs severe）做了Bonferroni校正？还是针对37种细胞因子×2部位做了全局校正？Bonferroni校正针对74个检验的话，校正后的α阈值应该是0.05/74≈0.0007——Table 2里很多P值（如p=0.0012、p=0.0034、p=0.0048）都高于这个阈值，校正后可能不再显著。但作者正文里却把P<0.05当作显著性阈值来解读，可能根本没有针对全局做校正。这在Bio-Plex 37-plex这种高通量细胞因子检测中是严重的方法学问题——假阳性率会非常高。

### 严重程度分类与BAL检查的"鸡生蛋"问题

本文的严重/非严重分类依据是2011年IDSA/PPID发布的儿童肺炎指南，包含机械通气、PaO2/FiO2<250、多叶浸润等指标。但BAL支气管镜检查本身就是针对"extensive pulmonary infiltrates or consolidation"的患儿执行的——也就是更可能属于severe组的患儿才会做BAL。这意味着"是否做BAL"这个选择步骤本身就与严重程度相关，而对照组（气管异物）也做了BAL（这是临床需要），但两组做BAL的原因完全不同。作者没有说明566例HAdV肺炎患儿中有多少因不需要BAL被排除、排除者的严重程度分布如何，这引入了选择偏倚：BAL组的severe比例可能高于未做BAL组。此外，Figure 1的流程图只给出了"566 evaluated → 80 enrolled"，中间各步的排除人数（混合感染、结核、严重共病、免疫缺陷等）全部缺失，读者无法判断80例入组样本的代表性。

### Luminex检测的下限处理可能引入偏倚

"For results under the limits of detection (LOD), the lowest value of the standard for each of the cytokines was used for statistics analysis"。将低于检测限的值替换为"最低标准值"是一种常用但有争议的处理方式：它会人为抬高真实为零或极低水平的细胞因子值，使两组间的差异被稀释或被放大（取决于哪个组更多值低于LOD）。Table 2里可以看到很多对照值被标注为"X.X2"（如IFN-a2的control值是1.48(1.48–72.67)，说明最小值就是LOD），而HAdV组的该细胞因子可能有一半低于LOD、一半高于LOD——替换为LOD后，中位数会被拉向LOD方向，但四分位距会被拉大。作者没有报告每种细胞因子在各组中低于LOD的比例，这使得无法判断哪些细胞因子的比较是在"可靠检测范围内"、哪些是被LOD替换稀释了。

### ROC分析没有外部验证，AUC的解读被夸大

正文报告TNFSF13B预测severe的AUC=0.7438，TNFSF14的AUC=0.7937，cut-off值分别是11324 pg/mL和9.525 pg/mL，对应的敏感度/特异度分别是76.19%/80.95%和76.19%/71.43%（Figure 4）。摘要里说"great potential to predict severe HAdV pneumonia"，但AUC在0.7–0.8之间属于"可区分但不算特别好"的范围（AUC>0.8才算good，>0.9才是excellent）。更重要的是，ROC完全在同一队列里做（39 severe + 41 non-severe，加上20 control），没有任何外部验证集——在566例初始筛查的大队列中，80例入组样本的AUC估计可能存在乐观偏倚。此外，ROC的95%置信区间（CIs）没有给出，无法判断这个"great potential"的估计精度。

### 无法核实（需补充材料）

Bonferroni校正的具体范围和校正后α阈值；Luminex检测各细胞因子的LOD值及各组低于LOD的比例；Figure 1流程图中各步排除人数及原因；566例初始筛查人群的严重程度分布及未入组原因；BAL组与未入组BAL组的基线比较（是否更严重）；ROC分析的bootstrap 95% CI及外部验证结果；TNFSF13B和TNFSF14 cut-off值在不同HAdV基因型（HAdV-3 vs HAdV-7）中的表现差异——正文均未提供，本批判无法核实。

DeepSeek
