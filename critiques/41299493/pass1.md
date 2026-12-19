# 基于尸检的心脏病变评估系统助力心源性猝死的定量诊断：机器学习模型的开发与多中心验证（*BMC Medicine*，2025）
证据基础：全文（*BMC Medicine*，2025；DOI: 10.1186/s12916-025-04529-6，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 预测变量里包含了结局定义的组成部分，模型实际上在预测「尸检有没有缺血性病变」

「Candidate predictors」一节列出的十五个候选变量中，有三个是「the stenosis degrees of left anterior descending artery (LAD), left circumflex artery (LCX) and right coronary artery (RCA)」，另有一个二分变量 MI（「MI was detected based on the gross and histopathological characteristics」）。而结局 SCD 的定义是「unforeseen sudden natural death from cardiac etiologies within a short period from the onset of symptoms, with postmortem cardiac lesions observed and with non-cardiac fatal causes obviated」；在此基础上，「sudden coronary artery death was defined as SCD caused by CAD」。

也就是说，冠状动脉狭窄度与心肌梗死不是与结局并列的预测因子，而是结局判定标准的一部分。最终入选的八个变量里，LAD、LCX、RCA、MI 占了四个，且 SHAP 排名第一位就是 LAD。用它们去预测 SCD，等于用「有没有冠心病」去预测「是不是冠心病猝死」，AUC 0.839 里有多大比例来自这一步同义反复，文中没有做任何拆分。要检验模型是否提供了超出既有诊断标准的增量信息，正确的做法是把这三个变量（以及 MI）从特征集中剔除后重跑，看 AUC 下降多少；若几乎不降，模型的价值就只在于把主观判断变成打分，而不是发现了新的判别信息。这个对照在文中完全没有。

### 用于「挑选最优模型」的那一份数据，被算进了「external validation」的区间

「Model construction」一节的流程是：八个算法在 SYSU 训练集上训练，「Models with the optimal combination of hyperparameters were primarily evaluated in SMU center. The model yielding the highest area under the receiver-operating characteristic curve (AUC) was elected as the final prediction model」。结果节也写「In the SMU dataset, the AUC ranged from 0.590 (K-nearest neighbor) to 0.840 (LR) and hence LR was elected as the final diagnostic model」。

SMU 因此承担的是模型选择集，而不是独立验证集。但摘要写「achieving an area under the receiver-operating characteristic curve (AUC) of 0.839 (95% CI: 0.821–0.858) in the training set and 0.840–0.907 across external validation cohorts」，这个区间正好以 SMU 的 0.840 为下限；Fig. 3D 的六条 ROC 曲线里也把 SMU 与另外四个中心并列。把选择集与验证集混在一个区间里报告，会使外部验证的表现看起来比实际更均匀——真正独立的是 CMU 0.907、JNU 0.856、XJTU 0.855、GMU 0.841 这四个数。

同一逻辑还影响训练集的 AUC。特征选择（LASSO 与 RF-RFE）与超参数网格搜索（五折交叉验证）都在同一份 SYSU 数据上完成，之后报告的 0.839 是回代值，不含任何嵌套重采样。一份 2284 例、八变量、事件占比 30 % 的模型，回代 AUC 与真实泛化 AUC 之间通常有 0.02 到 0.05 的差距，而这个差距被 SMU 的 0.840 恰好掩盖了。

### Table 1 的百分比在同一张表内换了分母，正文有一处算错

Table 1 的表头是四个列：训练集男性、训练集女性、测试集男性、测试集女性。逐行验算可以发现分母在行与行之间跳动。「Natural death (%)」的四个值是 637 (57.8)、350 (70.7)、418 (40.0)、183 (46.2)，而 637/1103 = 57.8 %、350/495 = 70.7 %、418/1046 = 40.0 %、183/396 = 46.2 %——分母都是该列的非 SCD 人数，不是列总数；「Sudden death (%)」同样如此。「Sudden coronary artery death (%)」却是 464 (79.9)、42 (40.0)、323 (87.1)、41 (58.6)，464/581 = 79.9 %、42/105 = 40.0 %，分母换成了该列的 SCD 人数。同一张表的三行用了两套分母，表注只说「Characteristics were summarized as frequency with percentage」，没有说明百分比的分母是什么。

正文还有一处纯粹的算错：「Three hundred seventy-one (26.2%) males and 70 (17.7%) females were diagnosed SCD」。测试集女性的 SCD 为 70、非 SCD 为 396，合计 466，70/466 = 15.0 %；17.7 % 恰好等于 70/396，也就是把非 SCD 列当成了总数。而同一段前面的训练集女性用的是正确分母（105/600 = 17.5 %）。同一个比率在两句话里用了两种算法，结论相差 2.7 个百分点。

### 人机融合实验的统计量与样本量对不上

「Human–machine fusion」一节的做法是：邀请四位资深与四位初级法医病理学家，各自独立判读 XJTU 的 181 例，然后「One-tailed Wilcoxon signed-rank tests were conducted to compare the differences of AUC, sensitivity and specificity of pathologists before and after the model assistant」。结果写「an increase of AUC and sensitivity was observed in both senior and junior pathologists (P = 0.004 and P = 0.01, respectively)」。

Wilcoxon 符号秩检验的精确 p 值取决于配对个数。四位病理学家构成的配对样本，单尾精确检验可能取到的最小 p 值是 1/2⁴ = 0.0625（全部同向改善时），因此在一个 n = 4 的组内，无论改善幅度多大，都不可能得到 0.004 或 0.01。这两个 p 值只有在把八位病理学家合并（n = 8，最小 p = 1/256 ≈ 0.0039）时才可能出现，而正文的措辞是「in both senior and junior pathologists ... respectively」，指向两次独立的组内检验。

检验方向的选择也值得追问。设计上病理学家在看过模型给出的概率后「freely made a decision whether to change their initial diagnosis」——既可以改得更对，也可以改得更错。对于这种双向可能的变化，用单尾检验预设「只会改善」，等于把一半的不确定性提前排除；而单尾检验在小样本下本就更容易得到显著结果。

### 临床转化队列的事件数不足以支撑七个变量的模型

「Clinical translation」一节报告：204 例胸痛患者中 25 例（12.3 %）诊断为 MI；Model 1 含性别、年龄、左室后壁厚度、右室前壁厚度、肺动脉瓣直径五个变量，AUC 0.697（95% CI: 0.578–0.817）；Model 3 在此基础上加入三支冠状动脉狭窄度，共七个变量，AUC 0.843。

25 个事件配五个变量，每个变量约 5 个事件；配七个变量则不到 4 个，都低于预测模型常用的每变量 10 个事件的经验门槛。在这种事件数下，AUC 的置信区间极宽（0.578 到 0.817 跨越 0.24），且系数估计高度不稳定——换一个随机种子或换一种交叉验证划分，入选变量与 AUC 都可能明显变化。文中没有做内部重采样（bootstrap 或交叉验证）来估计这种不稳定性，也没有报告任何校准指标。此外，摘要给出的同一模型置信区间是「0.697 (95% CI: 0.587–0.817)」，与结果节的 0.578 相差 0.009，两处至少有一处是笔误。

### Model 2 用造影测得的狭窄度去预测以造影定义的 MI

Fig. 4D 的三个模型是这样设置的：Model 2「only includes the stenosis degree of LAD, LCX and RCA」，Model 3 在此基础上加入性别、年龄与三项超声形态参数；两者的比较用单尾 DeLong 检验，P = 0.02。而 MI 的判定标准（「MI was detected based on the clinical symptoms, electrocardiogram test, serum myocardial injury biomarkers and coronary angiography」）本身就包含冠状动脉造影。

用一个由造影定义的结局，去评价一个以造影狭窄度为输入的参照模型，再宣布加入超声变量后「significantly increased」，这个比较的基线是被结局定义污染的。真正需要回答的问题是：在造影结果已知的前提下，超声形态参数能否提供增量信息——这需要把 Model 2 的判别力先校准到与结局判读相互独立，或者改用不依赖造影的 MI 定义（如心脏磁共振或尸检）。文中没有做这一步，P = 0.02 的增量因此不能直接解读为「超声形态学有独立价值」。

### 无法核实（需补充材料）

八变量 LR 模型的回归系数、截距与完整公式；各中心的校准曲线、校准斜率与截距、Brier 评分；剔除 LAD、LCX、RCA、MI 后的模型 AUC；训练集的嵌套交叉验证结果；Table 1 各行百分比的分母定义；测试集女性 17.7 % 的计算依据；人机融合实验两次组内检验的配对个数与原始 p 值；临床队列中未做造影的 15 例如何判定 MI；超声与尸检测量的换算公式及其误差；外部五中心的伦理批件；缺失值插补前后的变量分布对比。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
