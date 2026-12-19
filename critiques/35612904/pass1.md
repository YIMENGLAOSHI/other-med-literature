# 伏隔核 Tet3 缺失增强小鼠恐惧泛化与焦虑样行为（*Brain pathology*，2022）
证据基础：全文（*Brain pathology*，2022；DOI: 10.1111/bpa.13080，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 标题里的"缺失"对应的是 50% 的敲低，而这 50% 由光密度读出

标题写"Deficiency of Tet3 in nucleus accumbens"，摘要写"knockdown of TET3"、"a lack of Tet3"，讨论写"knockdown of TET3 in NAc"与"the absence of TET3"。全文的行为学结论都建立在一种部分降低表达的操作上，而降低的幅度在 `RESULTS` 里只出现一次："TET3 expression was reduced by 50% in the core and shell regions of NAc after 21 days of AAV injection"。

这个 50% 的来源是免疫荧光的"TET3+ cell average optical density"，即每个细胞层面的平均光密度，不是每个细胞的蛋白量，也不是整个 NAc 的蛋白总量。光密度在共聚焦成像里受激光功率、针孔、增益与切片厚度影响，跨批次比较需要同一批成像参数，而方法段没有交代两组切片是否同日、同参数采集。同一篇里的 Western blot（Fig. 1G）给了 TET3 条带的定量，但正文没有引用这一张图的数值来支撑"50%"，只在同一句里把 Fig. 1G′ 用于说明"TET1 and 2 were unaffected"。

部分敲低本身不是缺陷，缺陷在于结论的语言越过了操作。若残余的 TET3 仍有半数活性，那么"缺失"所暗示的完全丧失功能并不成立；而在剩余 50% 表达下出现的行为表型，既可能是 TET3 剂量敏感，也可能是 AAV 注射与手术本身造成的非特异效应——后者恰恰需要一份对照来排除，文中只有"scramble"病毒对照，没有"手术但不注射"或"注射无关 shRNA"的第三组。

### IBG 把两个相依的冻结率相除，再拿比值去做 t 检验

`Behavior test` 定义了核心指标："The index of behavioral generalization (IBG) was measured as the ratio of average freezing response of CS− to CS+ in the testing session."。此后所有关于泛化的判断（Fig. 1C、2C、2E、2G、2I、2M、7E、8D、8F）都落在这一比值上。

这个比值有三重统计问题。其一，分子与分母来自同一只动物的同一段测试，两者负相关（一只鼠在 CS+ 上冻结得多，在 CS− 上往往相应变化），比值的抽样分布不是正态，且方差随分母缩小而急剧膨胀。其二，分母接近零时比值失效——"no shock group"里 CS+ 几乎没有冻结，按定义仍要算出一个 IBG，这个数在 Fig. 1C 里被当作基线比较，实际上没有定义。其三，比值把两种不同的改变混成一个数：CS− 上升、CS+ 下降、或两者同时变化，都会给出同一个方向。正文讨论泛化时只提"increased freezing percentages to CS−"，但没有逐图报告 CS+ 是否保持不变；若 CS+ 也变了，IBG 的升高就不能单独归因于泛化。

### 被预测效应最强的强应激组没有差异，作者用"天花板效应"结案

设计的逻辑是：电击强度依赖性地上调 TET3（Fig. 1D′），那么敲低 TET3 应当主要在强应激条件下逆转泛化。实际结果相反——"shTet3 mice of the strong shock group showed no significant difference in fear memory generalization"，而弱应激组（0.4 mA）反而出现了泛化，中等应激组（0.8 mA）也出现泛化。

作者的解释是一句"This may be potentially due to the ceiling effects of the strong shock"。这句话没有对应的检验：没有给出强应激组 CTR 与 shTet3 的 CS− 冻结率是否都接近上限（例如 80% 以上），没有给出该组数据的方差，也没有做任何"上限"判断（比如比较该组与 100% 的距离）。若确有天花板，强应激组的 IBG 应当在两组都接近 1 且方差极小，这一点可以一眼看出，但正文与 Fig. 2F、2G 的图注都没有提供均值。

更麻烦的是逻辑顺序。作者先由"TET3 随应激强度升高"推出"敲低应逆转强应激泛化"，再用"天花板"解释未出现，等于把一次证伪转写为测量限制。真正被数据支持的说法只能弱得多：在 0.4 与 0.8 mA 两个强度上，敲低组的 CS− 冻结率高于对照。这个说法与"TET3 是应激强度依赖的泛化闸门"不是同一件事——后者要求剂量-反应在敲低条件下依然成立，而 1.2 mA 的数据恰恰不成立。

### 三处 n 用的是三种不同的计量单位，同一批动物被拆成几十个观测

Fig. 1D 的 Western blot 图注写"n = 4, from 8 mice, each sample in triplicate"。这句话意味着 8 只鼠的组织被合并成 4 个泳道样本，每个样本跑三遍。三遍技术重复不是三个独立观测，把它们当 n 使用会人为缩小标准误；而"from 8 mice"到"n = 4"的合并方式（每两只合并一份？）没有交代。

Fig. 6E 的图注写"n = 50–55 images per group, n = 6 mice per group"，Fig. 6F、6G 写"n = 50–55 synapses per group, n = 6 mice per group"。这里统计单位是图像或突触，不是动物。6 只鼠贡献五十余个突触，突触之间在同一切片内高度相关，把它们当独立样本做 t 检验或方差分析，自由度会虚高近十倍，P 值随之被系统性压低。Golgi 的数据是"n = 20–25 neurons per group, n = 8 mice per group"，同样的问题，只是倍数小一些。

行为学部分又是另一套数：Fig. 3 的旷场是 CTR n = 11、shTet3 n = 13，高架十字是 n = 8 与 8，体重是 n = 12 与 16，糖水偏好与悬尾是 n = 8 与 8。同一批注射后 3 周的动物，在不同测试里人数不同，正文没有一句说明这些差异来自脱落、排除还是分批实验。Fig. 2H、2I 的 14 天时间点是 n = 8，而 1 天与 7 天是 n = 10，减少的两只也没有交代。

### 两种药物：一种的给药途径在方法与结果之间相反，另一种连剂量都没有

`Drugs infusion` 写 1,5-isoquinolinediol"A concentration of 3 mg/kg solution was made by dissolving and diluting 1,5-isoquinolinediol with saline. It was then injected via an intraperitoneal pathway for 4 h before the behavioral test."。`RESULTS` 的同一件事写成"we administrated 1,5-isoquinolinediol, a demethyltransferase inhibitor (Figure 2K), into the NAc 4 h prior (Figure 2J) to fear conditioning"，而 Fig. 2K 的图注是"Intraperitoneal injection of TET-inhibitor 1,5-isoquinolinediol"。

"into the NAc"与"intraperitoneal"是两种完全不同的暴露：前者需要植入套管、给局部剂量，后者是全身给药。方法段只描述了腹腔途径，结果段说注入 NAc，两者不能同时为真。同一处还有时间窗的漂移："4 h before the behavioral test"与"4 h prior to fear conditioning"不是一个时点，中间隔着训练与 24 小时后的测试。3 mg/kg 这个剂量也没有任何来源说明：没有剂量-反应，没有脑内浓度或 5hmC 变化的验证，读者无法知道这个剂量是否真的在 NAc 内抑制了去甲基化。

CD39 抑制剂的问题更基础。`Drugs infusion` 只写"mice received three consecutive days of CD39 inhibitor ARL67156 before behavioral tests"，没有剂量、没有体积、没有溶剂对照的说明，也没有术后套管位置的验证（文中只说"the brains of all subjects were examined to confirm the accuracy of injection sites"，未给核查结果与排除数）。Fig. 7 的全部结论——抑制 CD39 逆转了敲低所致的泛化与焦虑——都建立在这一组未报告参数的给药上。

### RNA-seq 的比较链不是析因结构，差异基因数无法与处理效应挂钩

`RESULTS` 给了两组比较的数："There were 1343 differential expressed transcripts in NAc of S-CTR (527 downregulated and 816 upregulated) compared with the CTR mice"与"the differentially expressed transcripts in the S-shTet3 group increased up to 8772 (4190 downregulated and 4582 upregulated) in NAc compared with the S-CTR mice"。

第一组的参照是未应激对照（CTR），第二组的参照是应激对照（S-CTR）。两个数字来自不同的对照，因此不能被读成"敲低使差异基因从 1343 增到 8772"。要得到敲低的主效应，需要 shTet3 vs CTR 与 S-shTet3 vs S-CTR 这一对同向比较，或者一个 2×2 的交互模型；文中给的是链式相减，而链式相减在方差上不可加。

样本量是每组三个生物学重复，阈值是"|log2(FoldChange)| ≥ 1 and p adj ≤ 0.05"。三个重复在多重检验校正下产生 8772 个差异转录本，这个量级本身提示处理效应已经渗透到全局转录（或提示批次效应未被建模）。`RNA‐sequencing and genome‐wide transcriptome analysis` 一节里没有任何批次、性别、测序深度或归一化方法的说明，"hierarchical clustering"与 Z-score 标准化是唯一提到的处理。

平台描述也与结果段不一致。方法段说"mRNA was purified by applying poly‐T oligo‐attached magnetic beads"、"150 bp paired‐end reads"，结果段说"QuantSeq 3′mRNA sequencing technology was applied"。QuantSeq 是 3′ 端单端测序的建库方式，不需要 poly-T 富集后做片段化与 paired-end；两种描述指向不同的建库化学，而 DEG 的计数与注释都依赖建库方式。

### 无法核实（需补充材料）

AAV 注射的病毒滴度与感染范围（仅给了"300 nl per side"与共标比例 95.38%），以及每只动物的实际感染细胞比例；shTet3 组残余 TET3 蛋白的绝对量与野生型的比较；两组切片成像参数是否一致；强应激组 CS− 与 CS+ 冻结率的均值与方差（判断"天花板"是否成立的最低要求）；1,5-isoquinolinediol 的真实给药途径、脑内暴露与靶点抑制证据；ARL67156 的剂量、体积、溶剂与套管位置核查结果；行为学各测试人数不等的排除规则；14 天时间点减少的两只动物去向；RNA-seq 的建库方式、测序深度、批次结构与原始数据登记号；EM 与 Golgi 统计时是否使用动物层面的混合模型。以上每一项都直接决定本文的核心结论能否被独立重算，正文与补充材料清单中均未提供。

DeepSeek
