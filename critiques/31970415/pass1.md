# SIRT6 协同 CHD4 促进染色质松弛与 DNA 修复（*Nucleic Acids Research*，2020）
证据基础：全文（*Nucleic Acids Research*，2020；DOI: 10.1093/nar/gkaa006）

## 第一遍：研究方法与统计

### 全篇统计方法只有一句话，而多数图是四组以上

Methods 的 "Statistical analyses" 一节全文为 "All data were evaluated by Student's t-test. A P < 0.05 was considered statistically significant"，其后只解释星号含义，没有正态性检验、没有方差不齐时的替代检验、没有多重比较校正的名字。而 Fig. 6E、6F 每张图同时含 NS、SIRT6 siRNA、CHD4 siRNA、SNF2H siRNA 四条曲线，并叠加有无 "20 μM ATM inhibitor (ATMi, Ku55933)"，构成四到八组；Fig. 4A–C 是 NS、SIRT6、CHD4 三组各有 I-SceI 有无的 2×3 结构。多组逐对做 t 检验，族错误率随比较次数上升，而全文没有一个 P 值附带自由度、检验的具体比较对象或每组 n。以 n = 3 的样本量做多组比较，即使真有差异也常检不出，反之一次偶然的方差偏小就能给出 ***。图注反复用 "NS, P > 0.05" 支撑"与 ATMi 相当"这类等价性结论，这是把未能拒绝原假设当成等价证据，而四组之间要谈等价，需要事先设定的等效界值。

### 免疫荧光焦点计数把细胞当成了独立观测

Fig. 6E 图注写 "The data represent the means ± SEM (n = 40-50, NS, P > 0.05, ***P < 0.001)"，Fig. 6F 写 "n = 50-100"，Fig. 7B、7C 写 "n = 100"。这三个数字是每张玻片计数的细胞数，不是独立实验批次；若以细胞为统计单元，同一皿内细胞的焦点数彼此聚集、不独立，而误差棒又被 40 到 100 这个分母压得极小，"敲低 SIRT6 与加 ATMi 造成的修复缺陷相当"这类不加区分的结论就格外容易成立。Methods 另写 "At least three independent experiments were performed in all cases"，与图注的 n 是两套口径，作者始终没有说明检验究竟用细胞还是用培养批次，也没有说明每组细胞来自几只玻片、几次独立同步。Fig. 6E 还写 "Background foci numbers were subtracted"，但背景如何测定、扣除多少、计数是否盲法，三件事都没有交代；焦点计数由人工在共聚焦图像上完成时，这一环恰是最容易带入倾向的地方。

### 同一种损伤在五处用了五个剂量

Fig. 1E 与 Fig. 2A 的依托泊苷条件写作 "40 μM VP16 ... for 1 h"，顺铂为 "10 μM ... for 1 h"，UV 写 "200 J/m2"，并以 "0.5% BSA" 作为非基因毒对照；照射剂量则依次为 Fig. 1F 的 "10 Gy IR"、Fig. 6E 的 "2 Gy IR"、Fig. 6F 的 "3 Gy IR"，到 Fig. 7B、7C 又回到 "10 Gy"。10 Gy 与 2 Gy 造成的初始断裂数相差数倍，γH2AX 消退的绝对时程无法横向比较，而全文把各图读作同一命题的重复验证。Fig. 4C 的氯喹救援只有一个未标剂量的条件（图注仅写 "with or without chloroquine treatment"），ATMi 也只有单一的 "20 μM"，两者都没有剂量梯度或时长-效应关系，读者无法判断所用浓度是否已落在效应平台。Fig. 6D 的微照射用 "365 nm pulsed nitrogen UV laser (16 Hz pulse, 41% laser output)"，却没有给出每个核的脉冲数与能量，跨批次的损伤量无法标准化，而这正是微照射实验最需要固定的一项参数。

### G1 与 G2 两个时相来自两个细胞系、两种同步压力

Methods 写 "For cell enrichment in G1 phase, A549 cells were synchronized by 48 h serum starvation"，而 "For cell enrichment in G2 phase, HeLa cells were first synchronized by double thymidine arrest (12 h incubation with 2 mM thymidine, 10 h release, 12 h incubation with 2 mM thymidine)"，释放 6 h 后再加 "5 μM RO-3306"。于是"G1 期 NHEJ 依赖 SIRT6/SNF2H、G2 期 HR 依赖 SIRT6/CHD4"这一分工，是 A549 与 HeLa 两种背景、两种同步压力下各自得到的一半结论拼接而成，没有任何一张图在同一细胞系内并列比较两个时相。48 h 血清饥饿本身抑制 mTOR 与整体翻译，对 DDR 蛋白丰度与细胞大小的连带影响未被讨论；RO-3306 抑制 CDK1，而 CDK1 活性是 DNA 末端切除所必需，作者虽在 Discussion 用四段文献为这一选择辩护，却没有出示本体系内的切除标志（如 RPA 焦点）作为对照。作者在 Discussion 自陈 "Analysis of compacted DSB repair using γH2AX enumeration is best carried out in hTERT immortalized cells"，紧接着给出的是未经展示的 "∼5–10% cells with >10 γH2AX foci"（data not shown），即同步本身带来的背景损伤只能靠一句自述交代。

### 催化活性只有遗传学替代，没有酶学测定

"SIRT6-H133Y" 被用来代表催化失活，Fig. 3A、3B 显示它不能回补 CHD4 招募。但全文没有一次体外去乙酰化反应，也没有 H3K9ac 的定量免疫印迹——H3K9ac 只在 ChIP 中出现（Fig. 3C），且该图的结果是"敲低 SIRT6 后 I-SceI 诱导的 H3K9Ac 下降消失"，本身是阴性方向的证据。H133Y 既可能废掉催化中心，也可能改变折叠并影响 C 端结构域的暴露；作者又同时主张催化活性与 C 端结构域两者都必需（Fig. 3D），却仅用同一个点突变体去分离这两个要素，缺一个"催化失活而 C 端完整"的独立构造，也缺 H133Y 与野生型蛋白半衰期、表达量的对照。Fig. 4F、4H 与 Fig. 7G 的救援实验沿用同一批缺失突变体，其中 ΔC 与 Core 在结构上互相重叠，"两者都失败"因此无法区分究竟是缺了 C 端结合面，还是整体折叠受损。

### ChIP 与 reChIP 的定量口径没有交代

Fig. 2B 的招募幅度写作 "up to ∼3-fold enrichment"，Fig. 2D、3B、5C、5E 的 sequential ChIP-reChIP 全部只用一对引物（Methods 仅列 "HRChIP.S" 与 "HRChIP.R"），未报告引物扩增效率、input 校正方式与 IgG 背景的绝对数值。断裂位点两侧的富集本应随距离衰减，单一对引物无法区分"结合在断点"与"结合在邻近区域"。reChIP 的抗体顺序被固定为"先 SIRT6 后 CHD4"或"先 H3K9me3 后 CHD4"，反向顺序未做；顺序一旦固定，就无法排除第一次沉淀改变了复合体构象或表位可及性。超声波破碎后的片段分布也未给出，而片段过大或多聚体会同时抬高两个抗体的信号。Fig. 5G 用 CHD4 与 HP1γ 双敲低做上位实验，结论写作 "rescued or at least alleviated the HR defect"，但双敲低的叠加效率未验证，也无法排除 HP1γ 敲低本身改变了异染色质总体状态。

### 无法核实（需补充材料）

各图用于检验的独立批次与细胞数口径；多重比较的校正方法；血清饥饿与双胸苷同步后的细胞周期分布原始图；H133Y、ΔC、Core 各突变体的表达量与稳定性；ChIP 引物效率与 input 校正；ATMi 与氯喹的抑制/救援效率验证；作者在 Discussion 中提及但标注 "data not shown" 的高焦点细胞比例——所据文本均未提供，本批判无法核实。

DeepSeek
