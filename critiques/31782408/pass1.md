# 右美托咪定与羟考酮对肢体缺血再灌注患者的保护作用（*Medical Science Monitor*，2019）
证据基础：全文（*Medical Science Monitor*，2019；DOI: 10.12659/MSM.918261，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 主要终点从未被命名，样本量参数也没有对应到任何一个指标

`## Statistical Analysis` 之前的 `## Participants` 一节给出了样本量依据：「Based on a previous study (expected difference in means, 13; expected standard deviation, 9.5), the sample size of the study was estimated with an alpha of 0.05 and power set at 80%, and analysis showed that a sample size of 18 patients in each group was sufficient」。这句话里有两个数字（差值 13、标准差 9.5），却没有说它们属于哪一个变量：是心率、收缩压，还是 MDA、IL-6？单位是什么？全文十二个结局变量中没有任何一个被指定为主要终点。

按这两个参数复算，双侧 α = 0.05、功效 80% 时每组所需例数为 2×(1.96+0.84)²×(9.5²)/(13²)，约等于 8.4，即每组 9 例即可；文中写的是 18 例，恰好是复算值的两倍。这个差不一定说明算错（可能用了单侧检验、可能加了配对设计的校正），但既然参数与结论都在文中，读者有权要求一个能复现 18 的算式。更实际的问题是：若 9.5 是某项指标的标准差、13 是期望差值，效应量 d 已达 1.37，属于非常大的效应；以这样一个乐观参数做功效计算，得到的样本量对真实世界的微小差异（例如 IL-6 从 6.19 升到 28.34 pg/mL 这类量级之外的组间差）几乎没有保护作用。

### 计划 60 例、入组 54 例、每组 18 例，三个数字无法同时成立

同一节写「Taking into account a loss to follow-up rate of about 6%, we planned to enroll 60 patients」。摘要写「Fifty-four patients undergoing unilateral lower-extremity surgery under combined spinal and epidural anesthesia were randomly assigned」。表 1 的脚注写「Data are expressed as mean±SD (n=18 in each group)」，三组各 18 例，合计 54。

若真的入组 60 例、脱落 6%，脱落人数约为 3.6 例（四舍五入 4 例），分析集应为 56 例；若按 54 例分析，脱落为 6 例，即 10%，不是 6%。反过来说，若 54 例是被随机分配的（摘要的写法），那么就没有任何脱落，6% 的余量从未被使用，60 这个数也只是纸面计划。三种解释中无论取哪一种，正文都没有交代那 6 例的去向：是筛选失败、撤回知情同意，还是失访？`## Participants` 只写「(Figure 1)」，而流程图在正文中不可得（图注「Flowchart of the present study.」只出现在文末的条目列表里，没有图像也没有各层数字）。CONSORT 要求的筛选人数、排除人数与排除理由因此全部缺失。

### 正态性检验、中位数表述与方差分析三者互相矛盾

`## Statistical Analysis` 写「All hemodynamic, I/R, and immune parameters at all time points and in all groups are expressed as median, minimum, maximum, and percentiles. The Kolmogorov-Smirnov test was used to test variables for normal distribution」，紧接着又写「For all hemodynamic, I/R, and immune parameters, repeated-measures analysis of variance with Bonferroni corrections was performed」。

这三句话不能共存。若变量服从正态分布（KS 检验的前提用途），就没有理由全部用中位数与四分位数表述；若变量不服从正态分布（表格里的确全部是中位数、最小值、最大值与 IQR），重复测量方差分析的前提就不成立，应当改用 Friedman 检验加事后两两比较，或对数据做变换后再做参数检验。表 2 与表 3 的实际排布印证了后一种情况：心率、收缩压、MDA、SOD、TNF-α、IL-6 全部以「中位数 (最小值, 最大值) (IQR)」给出，这正是非正态资料的报告方式。

而三张图的图注又写着「Data are expressed as mean±SD」，表 1 的脚注同样写「mean±SD」。同一批数据在表格里是中位数、在图里是均数、在方法段里两者都提，读者无法知道哪一种表述对应哪一次计算。对以「组间差异」为核心结论的研究，这已经不是排版问题：中位数与均数在偏态分布下可以给出方向相反的印象，尤其是 MDA 与 IL-6 这类右偏指标。

### 十二个结局、最多九个时点，只做了时点内的 Bonferroni，跨结局未校正

研究测了五个血流动力学指标（HR、SAP、MAP、DAP、RPP）与七个生化指标（MDA、SOD、TNF-α、IL-6、FABP3、ET-1、BDNF），血流动力学有 T0 至 T7 八个时点，生化有 T0、T8、T9 三个时点。若按「每个指标每个时点的三组两两比较」计算，比较次数在百次量级。文中声明的是「repeated-measures analysis of variance with Bonferroni corrections」，即只在时点维度上做了校正，跨十二个结局没有任何校正，也没有预设任何主要终点来承接错误率。

与之并存的是统计量的全面缺席：结果部分从头到尾只有「(p<0.05)」「(p>0.05)」两种写法，没有给出一个具体的 P 值（`## Clinical Characteristics of Patients` 的尿量除外，那里也只有 p<0.05），没有 F 值、没有自由度、没有效应量与置信区间。文中还写「Dex or Oxy loading caused variations of SAP, MAP, and DAP values by time interaction effects」，交互效应是本研究的核心机制证据，却没有给出交互项的 F 与 P。当一篇论文的一百多次比较全部以阈值形式报告时，读者无法判断哪些结果处在显著性边缘、哪些是稳健的。

### 尿量差异被写在基线表里，却没有进入任何解释

表 1 的最后一行是尿量：对照组 474±100 mL、Dex 组 761±172 mL、Oxy 组 476±105 mL，Dex 组显著高于另两组。同一张表显示三组的术中入液量几乎相同（晶体液 871±142、872±187、874±158 mL；胶体液 591±136、594±165、589±158 mL），失血量也相近（91±39、89±45、88±44 mL）。

也就是说，Dex 组在相同入量下多排出约 287 mL 尿。这既可能是右美托咪定的利尿效应，也可能是容量状态不同的结果；无论哪种，它都会改变血容量与血液浓缩程度，进而影响所有以浓度为单位报告的指标（MDA、SOD、TNF-α、IL-6、FABP3、ET-1、BDNF 全部是血浆浓度）。血样在 T0、T8、T9 三个时点采集，若三组的血浆容量在同一时点已经不同，浓度差异就部分来自稀释或浓缩，而不是生成或清除的改变。作者的处理方式是把它写在「Clinical Characteristics of Patients」里，用「(except for urine volume)」一笔带过，随后在讨论中只写「Although urine volume must be considered, there is no doubt that the pharmacokinetics and pharmacodynamics of Dex and Oxy result in their unique effects」，既没有把尿量作为协变量纳入模型，也没有报告红细胞压积或血红蛋白的时点变化来估计血液浓缩。

### 生化取样只有 30 分钟与 6 小时两个时点，无法界定再灌注损伤的时间进程

表 3 的生化指标只有三个时点：麻醉前（T0）、松止血带后 30 分钟（T8）、松止血带后 6 小时（T9）。而血流动力学有八个时点。这种不对称意味着文章对「再灌注损伤」的描述只有两个快照。

问题在于两个时点的选择没有依据。文中没有说明为何取 30 分钟与 6 小时，也没有引用任何时间进程研究来支持这两个点；而本研究的核心指标分属不同动力学：MDA 与 SOD 反映数分钟到数小时内的氧化应激，IL-6 的峰值通常在术后数小时至一天，FABP3 反映肌纤维损伤后释放，BDNF 的变化更慢。以 6 小时作为唯一的长时点，无法区分「药物抑制了反应」与「药物推迟了反应」。若在 24 小时再取一个点，三组曲线是收敛还是分离，会直接改变结论的方向。

### 无法核实（需补充材料）

流程图（Figure 1）中的筛选、排除与失访人数；60 例计划与 54 例分析之间 6 例的去向；样本量参数 13 与 9.5 对应的变量与单位；主要终点的预设；KS 检验的实际结果（哪些变量正态、哪些不正态）；重复测量方差分析的 F 值与交互项；各时点的具体 P 值；血样采集时的红细胞压积或血红蛋白；ELISA 试剂盒的货号、检测下限与批内/批间变异；随机化序列的产生方式（是否分层、区组大小）；盲法是否在术后被验证（患者与评估者猜测分组的结果）。以上均无法从正文核实。

DeepSeek
