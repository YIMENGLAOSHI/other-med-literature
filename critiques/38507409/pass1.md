# 突触稳态短暂借用 Hebbian 机制以产生对失活的多相响应（*Cell Reports*，2024）
证据基础：全文（*Cell Reports*，2024；DOI: 10.1016/j.celrep.2024.113839，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 一条七点时相曲线由七个独立培养批拼成，时间与批次无法分离

"RESULTS" 开头写 "we recorded miniature excitatory postsynaptic currents (mEPSCs, or minis) from neuronal cortical cultures chronically treated with TTX for 0, 3, 6, 12, 24, 48, and 72 h (±1.5 h) between 13 and 17 days in vitro (DIV)"。方法一节（标题为 "Primary cortical culturing"）说明培养来自 P0–P1 小鼠皮层、每张 12 mm 盖玻片约 90,000 个细胞、实验中不换液。问题在于：七个时点并非取自同一批培养的连续观察，而是七个（或更多）独立培养批各自处理到规定时长后记录，每个时点只有 "At least two biological replicates were taken for each experimental timepoint and genotype"（这句写在 "Imaging" 一节）。若每个时点只有两批培养，那么任何两个时点之间的差异，既可能来自 TTX 处理时长，也可能来自这两批培养在铺板密度、胶质比例、批次血清与记录日（13–17 DIV 之间的漂移）上的差别。要主张"6 h 与 48 h 两个峰"这种精细的时相结构，时间必须与批次解耦，例如同一批培养分设多个时长、或至少让批次数远大于时点数并作混合效应模型。本文既未报告批次数，也未做批次校正，"非单调"这一核心现象的载体因此是脆弱的。

### 成像数据的统计单位是树突段，不是培养批

"Imaging" 一节写 "Approximately 30–50 ROIs were taken from each maximum intensity projection"，"each data point reflects the mean signal intensity of interest ... within PSD-95 puncta in a dendritic segment"，随后写 "ROI measurements from each replicate were combined for each timepoint"。也就是说，一个时点的 n 主要由 ROI 数决定（两批培养各 30–50 个 ROI，合计数十至上百），而真正独立的实验单位是培养批（2 个）。把同一张盖玻片、同一批培养上的几十个树突段当作独立样本，会导致标准误被严重低估、P 值被系统性压低。这在突触定量里是常见错误，但本文恰恰要用"某些时点显著、某些时点不显著"来刻画相位，伪重复会直接制造出虚假的时相起伏。正确做法是以培养批为随机效应、以盖玻片为单位作嵌套分析，或至少报告批间变异。

### 两个培养批能否支撑一个双峰曲线

Figure 1 与 Figure 2 的核心是 WT 与 TiS 两种基因型在七个时点上的 mEPSC 振幅与频率，统计用 "Ordinary two-way ANOVAs ... with regard to genotype (WT, TiS) and hours of chronic drug treatment"。两因素方差分析若要估计交互项，每个格子需要足够的独立重复；而方法一节只承诺每个时点每种基因型"至少两个"生物学重复，正文又没有给出每个时点的记录细胞数。当格子内的独立单位是 2，方差估计的自由度极低，"在 12、24、48 h 时 WT 与 TiS 的峰值时点显著不同"这类结论对个别批次的依赖会非常大。作者对发育漂移做了对照（"mEPSC properties do not developmentally fluctuate"，Figure S3），这是必要的，但该对照同样只有两个批次，只能排除"大幅度的单调漂移"，排除不了"批次间的随机起伏"。

### 相关性由组均值算出，且未考虑双向误差

"GluA1-containing CPARs support synaptic homeostasis..." 一节写 "Plotting the mean amplitude (ordinate) against the mean decay τ (abscissa) for each time point revealed a strong negative correlation (Figure 3B)"；随后在 βCaMKII 部分写 "in WT the mean mEPSC amplitude was linearly correlated with the βCaMKII level at the same time point (Figure S7D, r2 = 0.8975)"。这里每个点是"某基因型某时点的组均值"，共约七个点，两个变量都带测量误差，却用普通最小二乘回归并直接报 r²。以组均值作相关会同时抹掉组内变异、抬高相关系数；振幅与衰减时间常数在事件层面本就相关，聚合到组均值后的 r² 不能作为独立证据。更稳妥的做法是在事件层面或细胞层面建模，或用 Deming/正交回归处理双向误差，并给出置信区间而非单一 r²。

### CaMKII 的必要性只在 FK506 条件下被检验

标题为 "Blockade of CaMKII prevents FK506-induced upscaling" 的一节，做法是 "cotreated WT and TiS cultures with FK506 and KN93"，结果是 "When the efficacies of CaN and CaMKII were simultaneously reduced, we saw no change in mEPSCs"。这个实验证明的是"CaN 抑制引起的单相上调需要 CaMKII"，而全文的核心主张是"TTX 引起的多相响应需要 CaMKII 的顺序参与"。后者的直接检验应当是在 TTX 条件下单独加 KN-93，看两个峰是否被抹平。文中没有这个实验。于是"CaMKII 是 TTX 多相响应的必要条件"只能从两条间接线索拼出：pCaMKII 在 6 h 一过性升高（相关），以及 FK506+KN93 阻断单相上调（另一范式）。这一缺口在下结论时被跨过去了——"Our experiments verified the necessity of CaMKII for generating the fluctuating response (Figure 5)"，而 Figure 5 是免疫染色，不是阻断实验。

### KN-93 不是 CaMKII 的特异工具

KN-93 在 4 μM 浓度下除抑制 CaMKII 外，还可直接阻断 L 型钙通道与多种激酶，这一点在钙信号领域早有报道。本文的全部推理都建立在 CaV1.2 的钙内流是核心变量之上，用 KN-93 去"阻断 CaMKII"，等于同时改变了最关键的输入变量。要排除这一混淆，需要 CaMKII 的肽类抑制剂（如 CaMKII 抑制肽、autocamtide-2 related inhibitory peptide）或遗传学手段（α/β CaMKII 敲低），文中两者皆无。同理，FK506 除抑制钙调磷酸酶外还结合 FKBP12、影响 mTOR 通路，长期（24–72 h）给药的脱靶效应未被讨论。全文没有一处直接测定 CaN 的酶活性（如 RII 肽去磷酸化、NFAT 核转位），CaN 的"失活—再激活"完全是从 mEPSC 的变化反推出来的。

### 缺突触密度这一关键对照

稳态上调的经典判据是"单位突触的量子幅度改变而突触数量不变"。本文用 mEPSC 振幅作为突触强度的读数，用 mEPSC 频率作为突触前释放的读数，但始终没有报告 PSD-95 斑点密度或每单位树突长度的突触数随 TTX 时程的变化。PSD-95 在成像中被用作突触的定位标记，其密度数据本应顺手可得。缺这一项，mEPSC 频率的起伏可以被解释为突触数量的增减（结构性可塑性），而不是"突触前量子释放率的振荡"；而振幅的变化也可能部分来自大突触的选择性记录。作者在讨论里把频率变化一路推到"突触前稳态响应也是非单调的"，这一步建立在一个未被排除的替代解释之上。

### 模型是"校准"而非"拟合"，48 h 峰的解释带循环性

标题为 "Model supplement" 的一节写得很坦白："we were unable to directly fit the timecourse of the model to the experimental data"，"because the experimental protocol was limited to repeated samples of a small number of timepoints ... fitting the exact dynamics is highly sensitive to overfitting"。参数的确定方式是 "chosen to match experimental results of Brocke et al., 1999 and Stemmer and Klee, 1994" 与 "further constrained by the ability to reproduce two additional features observed in the experimental data"。也就是说，模型的时间常数与增益是按"能否复现观测特征"选出来的。摘要却写 "Our quantitative model of these enzymes reconstructs the unexpected dynamics of homeostatic scaling"——"reconstructs" 与"无法直接拟合"之间有明显落差。

更值得注意的是 48 h 那个峰的处理。正文明确承认 "the model did not produce the secondary peak in GluA1 at ~48 h of TTX"，随后 "To test for this possibility, we imposed a damped oscillation in [presynaptic rate] mimicking the observed mEPSC frequency changes"，而 "Model supplement" 进一步写该振荡的 "parameters fit to the experimentally observed time course"。也就是说，第二个峰的成因被设为"突触前释放率存在阻尼振荡"，而这条振荡曲线本身是从同一批 mEPSC 频率数据拟合出来的；模型再据此"稳健地"产出 48 h 峰。这不是预测，是把待解释的现象作为输入再取出。作者的表述相对克制（"we hypothesized that the longer-timescale phase ... may be a result of fluctuations in presynaptic spontaneous release"），但图 S9C 的呈现方式容易被读成模型的独立成功。

### 无法核实（需补充材料）

每个时点、每种基因型的培养批次数与记录细胞数；电生理记录是否来自与成像同一批培养；批间变异的估计与是否用过混合效应模型；PSD-95 斑点密度与突触数随时程的变化；KN-93 单独在 TTX 条件下的实验（是否存在而未报）；CaN 酶活性的直接测定；TTX 处理期间网络活动的验证（如多电极阵列）；"Vrest < —50mV" 这一排除标准在电压钳下的实际所指；Figure 1–7 的图注与 F 值、自由度（统计节声称 "F values and degrees of freedom are reported in main text, figures"，但抽取文本的结果段未出现任何 F 值，若原刊图注含之则为抽取所致）；Table S1 的完整参数表与 Figure S10 的超参数扫描范围；模型"定性稳健"的判据。

DeepSeek
